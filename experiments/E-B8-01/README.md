# E-B8-01 (small version): degradation sweep

**Question:** how much does mAP drop under blur, noise, compression, skew and low resolution?

Row `E-B8-01` in `resources/experiments.csv`. Approved by the owner on 2026-12-16 as a cut-down version: 3 detectors x 5 degradations x 3 levels on 500 DocLayNet test pages, GPUs 1-4 of the DGX. The full grid (cluster, over 40 GPU-hours) stays open.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...
SKIP_DETR=0 SKIP_DOCLAYNET=1 bash ../E-B2-04/setup.sh                              # environments, released YOLO weights
python $KB_ROOT/scripts/drive_catalog.py get ds-doclaynet                           # if DocLayNet is not on the machine
python $KB_ROOT/scripts/drive_catalog.py get m-ours-doclayout-yolo-doclaynet-15ep   # our YOLO (E-B2-04)
GPUS="1 2 3 4" bash run.sh
```

## Data

500 of the 4,999 DocLayNet test pages, drawn at random with seed 801 (`make_subset.py`): 6,466 boxes. Rare classes are thin here (29 Title and 36 Footnote boxes), so read per-class numbers with care. The absolute mAP differs from the full test set; the comparison is always against `clean` on the same 500 pages.

## Models

| Name | Weights | Input |
| --- | --- | --- |
| `doclayout-yolo-released` | juliozhao DocLayNet checkpoint, as in E-B2-02 | 1120 |
| `doclayout-yolo-ours` | E-B2-04, 15 epochs | 1120 |
| `rtdetrv2-r50-ours` | E-B2-04, 12 epochs | 640 x 640 |

## Degradations (`degrade.py`)

| Kind | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- |
| Gaussian blur, sigma (px, page is 1025 px) | 1 | 2 | 3 |
| Gaussian noise, std (grey levels) | 15 | 35 | 60 |
| JPEG quality | 30 | 15 | 5 |
| Low resolution, fraction of the side, scaled back up | 0.5 | 0.35 | 0.25 |
| Skew, degrees | 1 | 3 | 5 |

- The levels are our own choice, not a published benchmark's, so the numbers are not comparable with PubLayNet-P or M6Doc-P.
- Pages are degraded in memory; noise is seeded per page, so all models see identical pages.
- Skew turns the page, so its ground truth is rotated too, then enclosed in an upright box. Wide, flat boxes grow a lot (a 600 px line at 5 degrees gains about 52 px of height), so part of the skew drop comes from this box convention and not only from the detector.
- RT-DETRv2 sees 640 px input against 1120 for YOLO, so it loses fine detail even on clean pages. Differences under blur and low resolution mix architecture with input size.

## Checks

- `test_degrade.py`: rotated boxes match PIL's rotation to within 0.5 px, and every condition is repeatable.
- `predict_sweep.py` on clean pages gives exactly the boxes of E-B2-04's `predict_yolo.py` (16 pages).
- Scoring is `../E-B2-02/eval_coco.py`, unchanged.

## Results (2026-12-16)

mAP@[.5:.95] on the 500 pages, drop from clean in brackets (rows r-0495..r-0542):

| Degradation | Level | YOLO released | YOLO ours | RT-DETRv2 ours |
| --- | --- | ---: | ---: | ---: |
| clean |  | 77.6 | 75.6 | 77.8 |
| blur | 1.0 | 77.4 (-0.2) | 74.5 (-1.1) | 75.7 (-2.1) |
| blur | 2.0 | 73.7 (-3.9) | 69.6 (-5.9) | 64.5 (-13.3) |
| blur | 3.0 | 61.4 (-16.2) | 53.1 (-22.4) | 46.8 (-31.0) |
| noise | 15.0 | 75.1 (-2.5) | 71.4 (-4.2) | 76.1 (-1.7) |
| noise | 35.0 | 63.6 (-14.0) | 47.8 (-27.8) | 70.8 (-7.0) |
| noise | 60.0 | 28.2 (-49.4) | 8.5 (-67.1) | 59.6 (-18.2) |
| jpeg | 30 | 71.2 (-6.4) | 67.9 (-7.6) | 76.9 (-0.9) |
| jpeg | 15 | 68.2 (-9.4) | 65.3 (-10.3) | 75.9 (-1.9) |
| jpeg | 5 | 64.9 (-12.7) | 62.0 (-13.6) | 72.5 (-5.3) |
| lowres | 0.5 | 76.4 (-1.3) | 72.5 (-3.1) | 76.2 (-1.6) |
| lowres | 0.35 | 70.7 (-7.0) | 63.1 (-12.4) | 72.6 (-5.2) |
| lowres | 0.25 | 57.3 (-20.3) | 51.0 (-24.6) | 66.5 (-11.3) |
| skew | 1.0 | 55.5 (-22.1) | 55.5 (-20.1) | 64.8 (-13.0) |
| skew | 3.0 | 40.0 (-37.7) | 35.4 (-40.2) | 47.7 (-30.1) |
| skew | 5.0 | 23.9 (-53.8) | 15.8 (-59.8) | 37.7 (-40.1) |
| mean of the 15 | | 60.5 | 54.2 | 65.6 |

- On clean pages the three are within about 2 points. Over the 15 degradations RT-DETRv2 keeps the most (mean 65.6), then the released YOLO (60.5), then our YOLO (54.2).
- RT-DETRv2 is better under noise, JPEG, strong low resolution and skew. It is clearly worse under blur (-31.0 against -16.2 at sigma 3).
- Architecture is not isolated. RT-DETRv2 reads the page at 640 px: shrinking averages out noise and JPEG blocks, which may explain part of its lead there. Training recipe and length differ too.
- Our YOLO is weaker than the released one almost everywhere, most of all under noise (8.5 against 28.3 at std 60). The clean-page gap (2.1 points) hides this.
- Skew hurts every model most. At 1 degree AP50 barely moves (-1.2 to -2.2) while mAP falls 13 to 22 points: regions are still found, but box edges are off. Part of that is our ground-truth convention (README), so do not read the skew rows as pure detector error.
- Not measured: run-to-run spread, confidence intervals, several degradations at once, real scans.
