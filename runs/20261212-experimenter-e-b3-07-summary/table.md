# E-B3-07 summary

Runs read: 144 (E-B3-07 few-shot and E-B3-06 zero-shot). Few-shot rows: mean ± population std over the seeded page draws (n = draws). Zero-shot rows (k = 0): one run each. Metrics whose values all lie in [0, 1] are shown ×100. `*` = test split cut by TEST_LIMIT, not comparable with the zero-shot rows.

## arams

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 78.32 | 83.42 | 80.79 | 314.00 | 53.00 | 18.71 | 28.15 | 23.93 | 23.67 | 22.72 |
| zero-shot: kraken | 0 | 81.58 | 89.86 | 85.52 | 314.00 | 53.00 | 81.74 | 81.76 | 94.65 | 93.02 | 84.47 |
| zero-shot: oracle | 0 | 95.50 | 95.53 | 95.52 | 314.00 | 53.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| zero-shot: paddle | 0 | 86.22 | 93.52 | 89.72 | 314.00 | 53.00 | 61.23 | 62.29 | 70.08 | 68.98 | 64.36 |
| zero-shot: paddle-quad | 0 | 86.51 | 91.44 | 88.90 | 314.00 | 53.00 | 86.30 | 86.86 | 91.21 | 89.85 | 86.13 |
| zero-shot: surya | 0 | 86.89 | 87.49 | 87.19 | 314.00 | 53.00 | 83.12 | 82.01 | 90.66 | 89.08 | 87.57 |
| kraken-ft | 1 | 78.08 ± 11.50 (n=3) | 79.25 ± 15.72 (n=3) | 78.57 ± 13.57 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 59.88 ± 30.61 (n=3) | 60.73 ± 30.09 (n=3) | 72.29 ± 29.52 (n=3) | 71.08 ± 28.95 (n=3) | 64.86 ± 28.77 (n=3) |
| kraken-ft | 3 | 63.07 ± 2.61 (n=3) | 56.79 ± 6.42 (n=3) | 59.69 ± 4.68 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 13.91 ± 5.47 (n=3) | 15.11 ± 5.79 (n=3) | 26.14 ± 8.28 (n=3) | 25.80 ± 8.11 (n=3) | 20.83 ± 7.83 (n=3) |
| kraken-ft | 5 | 61.74 ± 12.83 (n=3) | 64.71 ± 18.10 (n=3) | 62.86 ± 15.17 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 30.44 ± 30.78 (n=3) | 32.56 ± 30.31 (n=3) | 44.12 ± 33.63 (n=3) | 43.49 ± 33.04 (n=3) | 34.03 ± 31.56 (n=3) |
| unet | 1 | 62.09 ± 23.06 (n=3) | 33.37 ± 39.06 (n=3) | 35.56 ± 38.29 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) |
| unet | 3 | 48.44 ± 18.56 (n=3) | 9.03 ± 1.65 (n=3) | 14.59 ± 1.57 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.21 ± 0.20 (n=3) | 0.20 ± 0.18 (n=3) | 0.18 ± 0.26 (n=3) | 0.18 ± 0.25 (n=3) | 1.10 ± 1.55 (n=3) |
| unet | 5 | 68.03 ± 14.47 (n=3) | 18.58 ± 13.40 (n=3) | 24.96 ± 14.81 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.26 ± 0.18 (n=3) | 0.24 ± 0.17 (n=3) | 0.42 ± 0.31 (n=3) | 0.42 ± 0.31 (n=3) | 0.49 ± 0.39 (n=3) |
| unetpp-cc | 1 | 35.62 ± 31.33 (n=3) | 34.73 ± 37.83 (n=3) | 34.62 ± 34.83 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) |
| unetpp-cc | 3 | 25.68 ± 11.60 (n=3) | 14.98 ± 7.12 (n=3) | 18.91 ± 8.84 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.23 ± 0.32 (n=3) | 0.23 ± 0.32 (n=3) | 0.30 ± 0.43 (n=3) | 0.30 ± 0.42 (n=3) | 0.51 ± 0.72 (n=3) |
| unetpp-cc | 5 | 22.68 ± 13.81 (n=3) | 8.85 ± 2.35 (n=3) | 11.98 ± 5.41 (n=3) | 314.00 ± 0.00 (n=3) | 53.00 ± 0.00 (n=3) | 0.13 ± 0.13 (n=3) | 0.12 ± 0.12 (n=3) | 0.12 ± 0.11 (n=3) | 0.12 ± 0.11 (n=3) | 0.60 ± 0.53 (n=3) |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |
| kraken-ft | 1 | — | — | — | — | — |
| kraken-ft | 3 | — | — | — | — | — |
| kraken-ft | 5 | — | — | — | — | — |
| unet | 1 | — | — | — | — | — |
| unet | 3 | — | — | — | — | — |
| unet | 5 | — | — | — | — | — |
| unetpp-cc | 1 | — | — | — | — | — |
| unetpp-cc | 3 | — | — | — | — | — |
| unetpp-cc | 5 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 78.32 |
| zero-shot: kraken | 0 | 81.58 |
| zero-shot: oracle | 0 | 95.50 |
| zero-shot: paddle | 0 | 86.22 |
| zero-shot: paddle-quad | 0 | 86.51 |
| zero-shot: surya | 0 | 86.89 |
| kraken-ft | 1 | 78.08 ± 11.50 (n=3) |
| kraken-ft | 3 | 63.07 ± 2.61 (n=3) |
| kraken-ft | 5 | 61.74 ± 12.83 (n=3) |
| unet | 1 | 62.09 ± 23.06 (n=3) |
| unet | 3 | 48.44 ± 18.56 (n=3) |
| unet | 5 | 68.03 ± 14.47 (n=3) |
| unetpp-cc | 1 | 35.62 ± 31.33 (n=3) |
| unetpp-cc | 3 | 25.68 ± 11.60 (n=3) |
| unetpp-cc | 5 | 22.68 ± 13.81 (n=3) |

## badam

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 54.41 | 75.87 | 63.37 | 80.00 | 0.00 | — | — | — | — | — |
| zero-shot: kraken | 0 | 77.49 | 69.84 | 73.47 | 80.00 | 0.00 | — | — | — | — | — |
| zero-shot: oracle | 0 | 92.76 | 96.29 | 94.49 | 80.00 | 0.00 | — | — | — | — | — |
| zero-shot: paddle | 0 | 59.68 | 81.82 | 69.01 | 80.00 | 0.00 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | 62.84 | 74.66 | 68.24 | 80.00 | 0.00 | — | — | — | — | — |
| zero-shot: surya | 0 | 66.19 | 64.66 | 65.42 | 80.00 | 0.00 | — | — | — | — | — |
| kraken-ft | 1 | 66.03 ± 8.33 (n=3) | 74.68 ± 6.01 (n=3) | 69.36 ± 2.01 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| kraken-ft | 3 | 63.57 ± 2.57 (n=3) | 78.79 ± 1.56 (n=3) | 70.31 ± 0.94 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| kraken-ft | 5 | 67.25 ± 0.55 (n=3) | 69.23 ± 15.90 (n=3) | 67.21 ± 8.47 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unet | 1 | 48.82 ± 10.12 (n=3) | 46.78 ± 11.87 (n=3) | 47.76 ± 11.03 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unet | 3 | 65.40 ± 5.44 (n=3) | 70.36 ± 3.88 (n=3) | 67.70 ± 4.06 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unet | 5 | 68.68 ± 1.85 (n=3) | 58.64 ± 9.58 (n=3) | 62.81 ± 6.03 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unetpp-cc | 1 | 37.96 ± 6.71 (n=3) | 37.56 ± 6.96 (n=3) | 37.63 ± 6.43 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unetpp-cc | 3 | 57.35 ± 9.59 (n=3) | 63.34 ± 10.50 (n=3) | 60.08 ± 9.58 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |
| unetpp-cc | 5 | 61.57 ± 5.96 (n=3) | 67.48 ± 2.42 (n=3) | 64.32 ± 4.32 (n=3) | 80.00 ± 0.00 (n=3) | 0.00 ± 0.00 (n=3) | — | — | — | — | — |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |
| kraken-ft | 1 | — | — | — | — | — |
| kraken-ft | 3 | — | — | — | — | — |
| kraken-ft | 5 | — | — | — | — | — |
| unet | 1 | — | — | — | — | — |
| unet | 3 | — | — | — | — | — |
| unet | 5 | — | — | — | — | — |
| unetpp-cc | 1 | — | — | — | — | — |
| unetpp-cc | 3 | — | — | — | — | — |
| unetpp-cc | 5 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 54.41 |
| zero-shot: kraken | 0 | 77.49 |
| zero-shot: oracle | 0 | 92.76 |
| zero-shot: paddle | 0 | 59.68 |
| zero-shot: paddle-quad | 0 | 62.84 |
| zero-shot: surya | 0 | 66.19 |
| kraken-ft | 1 | 66.03 ± 8.33 (n=3) |
| kraken-ft | 3 | 63.57 ± 2.57 (n=3) |
| kraken-ft | 5 | 67.25 ± 0.55 (n=3) |
| unet | 1 | 48.82 ± 10.12 (n=3) |
| unet | 3 | 65.40 ± 5.44 (n=3) |
| unet | 5 | 68.68 ± 1.85 (n=3) |
| unetpp-cc | 1 | 37.96 ± 6.71 (n=3) |
| unetpp-cc | 3 | 57.35 ± 9.59 (n=3) |
| unetpp-cc | 5 | 61.57 ± 5.96 (n=3) |

## muharaf

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 39.91 | 72.51 | 51.49 | 66.00 | 66.00 | 0.37 | 0.85 | 0.82 | 0.80 | 0.27 |
| zero-shot: kraken | 0 | 90.78 | 91.83 | 91.30 | 66.00 | 66.00 | 4.56 | 6.95 | 6.04 | 7.31 | 5.84 |
| zero-shot: oracle | 0 | 81.26 | 81.22 | 81.24 | 66.00 | 66.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| zero-shot: paddle | 0 | 45.19 | 76.44 | 56.80 | 66.00 | 66.00 | 7.09 | 11.15 | 17.06 | 18.91 | 8.09 |
| zero-shot: paddle-quad | 0 | 45.53 | 69.12 | 54.90 | 66.00 | 66.00 | 11.75 | 18.33 | 26.38 | 25.91 | 13.89 |
| zero-shot: surya | 0 | 62.02 | 62.11 | 62.06 | 66.00 | 66.00 | 13.10 | 22.31 | 23.92 | 26.46 | 17.17 |
| kraken-ft | 1 | 90.70 ± 0.19 (n=3) | 92.12 ± 0.79 (n=3) | 91.40 ± 0.35 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 4.60 ± 0.31 (n=3) | 7.02 ± 0.48 (n=3) | 6.04 ± 0.16 (n=3) | 7.11 ± 0.16 (n=3) | 5.83 ± 0.18 (n=3) |
| kraken-ft | 3 | 90.40 ± 0.68 (n=3) | 92.03 ± 0.26 (n=3) | 91.21 ± 0.44 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 4.48 ± 0.20 (n=3) | 6.76 ± 0.37 (n=3) | 6.36 ± 0.23 (n=3) | 7.49 ± 0.35 (n=3) | 6.12 ± 0.25 (n=3) |
| kraken-ft | 5 | 89.87 ± 1.16 (n=3) | 91.15 ± 0.95 (n=3) | 90.51 ± 1.06 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 4.61 ± 0.02 (n=3) | 6.70 ± 0.31 (n=3) | 6.56 ± 0.30 (n=3) | 7.46 ± 0.08 (n=3) | 6.32 ± 0.24 (n=3) |
| unet | 1 | 34.12 ± 11.17 (n=3) | 30.81 ± 10.03 (n=3) | 32.29 ± 10.52 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 2.12 ± 0.08 (n=3) | 2.94 ± 0.44 (n=3) | 2.83 ± 1.12 (n=3) | 3.42 ± 0.92 (n=3) | 3.18 ± 0.52 (n=3) |
| unet | 3 | 41.55 ± 5.09 (n=3) | 47.27 ± 3.87 (n=3) | 44.20 ± 4.56 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 3.59 ± 1.54 (n=3) | 6.06 ± 3.01 (n=3) | 6.51 ± 2.76 (n=3) | 7.73 ± 3.37 (n=3) | 4.77 ± 2.34 (n=3) |
| unet | 5 | 49.20 ± 8.76 (n=3) | 48.78 ± 10.95 (n=3) | 48.93 ± 9.80 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 8.28 ± 2.03 (n=3) | 11.45 ± 3.08 (n=3) | 11.87 ± 3.04 (n=3) | 14.36 ± 3.17 (n=3) | 13.18 ± 4.22 (n=3) |
| unetpp-cc | 1 | 23.93 ± 5.61 (n=3) | 28.24 ± 11.01 (n=3) | 25.58 ± 7.89 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 1.05 ± 0.86 (n=3) | 1.46 ± 0.97 (n=3) | 1.42 ± 0.90 (n=3) | 2.02 ± 1.28 (n=3) | 2.39 ± 2.61 (n=3) |
| unetpp-cc | 3 | 40.16 ± 5.72 (n=3) | 39.30 ± 4.92 (n=3) | 39.53 ± 4.62 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 4.07 ± 1.59 (n=3) | 6.32 ± 2.09 (n=3) | 6.01 ± 1.95 (n=3) | 7.97 ± 2.08 (n=3) | 6.98 ± 3.17 (n=3) |
| unetpp-cc | 5 | 40.87 ± 5.62 (n=3) | 40.04 ± 12.91 (n=3) | 39.88 ± 9.15 (n=3) | 66.00 ± 0.00 (n=3) | 66.00 ± 0.00 (n=3) | 4.64 ± 1.64 (n=3) | 6.65 ± 3.19 (n=3) | 7.23 ± 3.80 (n=3) | 8.86 ± 5.00 (n=3) | 6.65 ± 2.42 (n=3) |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |
| kraken-ft | 1 | — | — | — | — | — |
| kraken-ft | 3 | — | — | — | — | — |
| kraken-ft | 5 | — | — | — | — | — |
| unet | 1 | — | — | — | — | — |
| unet | 3 | — | — | — | — | — |
| unet | 5 | — | — | — | — | — |
| unetpp-cc | 1 | — | — | — | — | — |
| unetpp-cc | 3 | — | — | — | — | — |
| unetpp-cc | 5 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 49.83 |
| zero-shot: kraken | 0 | 93.51 |
| zero-shot: oracle | 0 | 83.35 |
| zero-shot: paddle | 0 | 55.32 |
| zero-shot: paddle-quad | 0 | 57.00 |
| zero-shot: surya | 0 | 61.11 |
| kraken-ft | 1 | 90.70 ± 0.19 (n=3) |
| kraken-ft | 3 | 90.40 ± 0.68 (n=3) |
| kraken-ft | 5 | 89.87 ± 1.16 (n=3) |
| unet | 1 | 34.12 ± 11.17 (n=3) |
| unet | 3 | 41.55 ± 5.09 (n=3) |
| unet | 5 | 49.20 ± 8.76 (n=3) |
| unetpp-cc | 1 | 23.93 ± 5.61 (n=3) |
| unetpp-cc | 3 | 40.16 ± 5.72 (n=3) |
| unetpp-cc | 5 | 40.87 ± 5.62 (n=3) |

## rasm

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 61.61 | 86.98 | 72.13 | 90.00 | 90.00 | 4.24 | 4.72 | 1.84 | 1.86 | 1.36 |
| zero-shot: kraken | 0 | 86.23 | 88.55 | 87.38 | 90.00 | 90.00 | 9.82 | 14.29 | 6.75 | 8.40 | 6.52 |
| zero-shot: oracle | 0 | 100.00 | 100.00 | 100.00 | 90.00 | 90.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| zero-shot: paddle | 0 | 31.10 | 95.31 | 46.90 | 90.00 | 90.00 | 0.33 | 0.35 | 0.77 | 0.46 | 0.23 |
| zero-shot: paddle-quad | 0 | 32.10 | 91.78 | 47.56 | 90.00 | 90.00 | 0.01 | 0.01 | 0.05 | 0.05 | 0.02 |
| zero-shot: surya | 0 | 73.94 | 74.09 | 74.01 | 90.00 | 90.00 | 2.05 | 2.16 | 2.30 | 2.46 | 2.60 |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 61.61 |
| zero-shot: kraken | 0 | 86.23 |
| zero-shot: oracle | 0 | 100.00 |
| zero-shot: paddle | 0 | 31.10 |
| zero-shot: paddle-quad | 0 | 32.10 |
| zero-shot: surya | 0 | 73.94 |

## vml-ahte

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 76.25 | 82.48 | 79.24 | 10.00 | 10.00 | 14.97 | 18.96 | 2.58 | 2.58 | 2.30 |
| zero-shot: kraken | 0 | 85.82 | 87.20 | 86.50 | 10.00 | 10.00 | 3.98 | 4.12 | 1.48 | 1.47 | 1.44 |
| zero-shot: oracle | 0 | 100.00 | 100.00 | 100.00 | 10.00 | 10.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| zero-shot: paddle | 0 | 88.31 | 93.52 | 90.84 | 10.00 | 10.00 | 1.27 | 1.29 | 0.74 | 0.74 | 0.69 |
| zero-shot: paddle-quad | 0 | 93.72 | 89.92 | 91.78 | 10.00 | 10.00 | 0.19 | 0.19 | 0.00 | 0.00 | 0.00 |
| zero-shot: surya | 0 | 40.71 | 30.46 | 34.85 | 10.00 | 10.00 | 0.72 | 0.77 | 0.74 | 0.74 | 0.47 |
| kraken-ft | 1 | 72.12 ± 23.72 (n=3) | 94.23 ± 2.17 (n=3) | 79.44 ± 17.73 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 4.30 ± 1.93 (n=3) | 4.48 ± 1.98 (n=3) | 2.58 ± 1.04 (n=3) | 2.57 ± 1.04 (n=3) | 2.19 ± 1.25 (n=3) |
| kraken-ft | 3 | 77.56 ± 4.09 (n=3) | 96.62 ± 1.22 (n=3) | 86.00 ± 2.77 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 4.05 ± 0.63 (n=3) | 4.16 ± 0.67 (n=3) | 2.09 ± 0.70 (n=3) | 2.09 ± 0.69 (n=3) | 1.65 ± 0.60 (n=3) |
| kraken-ft | 5 | 83.36 ± 3.61 (n=3) | 96.75 ± 0.43 (n=3) | 89.50 ± 1.86 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 4.95 ± 0.07 (n=3) | 5.11 ± 0.07 (n=3) | 2.21 ± 0.60 (n=3) | 2.22 ± 0.60 (n=3) | 1.84 ± 0.44 (n=3) |
| unet | 1 | 55.11 ± 18.86 (n=3) | 19.17 ± 16.04 (n=3) | 27.05 ± 19.55 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 8.45 ± 11.02 (n=3) | 8.43 ± 11.02 (n=3) | 10.09 ± 13.22 (n=3) | 10.10 ± 13.24 (n=3) | 22.26 ± 23.13 (n=3) |
| unet | 3 | 74.95 ± 3.55 (n=3) | 34.73 ± 10.07 (n=3) | 46.88 ± 9.86 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 17.10 ± 8.42 (n=3) | 17.11 ± 8.51 (n=3) | 20.91 ± 10.19 (n=3) | 20.90 ± 10.16 (n=3) | 43.29 ± 10.85 (n=3) |
| unet | 5 | 73.65 ± 2.99 (n=3) | 37.13 ± 7.06 (n=3) | 49.11 ± 6.89 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 17.73 ± 4.92 (n=3) | 17.73 ± 5.01 (n=3) | 22.14 ± 6.48 (n=3) | 22.18 ± 6.49 (n=3) | 44.13 ± 6.54 (n=3) |
| unetpp-cc | 1 | 66.84 ± 3.92 (n=3) | 23.39 ± 9.54 (n=3) | 33.85 ± 10.95 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 9.28 ± 6.74 (n=3) | 9.35 ± 6.96 (n=3) | 11.07 ± 8.19 (n=3) | 11.08 ± 8.20 (n=3) | 29.17 ± 13.72 (n=3) |
| unetpp-cc | 3 | 73.77 ± 1.82 (n=3) | 37.32 ± 5.14 (n=3) | 49.41 ± 5.03 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 18.83 ± 3.24 (n=3) | 18.85 ± 3.37 (n=3) | 23.62 ± 4.46 (n=3) | 23.65 ± 4.45 (n=3) | 46.54 ± 3.75 (n=3) |
| unetpp-cc | 5 | 77.75 ± 2.77 (n=3) | 45.08 ± 7.02 (n=3) | 56.89 ± 6.28 (n=3) | 10.00 ± 0.00 (n=3) | 10.00 ± 0.00 (n=3) | 25.53 ± 5.70 (n=3) | 25.76 ± 6.02 (n=3) | 31.61 ± 7.04 (n=3) | 31.63 ± 7.02 (n=3) | 55.14 ± 6.04 (n=3) |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |
| kraken-ft | 1 | — | — | — | — | — |
| kraken-ft | 3 | — | — | — | — | — |
| kraken-ft | 5 | — | — | — | — | — |
| unet | 1 | — | — | — | — | — |
| unet | 3 | — | — | — | — | — |
| unet | 5 | — | — | — | — | — |
| unetpp-cc | 1 | — | — | — | — | — |
| unetpp-cc | 3 | — | — | — | — | — |
| unetpp-cc | 5 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 76.25 |
| zero-shot: kraken | 0 | 85.82 |
| zero-shot: oracle | 0 | 100.00 |
| zero-shot: paddle | 0 | 88.31 |
| zero-shot: paddle-quad | 0 | 93.72 |
| zero-shot: surya | 0 | 40.71 |
| kraken-ft | 1 | 72.12 ± 23.72 (n=3) |
| kraken-ft | 3 | 77.56 ± 4.09 (n=3) |
| kraken-ft | 5 | 83.36 ± 3.61 (n=3) |
| unet | 1 | 55.11 ± 18.86 (n=3) |
| unet | 3 | 74.95 ± 3.55 (n=3) |
| unet | 5 | 73.65 ± 2.99 (n=3) |
| unetpp-cc | 1 | 66.84 ± 3.92 (n=3) |
| unetpp-cc | 3 | 73.77 ± 1.82 (n=3) |
| unetpp-cc | 5 | 77.75 ± 2.77 (n=3) |

## vml-moc

### Overall

| method | k | metric/cbad-baseline-p | metric/cbad-baseline-r | metric/cbad-baseline-f | cbad_pages | polygon_pages | metric/line-iou | metric/line-iou@page_mean | metric/detection-rate | metric/detection-rate@page_mean | metric/recognition-accuracy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | 45.67 | 42.61 | 44.09 | 10.00 | 10.00 | 0.52 | 0.52 | 0.00 | 0.00 | 0.00 |
| zero-shot: kraken | 0 | 50.45 | 43.16 | 46.52 | 10.00 | 10.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| zero-shot: oracle | 0 | 100.00 | 100.00 | 100.00 | 10.00 | 10.00 | 100.00 | 100.00 | 100.00 | 100.00 | 100.00 |
| zero-shot: paddle | 0 | 60.66 | 57.42 | 59.00 | 10.00 | 10.00 | 0.36 | 0.36 | 0.16 | 0.12 | 0.13 |
| zero-shot: paddle-quad | 0 | 74.45 | 42.13 | 53.81 | 10.00 | 10.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| zero-shot: surya | 0 | 56.83 | 27.61 | 37.17 | 10.00 | 10.00 | 0.11 | 0.12 | 0.00 | 0.00 | 0.00 |

### Per difficulty bucket: metric/cbad-baseline-p

| method | k | curvature | line_density | marginal_share | orientation_spread | touching_rate |
| --- | --- | --- | --- | --- | --- | --- |
| zero-shot: docufcn | 0 | — | — | — | — | — |
| zero-shot: kraken | 0 | — | — | — | — | — |
| zero-shot: oracle | 0 | — | — | — | — | — |
| zero-shot: paddle | 0 | — | — | — | — | — |
| zero-shot: paddle-quad | 0 | — | — | — | — | — |
| zero-shot: surya | 0 | — | — | — | — | — |

### Pages unseen by kraken's default model: metric/cbad-baseline-p

| method | k | value |
| --- | --- | --- |
| zero-shot: docufcn | 0 | 45.67 |
| zero-shot: kraken | 0 | 50.45 |
| zero-shot: oracle | 0 | 100.00 |
| zero-shot: paddle | 0 | 60.66 |
| zero-shot: paddle-quad | 0 | 74.45 |
| zero-shot: surya | 0 | 56.83 |

