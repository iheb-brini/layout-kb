# E-B6-01 add-on: DocLayout-YOLO (DocStructBench checkpoint) zero-shot on DocLayNet test

The user approved this on 2026-12-19 as a short job on GPUs 4-5 (cap 2 GPU-h for both models).

The released DocStructBench detector was never trained on DocLayNet. It was run on all 4,999 DocLayNet v1.0 test pages and scored with the scorer of the DocLayNet-trained rows r-0189..r-0194 (E-B2-02). This is the reverse of `runs/20261219-experimenter-doclayout-yolo-docstructbench-omnidocbench-layout`.

## What was run
- **Model.**
  - Checkpoint: `juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3`, file `doclayout_yolo_docstructbench_imgsz1024.pt`, sha256 `9a2ee022…86e2`. It was restored from Drive `models/doclayout-yolo-docstructbench-weights.tar.zst` and the sha256 was re-checked.
  - Software: doclayout-yolo 0.0.4, torch 2.5.1 cu124, fp32. The env's package list is identical to the OmniDocBench run's.
  - Settings: imgsz 1024, conf 0.001, NMS IoU 0.7, max 300 boxes, batch 8. These are the E-B2-02 DocLayout-YOLO settings except imgsz, which is the checkpoint's own (`train_args.imgsz`, file name). The DocLayNet checkpoint of r-0191 uses 1120.
- **Predictor.** `experiments/E-B2-02/predict.py`, unchanged at HEAD, so it includes the `torch.cuda.init()` GPU fix.
  - Its image list (`doclaynet_zeroshot.py images`) carries the model's own 10 class names as categories. The by-name check therefore maps each class to itself and drops nothing.
- **Data.**
  - DocLayNet v1.0 core, official test split: 4,999 PNG pages, all 1025×1025 (checked from the PNG headers), 66,531 GT boxes in 11 classes.
  - GT file: the official `COCO/test.json` (sha256 `37ccce8c…4fe1`), the same file E-B2-02 scored against.
  - Source: Drive `datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00..07`. All 8 part md5s and the whole-stream md5 `d179c5fe…` (= the catalog value) match. Only `COCO/test.json` and the 4,999 test PNGs were extracted.
- **Coordinates.** The model predicts on the 1025-px PNG and returns boxes in that pixel frame, which is the GT frame. No scaling is applied.

## Label map (ours, not official; `label_map.json`, code in `experiments/E-B6-01/doclaynet_zeroshot.py`)
- **Rule:**
  - Each model class gets one DocLayNet target, and boxes are never copied.
  - A model class that merges several DocLayNet classes goes to the one that holds most of it by definition. The others become unreachable.
  - The map was fixed before scoring. The confusion diagnostic below was computed afterwards and was not used to change it.

| DocStructBench class | DocLayNet class | why |
| --- | --- | --- |
| title | Section-header | DocStructBench/OmniDocBench `title` covers document and section titles, and most of them are section headings. **Title is unreachable.** |
| plain text | Text | It includes list items. **List-item is unreachable.** |
| abandon | Page-header if the box's vertical centre is in the upper half of the page, else Page-footer | `abandon` = headers, footers, page numbers, page footnotes, margin notes, with no top/bottom label |
| figure | Picture | |
| figure_caption, table_caption | Caption | DocLayNet has a single Caption class |
| table | Table | |
| table_footnote | Footnote | DocLayNet's Footnote was assumed to cover notes under tables. The diagnostic shows DocLayNet mostly labels them Text (see below) |
| isolate_formula | Formula | display formula |
| formula_caption | dropped | equation number, which has no DocLayNet class; kept in the agnostic view |

- **Reachable (mapped view, 9 classes):** Caption, Footnote, Formula, Page-footer, Page-header, Picture, Section-header, Table, Text.
- **Unreachable:** List-item (10,522 GT boxes) and Title (335). Together they are 16.3 % of the GT boxes.

## Views (all scored by `experiments/E-B2-02/eval_coco.py`: pycocotools 2.0.11 COCOeval bbox, default parameters, maxDets 100, values in %)
- **mapped (primary).** The GT keeps only the 9 reachable classes (55,674 boxes). The mapped predictions (268,977 boxes) are scored per class.
- **full11.** All 11 GT classes with the same predictions. List-item and Title get AP 0.
- **agnostic.** Every GT box (66,531) is one class, and so is every raw box (275,033, `formula_caption` included). There is no extra NMS. This is the convention of r-0624..r-0629 and `experiments/E-B7-03/views.py`.
- **agnostic-mapped (diagnostic).** The same as agnostic, but without the 6,056 `formula_caption` boxes.

## Result (4,999/4,999 pages, 0 failed; 4,995 pages have at least one box)

| view | mAP | AP50 | AP75 | Caption | Footnote | Formula | List-item | Page-footer | Page-header | Picture | Section-header | Table | Text | Title |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **mapped (9 cl.)** | **37.40** | **59.39** | 34.71 | 30.83 | 0.14 | 17.84 | – | 31.47 | 31.51 | 48.08 | 42.40 | 67.83 | 66.53 | – |
| full11 | 30.60 | 48.59 | 28.40 | 30.83 | 0.14 | 17.84 | 0 | 31.47 | 31.51 | 48.08 | 42.40 | 67.83 | 66.53 | 0 |
| agnostic | 53.41 | 76.95 | 54.81 | | | | | | | | | | | |
| agnostic-mapped | 54.23 | 78.36 | 55.60 | | | | | | | | | | | |
| *DocLayout-YOLO DocLayNet ckpt (r-0191/r-0192), 11 cl.* | 76.28 | 90.52 | 81.19 | 75.26 | 68.92 | 74.63 | 82.35 | 61.78 | 74.72 | 76.96 | 71.87 | 84.04 | 85.61 | 82.91 |
| *same, mean over the 9 mapped classes* | 74.87 | | | | | | | | | | | | | |
| *docling-heron (r-0189/r-0190), 11 cl.* | 68.90 | 86.19 | 74.59 | 73.63 | 72.82 | 65.18 | 79.03 | 52.70 | 71.18 | 78.29 | 62.87 | 83.61 | 83.49 | 35.07 |
| *same, mean over the 9 mapped classes* | 71.53 | | | | | | | | | | | | | |
| *class-agnostic: DocLayNet ckpt r-0624 / heron r-0627* | 81.90 / 78.39 | | | | | | | | | | | | | |

- **Main gap.** On the same 9 classes the DocLayNet-trained checkpoint of the same architecture scores 74.87, against 37.40 zero-shot (−37.5 mAP). Its AP50 over all 11 classes is 90.5, against 59.4 here.
  - The class-agnostic gap is smaller, 53.4 against 81.9 (−28.5): the model finds many regions but draws them to its own box conventions.
- **Relative to the trained models, the zero-shot model is**:
  - closest on Table (67.8 vs 84.0) and Text (66.5 vs 85.6);
  - furthest on Formula (17.8 vs 74.6) and Footnote (0.1 vs 68.9).
- **Footnote ≈ 0 is a map/convention effect.**
  - `table_footnote` boxes mostly land on DocLayNet Text (295) or Caption (71), and only 11 on Footnote.
  - DocLayNet's page footnotes come out as `abandon` and are therefore sent to Page-footer.
- **Box sizes (mapped).** AP_s 16.3, AP_m 22.7, AP_l 38.2.

### Confusion diagnostic (`view_stats.json`)
- Method: each raw box with score ≥ 0.3 is assigned the class of its best-IoU GT box (IoU ≥ 0.5), or no match.
  - `title` → Section-header 6,273, Title 179, none 664.
  - `plain text` → Text 24,759, List-item 2,832, none 3,162. With List-item unreachable, those 2,832 count as false positives in Text.
  - `abandon` → Page-footer 3,553, Page-header 2,387, none 1,335, Footnote 131. The top/bottom rule picked 21,958 Page-header and 22,340 Page-footer boxes over all scores.
  - `table_caption` → Text 340, Section-header 304, Caption 285. DocLayNet appears to label many table titles as Section-header or Text.
  - `formula_caption` → none 1,754. This is consistent with DocLayNet having no separate box for equation numbers.
- Because a different map would change the per-class AP, the mapped number belongs to this map only.

## Cost
- **Scored run.** 209 s wall = **0.058 GPU-h**, one process on physical GPU 4 (bus 93:00, PID 3733596 in the per-process samples; no sample of it on any other GPU), model load included.
  - Speed: 0.041 s/page in the predict loop, 0.042 s/page wall.
  - Peak GPU memory sampled: 2,454 MiB.
- **Smoke test** (20 pages, GPU 4): 12 s.
- **GPU work of both models together**, including smokes and the PaddleOCR-VL threshold diagnostic, is in the PaddleOCR-VL-1.5 run's notes: well under the 2 GPU-h cap.

## Code changes (uncommitted)
- `experiments/E-B6-01/doclaynet_zeroshot.py` (new) holds:
  - the image list and page list;
  - named boxes from predict.py or PaddleOCR-VL output;
  - the two label maps;
  - the views and the confusion diagnostic.
- No existing file was changed. `predict.py` already holds the GPU fix at HEAD.

## Files (not in the repo)
- **Predictions.** `$DATA_ROOT/_preds/doclaynet-zeroshot-general/doclayout-yolo-docstructbench/`:
  - `images.json`;
  - `full/pred.json` (275,033 boxes) and `full/named.json`;
  - the smoke output and the GPU samples.
- **Views, per-view metrics and eval logs.** `$DATA_ROOT/_work/doclaynet-zeroshot-general/scores/doclayout-yolo-docstructbench/`.
- **Data, env and weights restored for this run.**
  - `$DATA_ROOT/doclaynet/raw` (test only, 1.9 GB);
  - `$DATA_ROOT/_envs/E-B2-02-doclayout-yolo`;
  - `$DATA_ROOT/_weights/doclayout-yolo-docstructbench`;
  - `$DATA_ROOT/_weights/doclayout-yolo-doclaynet-docsynth`, which `setup.sh` fetched as a side effect and this run does not use.

## Archive

Predictions, view files, scores and logs: Drive `experiments/E-B6-01/doclaynet-zeroshot-general-outputs.tar.zst` (md5 8862ade91f46c0fd174d89a5109206ec, 10124 files). Local copies deleted 2026-12-19. Result rows: `results/inbox/20261219-experimenter-doclayout-yolo-docstructbench-doclaynet-zeroshot.csv` (ids assigned by the curator).
