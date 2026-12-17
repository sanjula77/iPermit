"""Latency benchmark for the roadside face search and the offline-violation sync.

Runs against a THROWAWAY database and face store, never the development data. From the
repo root (the backend container mounts ./backend at /app):

    docker compose exec -T db psql -U ipermit -d postgres -c "CREATE DATABASE ipermit_bench"
    docker compose exec -T -e DATABASE_URL=postgresql+psycopg2://ipermit:ipermit@db:5432/ipermit_bench \
        backend python scripts/bench_latency.py
    docker compose exec -T db psql -U ipermit -d postgres -c "DROP DATABASE ipermit_bench"

Face photos come from backend/data/face_eval (public LFW images). Requests go through the real
FastAPI app (auth, validation, services, repositories, PostgreSQL) with an in-process client,
so the numbers exclude network time. Rate limiting is switched off for the run only.
"""
import base64
import io
import json
import statistics
import sys
import tempfile
import time
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path

import numpy as np
from PIL import Image

from app.core.config import settings

assert "ipermit_bench" in settings.database_url, "refusing to run outside the benchmark database"

TMP = tempfile.mkdtemp()
settings.face_template_db_path = f"{TMP}/face_templates.db"
settings.face_template_key = base64.b64encode(bytes(range(32))).decode()
settings.audit_signing_key = base64.b64encode(bytes(range(31, -1, -1))).decode()
settings.upload_dir = TMP

from fastapi.testclient import TestClient  # noqa: E402

from app.core import face_engine, face_index  # noqa: E402
from app.core.database import Base, SessionLocal, engine  # noqa: E402
from app.core.rate_limit import limiter  # noqa: E402
from app.core.security import hash_password  # noqa: E402
from app.main import app  # noqa: E402
from app.models.application import Application, ApplicationStatus  # noqa: E402
from app.models.user import UserRole  # noqa: E402
from app.repositories import user_repository  # noqa: E402
from app.services import face_service, license_service  # noqa: E402

limiter.enabled = False
Base.metadata.create_all(engine)
DATA = Path(__file__).resolve().parent.parent / "data" / "face_eval"
PASSWORD_HASH = hash_password("benchpass123")  # hashed once, reused for every account
db = SessionLocal()
client = TestClient(app)


def stats(values_ms):
    v = sorted(values_ms)
    pick = lambda q: v[min(len(v) - 1, int(round(q * (len(v) - 1))))]  # noqa: E731
    return {"n": len(v), "mean": round(statistics.fmean(v), 1), "median": round(pick(0.5), 1),
            "p95": round(pick(0.95), 1), "p99": round(pick(0.99), 1),
            "min": round(v[0], 1), "max": round(v[-1], 1)}


def timed(fn):
    start = time.perf_counter()
    result = fn()
    return (time.perf_counter() - start) * 1000, result


def login(email, nic, role):
    user_repository.create(db, email=email, nic=nic, password_hash=PASSWORD_HASH, role=role)
    token = client.post("/auth/login", json={"identifier": email, "password": "benchpass123"}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def new_licensed_driver(tag):
    driver = user_repository.create(db, email=f"{tag}@bench.test", nic=f"B{tag}"[:12],
                                    password_hash=PASSWORD_HASH, role=UserRole.DRIVER)
    application = Application(driver_id=driver.id, status=ApplicationStatus.APPROVED, requested_categories=[])
    db.add(application)
    db.flush()
    license_service.issue_license(db, application)
    db.commit()
    return driver


officer = login("officer@bench.test", "OFFICER01", UserRole.POLICE)
results = {"environment": {"cpu_threads": __import__("os").cpu_count(), "python": sys.version.split()[0],
                           "onnx_provider": "CPUExecutionProvider",
                           "note": "in-process client: no network time; CPU only"}}

# ---------------------------------------------------------------- face search
people = {}
for path in sorted(DATA.glob("*.jpg")):
    people.setdefault(path.stem.rsplit("_", 1)[0], []).append(path)
eligible = [(n, f) for n, f in sorted(people.items()) if len(f) >= 8]


def embed(path):
    faces = face_engine.detect_faces(path.read_bytes())
    return faces[0].embedding if len(faces) == 1 else None


gallery, probes_mated, enrolled = [], [], 0
others = []
for name, files in eligible:
    embs = [embed(f) for f in files[:4]]
    if any(e is None for e in embs):
        continue
    gallery.append((name, embs, files[4:8]))
    if len(gallery) == 100:
        break
_single = {}


def single(path):  # the app rejects photos with 0 or 2+ faces, so probes must have exactly one
    if path not in _single:
        _single[path] = len(face_engine.detect_faces(path.read_bytes())) == 1
    return _single[path]


for name, files in eligible:
    if name not in {g[0] for g in gallery} and len(others) < 40:
        pick = next((f for f in files if single(f)), None)
        if pick:
            others.append(pick)
print(f"gallery candidates: {len(gallery)}; stranger photos: {len(others)}", flush=True)


def enrol_up_to(n):
    global enrolled
    while enrolled < n:
        name, embs, _ = gallery[enrolled]
        driver = new_licensed_driver(f"g{enrolled}")
        mean = np.mean(embs, axis=0)
        face_service.store_template(str(driver.id), (mean / np.linalg.norm(mean)).astype(np.float32))
        enrolled += 1


def search_request(image_bytes):
    return client.post("/police/verify-face", headers=officer,
                       files={"photo": ("probe.jpg", image_bytes, "image/jpeg")})


def phone_size_jpeg(path, size=(4032, 3024)):
    buffer = io.BytesIO()
    Image.open(path).convert("RGB").resize(size, Image.LANCZOS).save(buffer, "JPEG", quality=90)
    return buffer.getvalue()


results["face_search"] = {}
for n in (10, 50, 100):
    if len(gallery) < n:
        continue
    enrol_up_to(n)
    mated = [f for g in gallery[:n] for f in [next((x for x in g[2] if single(x)), None)] if f]
    probe_files = (mated + others)[:60]
    payloads = [p.read_bytes() for p in probe_files]
    for payload in payloads[:5]:  # warm-up
        search_request(payload)
    totals = []
    for i in range(100):
        ms, response = timed(lambda i=i: search_request(payloads[i % len(payloads)]))
        assert response.status_code == 200, response.text
        totals.append(ms)
    detect = [timed(lambda p=p: face_engine.detect_faces(p))[0] for p in payloads[:40]]
    emb = face_engine.detect_faces(payloads[0])[0].embedding
    faiss_ms = [timed(lambda: face_index.search(emb, k=3))[0] for _ in range(500)]
    entry = {"gallery_size": n, "end_to_end_ms": stats(totals), "detect_and_embed_ms": stats(detect),
             "faiss_search_ms": {k: round(v, 3) for k, v in stats(faiss_ms).items()}}
    if n == 50:
        phone = phone_size_jpeg(probe_files[0])
        phone_ms = [timed(lambda: search_request(phone))[0] for _ in range(30)]
        entry["phone_size_photo"] = {"pixels": "4032x3024", "jpeg_kb": round(len(phone) / 1024),
                                     "end_to_end_ms": stats(phone_ms)}
    results["face_search"][str(n)] = entry
    print(f"face search, gallery {n}: median {entry['end_to_end_ms']['median']} ms", flush=True)

# FAISS exact search alone, much larger galleries (random unit vectors, same index type as the backend)
import faiss  # noqa: E402

rng = np.random.default_rng(0)
scaling = {}
for size in (1_000, 10_000, 100_000, 1_000_000):
    index = faiss.IndexFlatIP(512)
    for _ in range(size // 100_000 or 1):
        chunk = rng.standard_normal((min(size, 100_000), 512)).astype(np.float32)
        chunk /= np.linalg.norm(chunk, axis=1, keepdims=True)
        index.add(chunk)
    queries = rng.standard_normal((100, 512)).astype(np.float32)
    queries /= np.linalg.norm(queries, axis=1, keepdims=True)
    ms = [timed(lambda q=q: index.search(q[None], 3))[0] for q in queries]
    scaling[str(size)] = {k: round(v, 2) for k, v in stats(ms).items()}
    print(f"faiss flat, {size:,} templates: median {scaling[str(size)]['median']} ms", flush=True)
    del index
results["faiss_scaling"] = scaling

# ---------------------------------------------------------------- offline sync (server side)
hours_ago = lambda h: (datetime.now(UTC) - timedelta(hours=h)).isoformat()  # noqa: E731
drivers = [new_licensed_driver(f"v{i}") for i in range(235)]


def send(driver, client_id, hours=2):
    return client.post("/police/violations", headers=officer, json={
        "driver_id": str(driver.id), "type": "WHITE_LINE", "client_id": str(client_id),
        "occurred_at": hours_ago(hours)})


for d in drivers[:5]:  # warm-up
    send(d, uuid.uuid4())
fresh_ids = [uuid.uuid4() for _ in range(150)]
new_ms = []
for driver, cid in zip(drivers[5:155], fresh_ids):
    ms, response = timed(lambda driver=driver, cid=cid: send(driver, cid))
    assert response.status_code == 201, response.text
    new_ms.append(ms)
replay_ms = []
for driver, cid in zip(drivers[5:155], fresh_ids):
    ms, response = timed(lambda driver=driver, cid=cid: send(driver, cid))
    assert response.status_code == 201
    replay_ms.append(ms)
sync = {"new_violation_ms": stats(new_ms), "replayed_violation_ms": stats(replay_ms), "queue_drain": {}}
cursor = 155
for k in (10, 25, 50):  # the app sends the oldest queued item first, one request at a time
    batch = drivers[cursor:cursor + k]
    cursor += k
    start = time.perf_counter()
    for driver in batch:
        assert send(driver, uuid.uuid4()).status_code == 201
    total = (time.perf_counter() - start) * 1000
    sync["queue_drain"][str(k)] = {"total_ms": round(total), "per_item_ms": round(total / k, 1)}
    print(f"drain {k} queued violations: {total / 1000:.2f} s", flush=True)
results["offline_sync"] = sync

out = Path("/app/data/latency_results.json")
out.write_text(json.dumps(results, indent=1))
print("saved", out)
print(json.dumps(results, indent=1))
