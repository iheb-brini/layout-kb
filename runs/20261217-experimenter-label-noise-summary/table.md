# E-B8-03: DocLayout-YOLO on 9% of DocLayNet train under label noise

DocLayNet **test** (4,999 pages), COCO AP in %, `experiments/E-B2-02/eval_coco.py`. Trained on 6,244 pages (9%, seed 0), 15 epochs, batch 16, one GPU; best.pt chosen on 1,000 val pages. Drop = clean minus noisy, in points.

## Overall

| p | mAP | drop | AP50 | drop | AP75 | drop | best epoch (val-1000 mAP) | train GPU-h | run |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| 0.00 | 64.34 | 0.00 | 82.19 | 0.00 | 71.00 | 0.00 | 15 (67.3) | 1.521 | `20261217-experimenter-doclayout-yolo-noise-p00-doclaynet9pct` |
| 0.10 | 63.25 | 1.09 | 81.74 | 0.45 | 69.11 | 1.89 | 15 (66.27) | 1.529 | `20261217-experimenter-doclayout-yolo-noise-p10-doclaynet9pct` |
| 0.20 | 62.25 | 2.09 | 80.62 | 1.57 | 68.45 | 2.55 | 15 (64.42) | 1.538 | `20261217-experimenter-doclayout-yolo-noise-p20-doclaynet9pct` |

## Per-class AP (mAP@[.5:.95])

| class | p=0.00 | p=0.10 | p=0.20 | drop at 0.20 | relative drop | train boxes (clean) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Caption | 63.1 | 64.5 | 62.4 | 0.8 | 1.2% | 1,861 |
| Footnote | 45.1 | 45.1 | 38.1 | 7.0 | 15.5% | 469 |
| Formula | 60.1 | 58.8 | 60.1 | -0.1 | -0.1% | 1,931 |
| List-item | 74.3 | 71.8 | 70.8 | 3.5 | 4.8% | 14,193 |
| Page-footer | 53.6 | 52.8 | 54.5 | -0.9 | -1.8% | 5,423 |
| Page-header | 63.4 | 61.0 | 61.4 | 2.0 | 3.1% | 4,324 |
| Picture | 66.1 | 65.3 | 64.1 | 2.0 | 3.0% | 3,787 |
| Section-header | 62.2 | 60.8 | 60.3 | 2.0 | 3.1% | 10,627 |
| Table | 75.2 | 73.6 | 73.1 | 2.0 | 2.7% | 2,680 |
| Text | 80.2 | 78.8 | 79.0 | 1.2 | 1.5% | 39,082 |
| Title | 64.5 | 63.1 | 60.9 | 3.6 | 5.6% | 403 |

Largest drops at p = 0.20: Footnote (7.0), Title (3.6), List-item (3.5), Table (2.0); smallest: Caption (0.8), Formula (-0.1), Page-footer (-0.9).

## Realised noise (training labels)

| p | boxes | corrupted | jitter | drop | relabel | boxes kept |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.00 | 84,780 | 0 (0.0%) | 0 | 0 | 0 | 84,780 |
| 0.10 | 84,780 | 8,578 (10.1%) | 2,856 | 2,863 | 2,859 | 81,917 |
| 0.20 | 84,780 | 16,974 (20.0%) | 5,508 | 5,753 | 5,713 | 79,027 |

Per-class counts per type: `noise_counts.json` in each run folder.

## Cost of using 9% of the data (clean runs)

| training data | epochs | mAP | AP50 | AP75 | GPU-h |
| --- | ---: | ---: | ---: | ---: | ---: |
| full DocLayNet train, 69,375 pages (E-B2-04, r-0487) | 15 | 74.49 | 90.02 | 79.82 | 68.4 |
| 9% subset, 6,244 pages (this run, p = 0) | 15 | 64.34 | 82.19 | 71.00 | 1.521 |
| difference | | 10.15 | 7.83 | 8.82 | |

Per class, full minus 9% clean: Caption 11.1, Footnote 23.9, Formula 8.6, List-item 7.6, Page-footer 6.5, Page-header 7.2, Picture 10.5, Section-header 8.4, Table 8.2, Text 4.5, Title 15.3.

Plot: `map_vs_p.png`.
