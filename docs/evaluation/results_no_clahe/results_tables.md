# iPermit face verification — results

Pipeline: no CLAHE → insightface buffalo_l (RetinaFace + ArcFace w600k_r50), det_size 640×640. Up to 15 usable images per person, seed 42. 95% CIs: identity-level bootstrap, 1000 replicates.

## Table 1 — Datasets

| Dataset | People | Usable images | Skipped (0 faces / 2+ faces / unreadable / duplicate) | Genuine pairs | Impostor pairs |
|---|---|---|---|---|---|
| LFW | 96 | 1,385 | 6 / 285 / 0 / 0 | 9,395 | 949,025 |
| Bollywood | 100 | 1,500 | 17 / 117 / 0 / 1 | 10,500 | 1,113,750 |

## Table 2 — Verification performance (95% CI)

| Dataset | FAR @ τ=0.42 | FRR @ τ=0.42 | EER | EER threshold | TAR @ FAR=0.001 | TAR @ FAR=0.0001 |
|---|---|---|---|---|---|---|
| LFW | 0.002% [0.000%–0.009%] | 1.384% [0.654%–2.267%] | 0.310% [0.002%–0.747%] | 0.186 | 99.670% [99.217%–100.000%] | 99.468% [98.644%–100.000%] |
| Bollywood | 0.003% [0.000%–0.010%] | 7.105% [5.695%–8.705%] | 1.099% [0.514%–1.728%] | 0.206 | 98.524% [97.790%–99.267%] | 97.800% [89.107%–98.772%] |

## Table 3 — Confusion counts at τ = 0.42

| Dataset | Genuine accepted (TP) | Genuine rejected (FN) | Impostor accepted (FP) | Impostor rejected (TN) |
|---|---|---|---|---|
| LFW | 9,265 | 130 | 15 | 949,010 |
| Bollywood | 9,754 | 746 | 28 | 1,113,722 |
