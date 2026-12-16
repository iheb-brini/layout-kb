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
