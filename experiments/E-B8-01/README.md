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
- Not measured here: run-to-run spread, confidence intervals, several degradations at once (all three in the follow-up below), real scans (still open).

## Follow-up (2026-12-19): combined degradations, seed spread, confidence intervals

Same 500 pages (`subset.json` unchanged), same three weight files (sha256 equal to the 2026-12-16 `config.yaml`), GPUs 4-5 of the DGX. Run folders `runs/20261219-experimenter-<model>-doclaynet-degraded-ext`.

```bash
GPUS="4 5" EXT_ROOT=... OLD=$DATA_ROOT/_work/E-B8-01 bash run_ext.sh   # OLD = the 2026-12-16 work folder (exp-E-B8-01 on Drive)
```

### What was added

- `degrade.py`: four combined kinds. The parts are applied **left to right, in the order of the name**, and level k applies every part at its own level k. The five single kinds are unchanged byte for byte (checked against commit e0c426b in `test_degrade.py`).

| Kind | Order applied | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- | --- |
| `blur+noise` | blur, then noise | sigma 1 / std 15 | 2 / 35 | 3 / 60 |
| `lowres+jpeg` | low resolution (down and back up), then JPEG of the full-size page | 0.5 / q30 | 0.35 / q15 | 0.25 / q5 |
| `skew+noise` | skew, then noise | 1 deg / std 15 | 3 / 35 | 5 / 60 |
| `skew+blur+jpeg` ("scan-like") | skew, then blur, then JPEG | 1 deg / 1 / q30 | 3 / 2 / q15 | 5 / 3 / q5 |

- Combinations with skew are scored against `gt-skew-<k>.json`, as skew alone.
- Seed offset: noise draws from `default_rng([801 + K, image_id])`; `predict_sweep.py --seed-offset K` writes `pred-<condition>.sK.json`. K = 0 (default) gives the 2026-12-16 pages exactly. The random conditions (noise, blur+noise, skew+noise, 3 levels each) were run at K = 1 and 2; inside a combination the noise is the same draw as noise alone for that page and K.
- `bootstrap_ci.py`: page bootstrap, 1000 resamples (seed 0), CPU. COCOeval matching runs once; a page drawn c times gets weight c in the accumulate step, which equals scoring the duplicated pages (checked exactly on two resamples). The same resamples serve every condition, so the drop from clean has a paired interval. Percentile intervals; their midpoint sits up to 0.6 points above the point estimate (resampling skews mAP slightly upward).
- `score_ext.py`, `run_ext.sh`: scoring and run folders for the follow-up.

### Sanity check

clean, blur-2 and noise-3 (seed 0) were rerun for every model: the prediction files are identical to the 2026-12-16 ones (same boxes and scores), so the mAP values are equal (77.64 / 73.70 / 28.25 released YOLO, 75.57 / 69.64 / 8.48 our YOLO, 77.81 / 64.55 / 59.59 RT-DETRv2).

### Results: combined degradations

mAP@[.5:.95] on the 500 pages, drop from clean in brackets, seed 0:

| Degradation | Level | YOLO released | YOLO ours | RT-DETRv2 ours |
| --- | --- | ---: | ---: | ---: |
| clean |  | 77.6 | 75.6 | 77.8 |
| blur+noise | 1 | 71.4 (-6.2) | 66.8 (-8.8) | 72.4 (-5.5) |
| blur+noise | 2 | 0.7 (-76.9) | 0.7 (-74.9) | 37.1 (-40.7) |
| blur+noise | 3 | 0.1 (-77.5) | 0.0 (-75.5) | 6.9 (-70.9) |
| lowres+jpeg | 1 | 71.5 (-6.1) | 65.9 (-9.7) | 75.2 (-2.6) |
| lowres+jpeg | 2 | 64.4 (-13.2) | 58.7 (-16.9) | 70.9 (-7.0) |
| lowres+jpeg | 3 | 55.9 (-21.8) | 51.6 (-24.0) | 60.2 (-17.6) |
| skew+noise | 1 | 54.0 (-23.6) | 52.7 (-22.9) | 61.7 (-16.1) |
| skew+noise | 2 | 26.3 (-51.3) | 15.2 (-60.4) | 39.9 (-37.9) |
| skew+noise | 3 | 1.3 (-76.3) | 0.5 (-75.1) | 20.4 (-57.4) |
| skew+blur+jpeg | 1 | 54.3 (-23.3) | 51.1 (-24.5) | 63.5 (-14.3) |
| skew+blur+jpeg | 2 | 23.7 (-54.0) | 21.1 (-54.5) | 35.7 (-42.1) |
| skew+blur+jpeg | 3 | 1.4 (-76.2) | 2.1 (-73.5) | 11.2 (-66.6) |
| mean of the 12 | | 35.4 | 32.2 | 46.3 |

- Blur followed by noise is far worse than the two alone. At level 2 both YOLO models fall to 0.7 mAP (blur-2 alone 73.7, noise-2 alone 63.6 for the released model) and return a tenth (released) to a seventh (ours) of the boxes; RT-DETRv2 keeps 37.1. Adding the two single drops would predict about 60 (released YOLO) and 57 (RT-DETRv2). The pages are still easy to read by eye (checked on a crop), so this is a model failure, not a broken page.
- Low resolution then JPEG costs about as much as the worse of the two alone for both YOLO models (level 3, released: 55.9 against 57.3 and 64.9) and about the sum of both drops for RT-DETRv2.
- Skew + noise and the scan-like combination are roughly additive at levels 1-2 (within about 3 points of the summed single drops; our YOLO under skew+noise-2 is the exception, 15.2 against 7.6 predicted). At level 3 both YOLO models are near zero; RT-DETRv2 keeps 20.4 and 11.2.
- RT-DETRv2 keeps the most under every combination at every level. The input-size caveat above (640 against 1120 px) still applies.

### Results: seed spread (3 noise draws)

Range of mAP over seed offsets 0, 1, 2 is at most 0.78 points (released YOLO, noise-3), median 0.22 over the 27 model x condition cells. Means (min-max):

| Condition | YOLO released | YOLO ours | RT-DETRv2 ours |
| --- | --- | --- | --- |
| noise-1 | 75.13 (75.11-75.14) | 71.59 (71.38-71.71) | 76.20 (76.09-76.26) |
| noise-2 | 63.55 (63.38-63.65) | 48.20 (47.79-48.52) | 70.61 (70.31-70.77) |
| noise-3 | 27.93 (27.47-28.25) | 8.48 (8.38-8.57) | 59.66 (59.44-59.95) |
| blur+noise-1 | 71.50 (71.39-71.68) | 66.63 (66.55-66.77) | 72.46 (72.35-72.59) |
| blur+noise-2 | 0.76 (0.71-0.82) | 0.78 (0.72-0.88) | 36.85 (36.66-37.09) |
| blur+noise-3 | 0.15 (0.14-0.18) | 0.09 (0.03-0.15) | 7.07 (6.93-7.22) |
| skew+noise-1 | 53.94 (53.85-54.01) | 52.43 (52.29-52.66) | 61.63 (61.58-61.70) |
| skew+noise-2 | 26.55 (26.33-26.69) | 15.27 (15.16-15.48) | 39.83 (39.76-39.93) |
| skew+noise-3 | 1.36 (1.32-1.38) | 0.43 (0.35-0.47) | 20.55 (20.44-20.61) |

The noise draw matters much less than which pages are in the sample: the page-bootstrap standard deviation is about 1.0-1.6 points for every mAP above 20.

### Results: page-bootstrap 95% intervals

| Condition | YOLO released | YOLO ours | RT-DETRv2 ours |
| --- | --- | --- | --- |
| clean | 77.64 (75.28-79.96) | 75.57 (73.41-78.13) | 77.81 (75.75-80.14) |
| blur-3 | 61.41 (58.99-64.72) | 53.13 (50.12-56.39) | 46.81 (44.52-49.59) |
| noise-3 | 28.25 (25.56-31.46) | 8.48 (7.52-10.09) | 59.59 (56.83-62.58) |
| jpeg-3 | 64.94 (62.60-67.44) | 61.97 (59.66-64.67) | 72.49 (70.23-75.01) |
| lowres-3 | 57.33 (54.98-59.98) | 50.96 (48.29-53.87) | 66.49 (64.26-68.89) |
| skew-3 | 23.88 (22.04-26.57) | 15.77 (14.50-17.87) | 37.74 (36.00-40.68) |
| blur+noise-3 | 0.14 (0.06-0.23) | 0.03 (0.01-0.08) | 6.93 (6.39-8.17) |
| lowres+jpeg-3 | 55.87 (53.37-58.54) | 51.60 (48.79-54.56) | 60.16 (57.55-63.20) |
| skew+noise-3 | 1.32 (1.16-1.78) | 0.47 (0.36-0.79) | 20.44 (19.13-22.77) |
| skew+blur+jpeg-3 | 1.44 (1.28-1.84) | 2.12 (1.87-2.57) | 11.23 (10.23-13.00) |

- The clean intervals of the three models overlap: the 2-point clean gaps are not resolved by 500 pages (these are per-model intervals; no paired model comparison was run).
- Every level-3 drop from clean has a paired interval far from zero; the smallest is RT-DETRv2 under jpeg-3, 5.3 (4.6-6.1). Paired drop intervals are in each run folder's `table.md`.
- Most level-3 differences between models are larger than the intervals (for example blur-3: 61.4 released YOLO against 46.8 RT-DETRv2), so the 2026-12-16 ranking per degradation holds.
