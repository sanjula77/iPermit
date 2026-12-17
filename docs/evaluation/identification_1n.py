"""Open-set 1:N identification test for the iPermit police face search.

Mirrors the backend: a driver's template is the re-normalised mean of 4 enrolment photos
(face_service.build_enrollment_embedding); a probe photo is searched against all templates by
inner product (face_index.IndexFlatIP) and the best match counts only if its similarity is
>= face_match_threshold (police_service.verify_face). Uses the embeddings saved by
face_evaluation.ipynb, so it needs no GPU and no image files.

    python3 identification_1n.py results_no_clahe

Protocol (ISO/IEC 19795-1 open-set identification), repeated over random splits:
  * gallery  = N random people, each enrolled with 4 random photos;
  * mated probes     = the remaining photos of those people;
  * non-mated probes = all photos of people who are NOT in the gallery.
Reported at tau = 0.42:
  FNIR  = mated probes NOT identified correctly (wrong top-1, or top-1 score < tau);
  FPIR  = non-mated probes whose top-1 score >= tau (a stranger is "found");
  misID = mated probes whose top-1 is the WRONG driver with score >= tau (accuses the wrong person);
  rank-1 / rank-3 = true driver is the best / among the best 3 candidates, ignoring tau.
"""
import json
import sys
from pathlib import Path

import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TAU = 0.42
ENROL = 4
REPEATS = 200
GALLERY_SIZES = (10, 25, 50)
SEED = 42
GRID = np.round(np.arange(0.0, 1.0001, 0.001), 3)


def normalise(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def one_split(rng, E, y, people, n, eligible):
    gallery_people = rng.choice(eligible, size=n, replace=False)
    templates, mated_x, mated_y = [], [], []
    for p in gallery_people:
        idx = rng.permutation(np.flatnonzero(y == p))
        templates.append(normalise(E[idx[:ENROL]].mean(axis=0)))
        mated_x.append(E[idx[ENROL:]])
        mated_y += [len(templates) - 1] * len(idx[ENROL:])
    G = np.stack(templates)
    mated_x = np.concatenate(mated_x)
    mated_y = np.array(mated_y)
    other = np.isin(y, gallery_people, invert=True)
    s_m = mated_x @ G.T
    order = np.argsort(-s_m, axis=1)
    top1 = order[:, 0]
    top1_score = s_m[np.arange(len(s_m)), top1]
    s_n = E[other] @ G.T
    return {
        "m_score": top1_score, "m_correct": top1 == mated_y,
        "m_rank3": (order[:, :3] == mated_y[:, None]).any(axis=1),
        "n_score": s_n.max(axis=1),
    }


def summarise(splits):
    rows = []
    for s in splits:
        ok = s["m_correct"] & (s["m_score"] >= TAU)
        rows.append({
            "rank1": s["m_correct"].mean(), "rank3": s["m_rank3"].mean(),
            "fnir": 1 - ok.mean(),
            "misid": ((~s["m_correct"]) & (s["m_score"] >= TAU)).mean(),
            "fpir": (s["n_score"] >= TAU).mean(),
        })
    out = {}
    for k in rows[0]:
        v = np.array([r[k] for r in rows])
        out[k] = (float(v.mean()), float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5)))
    return out


def curve(splits):
    m_score = np.concatenate([s["m_score"] for s in splits])
    m_correct = np.concatenate([s["m_correct"] for s in splits])
    n_score = np.concatenate([s["n_score"] for s in splits])
    fnir = np.array([1 - (m_correct & (m_score >= t)).mean() for t in GRID])
    fpir = np.array([(n_score >= t).mean() for t in GRID])
    return fnir, fpir


def main(folder):
    folder = Path(folder)
    result, curves, report = {}, {}, []
    for name in ("LFW", "Bollywood"):
        d = np.load(folder / f"{name.lower()}_embeddings.npz", allow_pickle=False)
        E, y = d["embeddings"].astype(np.float64), d["labels"]
        people = np.unique(y)
        counts = np.bincount(y)
        eligible = people[counts[people] >= ENROL + 1]
        sizes = [n for n in GALLERY_SIZES if n < len(people)] + ["all"]
        result[name] = {"people": int(len(people)), "images": int(len(y)),
                        "eligible": int(len(eligible)), "sizes": {}}
        for n in sizes:
            rng = np.random.default_rng(SEED)
            if n == "all":  # closed set: every eligible person enrolled, so no non-mated probes
                n_eff = len(eligible)
            else:
                n_eff = n
            splits = [one_split(rng, E, y, people, n_eff, eligible) for _ in range(REPEATS)]
            if n == "all":
                for s in splits:
                    s["n_score"] = np.array([0.0])  # no strangers exist, FPIR not defined
            summ = summarise(splits)
            if n == "all":
                summ.pop("fpir")
            result[name]["sizes"][str(n_eff)] = summ
            if n == GALLERY_SIZES[-1]:
                curves[name] = curve(splits)
        r = result[name]
        report.append(f"### {name} ({r['people']} people, {r['images']:,} images)\n")
        report.append("| Gallery size | Rank-1 | Rank-3 | FNIR @ 0.42 | FPIR @ 0.42 | Wrong driver accepted |")
        report.append("|---|---|---|---|---|---|")
        for n_eff, s in r["sizes"].items():
            fmt = lambda k: f"{s[k][0]:.2%} [{s[k][1]:.2%}–{s[k][2]:.2%}]" if k in s else "–"
            report.append(f"| {n_eff} | {fmt('rank1')} | {fmt('rank3')} | {fmt('fnir')} | {fmt('fpir')} | {fmt('misid')} |")
        report.append("")

    # Identification DET curve (largest open-set gallery)
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    colors = {"LFW": "#1f77b4", "Bollywood": "#d62728"}
    i042 = int(round(TAU / 0.001))
    for name, (fnir, fpir) in curves.items():
        vis = (fpir > 0) & (fnir > 0)
        ax.plot(fpir[vis], fnir[vis], color=colors[name], linewidth=2, label=f"{name} (gallery of {GALLERY_SIZES[-1]})")
        ax.scatter(max(fpir[i042], 1e-6), max(fnir[i042], 1e-4), color=colors[name], s=60,
                   edgecolor="black", zorder=5, label=f"{name} at τ = {TAU}")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(1e-4, 1); ax.set_ylim(1e-3, 1)
    ax.set_xlabel("False Positive Identification Rate (FPIR)")
    ax.set_ylabel("False Negative Identification Rate (FNIR)")
    ax.set_title("Open-set 1:N identification (DET)")
    ax.grid(True, which="both", alpha=0.3); ax.legend(fontsize=8)
    fig.savefig(folder / "fig_identification_det.png", dpi=300, bbox_inches="tight")

    (folder / "identification_1n.json").write_text(json.dumps(
        {"tau": TAU, "enrol_images": ENROL, "repeats": REPEATS, "seed": SEED, "results": result}, indent=1))
    text = (f"# iPermit 1:N identification (no CLAHE)\n\nTemplate = mean of {ENROL} photos; threshold {TAU}; "
            f"mean and 2.5–97.5 percentile range over {REPEATS} random splits (seed {SEED}).\n\n" + "\n".join(report))
    (folder / "identification_1n.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results_no_clahe")
