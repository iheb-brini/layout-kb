# 20261219-experimenter-doclayout-yolo-docstructbench-horae-lsv2-zeroshot

Experiment E-B7-03 (zero-shot transfer), add-on approved by the user on 2026-12-19 as a short job on GPUs 4-5 (cap 1 GPU-h for this run and the TextBite run).
This run scores the released **DocLayout-YOLO DocStructBench checkpoint** on HORAE-LSv2, on the E-B7-03 pack's own test split (109 pages). It uses the views, scorer and protocol of the E-B7-03 zero-shot rows: r-0285/r-0286, r-0309/r-0310, r-0313/r-0314, r-0317/r-0318 and r-1385/r-1386.
Model, env, settings and predictor are identical to `runs/20261219-experimenter-doclayout-yolo-docstructbench-textbite-zeroshot`; see its notes for details.

## What was run
- **Model.** `juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3`, `doclayout_yolo_docstructbench_imgsz1024.pt`, sha256 `9a2ee022…86e2`.
  - Software: doclayout-yolo 0.0.4, torch 2.5.1 cu124, fp32.
  - Settings: imgsz 1024, conf 0.001, NMS IoU 0.7, max 300 boxes, batch 8.
  - The DocLayNet checkpoint of r-0309 used imgsz 1120.
- **Predictor.** `experiments/E-B2-02/predict.py`, unchanged at HEAD. Its image list carries the model's own 10 class names, so nothing is dropped.
- **Data.**
  - Source: Drive `datasets/horae-lsv2/horae-lsv2.zip`, md5 `baa94bbf…` (= catalog). The zip holds the data as E-B7-03 `setup.sh` / `prep_data.py` prepared it, including `HORAE_SIZE_MISMATCH=scale` for the 46 IIIF-downscaled pages.
  - Only `coco/` and `raw/images/` were unzipped.
  - `coco/test.json`: sha256 `b3396a95…9cfc`, the same file as in r-1385. It has 109 pages, exactly the test list of `experiments/E-B7-03/splits/horae-lsv2.json`, and 4,366 boxes; all images are present.
- **Scoring.**
  1. `views.py named-from-coco`;
  2. `views.py build --source docstructbench --mapping mapping_horae-lsv2.json`;
  3. `E-B2-02/eval_coco.py` (pycocotools 2.0.11 COCOeval bbox, default parameters, maxDets 100) on the mapped, agnostic and agnostic-blocks views. Values are in %.

## Label map (ours, not official; `mapping_horae-lsv2.json`, source `docstructbench`)
It was written in the spirit of the existing `doclaynet` entry and fixed before scoring. Existing entries are unchanged.

| DocStructBench class | HORAE class | analogue in the doclaynet entry |
| --- | --- | --- |
| title | rubrication | Title, Section-header -> rubrication |
| plain text | text | Text, List-item -> text |
| figure | copied to miniature, initial and decoration | Picture -> [miniature, initial, decoration] |
| abandon | dropped | Page-header, Page-footer dropped |
| figure_caption, table_caption, table_footnote | dropped | Caption, Footnote dropped |
| table, isolate_formula, formula_caption | dropped | Table, Formula dropped |

- A box copied to three classes competes in each class's AP separately, as for the other detectors.
- Dropped boxes count only in the agnostic views.
- The mapped GT keeps text, rubrication, miniature, initial and decoration (1,505 boxes). agnostic-blocks leaves out GT text_line and single_page.

## Results (values in %; 109/109 pages, 0 failed; mapped view is primary)

| Method | mapped mAP | AP50 | AP75 | AP text | AP rubrication | AP miniature | AP initial | AP decoration | AR100 | agnostic mAP / AP50 | agnostic-blocks mAP / AP50 | mapped pred boxes | pages with mapped preds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **doclayout-yolo DocStructBench ckpt (this run)** | **7.53** | **11.76** | 7.24 | 32.25 | 0.15 | 4.30 | 0.01 | 0.96 | 16.50 | 2.83 / 4.93 | 3.55 / 6.07 | 4,590 | 109 |
| doclayout-yolo DocLayNet ckpt (r-0309/r-0310) | 6.50 | 11.07 | 6.63 | 30.02 | 0.14 | 0.51 | 0.02 | 1.79 | 18.12 | 2.88 / 5.14 | 4.60 / 8.03 | 6,916 | 109 |
| docling-heron (r-0313/r-0314) | 11.96 | 19.27 | 12.65 | 35.25 | 0.55 | 1.78 | 11.59 | 10.60 | 50.78 | 10.06 / 20.08 | 13.22 / 22.37 | 47,951 | 109 |
| aryn-deformable-detr (r-0285/r-0286) | 6.82 | 11.33 | 7.45 | 32.62 | 0.18 | 0.35 | 0.00 | 0.96 | 16.44 | 3.03 / 5.29 | 4.61 / 7.80 | 14,653 | 109 |
| paddleocr-vl v1 (r-0317/r-0318) | 7.60 | 12.32 | 8.05 | 33.41 | 0.00 | 3.00 | 0.40 | 1.21 | 13.01 | 2.41 / 3.66 | 5.35 / 8.70 | 481 | 108 |
| paddleocr-vl-1-5 (r-1385/r-1386) | 9.02 | 13.51 | 9.32 | 39.25 | 0.40 | 0.81 | 0.07 | 4.58 | 13.83 | 3.32 / 5.00 | 6.70 / 9.83 | 620 | 109 |

- **Mapped view.** 7.53 / 11.76 is +1.03 mAP over the DocLayNet checkpoint of the same architecture (6.50 / 11.07). It is level with PaddleOCR-VL v1 (7.60 / 12.32), and below PaddleOCR-VL-1.5 (9.02) and docling-heron (11.96).
  - Text (32.25) is in the usual 30-39 range.
  - Miniature (4.30) is the highest of all six methods.
  - Rubrication, initial and decoration stay near 0, as for every model except heron (initial 11.6, decoration 10.6).
- **Agnostic views.** 2.83 / 4.93 and 3.55 / 6.07 (agnostic-blocks) are among the lowest: the model gives few boxes (3,353 raw, 31 per page) and many do not match HORAE's regions.
- **Box sizes (mapped).** There are no small GT boxes; AP_m 0.00 and AP_l 7.55.

### Confusion diagnostic (`confusion_diagnostic.json`)
- Method: each raw box with score ≥ 0.3 gets the class of its best-IoU GT box (IoU ≥ 0.5), or `none`.
  - `plain text` → text 51, none 16.
  - `figure` → single_page 35, none 33, text 14, decoration 4, miniature 1. The model often calls the whole page, or a whole text block, a figure. Through the copy rule those boxes become false positives in miniature, initial and decoration.
  - `abandon` → none 13.
  - `title`: none of the 228 boxes scores ≥ 0.3 (highest 0.21), so rubrications are hardly found.
- This diagnostic was computed after scoring. The map was not changed because of it.

## Cost
- **Scored run.** 48 s wall = **0.013 GPU-h**, one process on physical GPU 5 (bus 99:00, PID 3843100). The per-process samples show it on no other GPU, and predict.py printed `CUDA_VISIBLE_DEVICES = 5`.
  - Speed: 0.426 s/page in the predict loop, 0.440 s/page wall. Decoding the large JPEGs dominates.
  - Peak GPU memory sampled: 2,454 MiB.
- **All GPU work of this job** (16-page smoke + TextBite on GPU 4 + this run on GPU 5): 164 GPU-s = **0.046 GPU-h** of the 1 GPU-h cap, wall clock 16:54:40-16:56:39 CET.

## Deviations
- The data come from the Drive zip of the prepared data, not from a fresh `setup.sh` / `prep_data.py` run (as in r-1385).
- The checkpoint's own input size (1024) was used.

## Code changes (uncommitted)
- Same as the TextBite run:
  - `experiments/E-B7-03/views.py` (`docstructbench` source and label list);
  - `docstructbench` entries in `mapping_horae-lsv2.json` and `mapping_textbite.json`.

## Files (not in the repo)
- Predictions: `$DATA_ROOT/_preds/docstructbench-historical/horae-lsv2/` (`pred.json` with 3,353 boxes, `named.json`, `views/`, log, GPU samples).
- Data and work files: `$DATA_ROOT/_work/docstructbench-historical/` (`horae/horae-lsv2/{coco,raw/images}`, `dl/horae/horae-lsv2.zip`, scripts, `scores/`, `logs/`).

## Archive

Predictions, views, scores and logs: Drive `experiments/E-B7-03/docstructbench-historical-outputs.tar.zst` (md5 484f98ad703d7405a109ba03a4e97b98, 57 files). Local copies deleted 2026-12-19. Result rows: `results/inbox/20261219-experimenter-doclayout-yolo-docstructbench-horae-lsv2-zeroshot.csv` (ids assigned by the curator).
