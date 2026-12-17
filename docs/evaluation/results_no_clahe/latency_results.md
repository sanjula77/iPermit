# iPermit latency measurements

Script: `backend/scripts/bench_latency.py` (run against a throwaway PostgreSQL database and face store).
Machine: development laptop, 8 CPU threads, **no GPU** (ONNX Runtime on CPU). Requests go through the real
FastAPI app (authentication, validation, services, PostgreSQL, signed audit log) with an **in-process client,
so network time is not included**. Rate limiting was switched off for the run. Face photos are public LFW images.
All values are milliseconds.

## Roadside face search (`POST /police/verify-face`, 100 timed requests per row)

| Gallery (enrolled drivers) | End-to-end median | 95th percentile | 99th percentile | Detect + embed median | FAISS search median |
|---|---|---|---|---|---|
| 10 | 504 | 1,073 | 1,195 | 426 | < 0.1 |
| 50 | 408 | 908 | 1,162 | 381 | < 0.1 |
| 100 | 424 | 950 | 1,088 | 377 | 2.3 |
| 50, 12-megapixel photo (4032×3024, 608 KB JPEG) | 522 | 715 | 731 | – | – |

## FAISS exact search alone (random 512-d vectors, same index type as the backend, k = 3)

| Templates | 1,000 | 10,000 | 100,000 | 1,000,000 |
|---|---|---|---|---|
| Median (ms) | < 0.1 | 1.3 | 16.6 | 121.1 |

## Offline violation sync (`POST /police/violations` with a client ID, server side only)

| Case | n | Median | 95th percentile |
|---|---|---|---|
| New violation (violation + fine + points + badge, one transaction) | 150 | 44.4 | 52.1 |
| Replay of an already-stored violation (returns the first result) | 150 | 11.0 | 12.4 |

| Queue drained one item at a time | Total | Per item |
|---|---|---|
| 10 violations | 0.46 s | 46 ms |
| 25 violations | 1.07 s | 43 ms |
| 50 violations | 2.06 s | 41 ms |

## What this does and does not show
- Face inference (detect + embed) is about 90% of a face search; the lookup is negligible until the gallery is very large.
- Median time did not depend on gallery size between 10 and 100 drivers (the differences are run-to-run noise).
- The 95th percentile (about 0.9–1.1 s) is higher than the inference time alone would suggest. The laptop was
  doing other work during the run, so treat the tail as an upper estimate, and the medians as the reliable figures.
- Not measured: network time, a real phone, a GPU, the time to save an item in the phone's local queue,
  and push-notification delivery.
