# 20261219-experimenter-doclayout-yolo-docstructbench-textbite-zeroshot

Experiment E-B7-03 (zero-shot transfer), add-on approved by the user on 2026-12-19 as a short job on GPUs 4-5 (cap 1 GPU-h for this run and the HORAE run).
This run scores the released **DocLayout-YOLO DocStructBench checkpoint** on the full TextBite v1.0.2 test split (964 pages). It uses the views, scorer and protocol of the E-B7-03 zero-shot rows: r-0287/r-0288, r-0311/r-0312, r-0315/r-0316 and r-1383/r-1384.
It completes the cross-dataset picture for this checkpoint, next to `runs/20261219-experimenter-doclayout-yolo-docstructbench-omnidocbench-layout` and `runs/20261219-experimenter-doclayout-yolo-docstructbench-doclaynet-zeroshot`.

## What was run
- **Model.**
  - Checkpoint: `juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3`, file `doclayout_yolo_docstructbench_imgsz1024.pt`, sha256 `9a2ee022…86e2`. It was restored from Drive `models/doclayout-yolo-docstructbench-weights.tar.zst` (md5 `ac1dc1b5…`) and the sha256 was re-checked.
  - Software: doclayout-yolo 0.0.4, torch 2.5.1 cu124, fp32. The env was rebuilt with `E-B2-02/setup.sh`; its package list is identical to the one in the DocLayNet zero-shot run (diffed).
  - Settings: imgsz 1024, conf 0.001, NMS IoU 0.7, max 300 boxes, batch 8, as in today's OmniDocBench and DocLayNet runs of this checkpoint.
  - The DocLayNet checkpoint of r-0311 used imgsz 1120. The other settings are the same.
- **Predictor.** `experiments/E-B2-02/predict.py`, unchanged at HEAD (it holds the `torch.cuda.init()` GPU fix).
  - Its image list (`E-B6-01/doclaynet_zeroshot.py images --classes docstructbench`) carries the model's own 10 class names. predict.py therefore maps each class to itself and drops nothing.
- **Data.**
  - GT: `coco/test.json` from Drive `datasets/textbite/coco.zip`, sha256 `aaf8d54b…cb17`. That is the same file as in r-1383 and in `$DATA_ROOT/textbite/coco/test.json`. It has 964 pages and 16,397 boxes: text 9,498, title 6,213 and page-number 686.
  - Images: the 964 JPEGs in `$DATA_ROOT/textbite/raw/v1.0.2/images`, only read (another session md5-checked them against the Drive tar today).
- **Scoring.**
  1. `views.py named-from-coco`;
  2. `views.py build --source docstructbench --mapping mapping_textbite.json`;
  3. `E-B2-02/eval_coco.py`: pycocotools 2.0.11 COCOeval bbox, default parameters, maxDets 100. Values are in %.

## Label map (ours, not official; `mapping_textbite.json`, source `docstructbench`)
It was written in the spirit of the existing `doclaynet` entry (the DocLayNet detectors' rows) and fixed before scoring. Existing entries are unchanged.

| DocStructBench class | TextBite class | analogue in the doclaynet entry / reason |
| --- | --- | --- |
| title | title | Title, Section-header -> title |
| plain text | text | Text, List-item -> text |
| figure_caption, table_caption | text | Caption -> text |
| table_footnote | text | Footnote -> text |
| **abandon** | **page-number** | Page-header, Page-footer -> page-number |
| figure, table, isolate_formula | dropped | Picture, Table, Formula dropped |
| formula_caption | dropped | equation number; no DocLayNet counterpart, and the PP `formula_number` is dropped too |

- **Page-number rule (decision).** Every `abandon` box goes to page-number, by its label alone. No position or size rule is used.
  - `abandon` covers headers, footers, page numbers, page footnotes and margin notes. TextBite annotates only page numbers, not running headers or footers (arXiv 2503.16664 Sec. 3.2).
  - The rule matches what the DocLayNet detectors got (both Page-header and Page-footer -> page-number). It is the simplest choice, and it needs no tuning on the test pages.
  - The cost of this choice is visible below: most high-scoring `abandon` boxes are not page numbers.
- Dropped boxes count only in the agnostic view.

## Results (values in %; full test split, 964/964 pages, 0 failed; mapped view is primary)

| Method | mapped mAP | AP50 | AP75 | AP text | AP title | AP page-number | AR100 | agnostic mAP | agnostic AP50 | mapped pred boxes | pages with mapped preds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **doclayout-yolo DocStructBench ckpt (this run)** | **10.57** | **18.41** | 9.85 | 19.55 | 9.48 | 2.67 | 34.40 | 14.91 | 23.26 | 88,179 | 964 |
| doclayout-yolo DocLayNet ckpt (r-0311/r-0312) | 10.19 | 22.30 | 7.79 | 17.88 | 8.05 | 4.63 | 30.25 | 13.20 | 21.22 | 115,681 | 960 |
| docling-heron (r-0315/r-0316) | 10.58 | 18.93 | 9.73 | 18.19 | 11.17 | 2.40 | 35.51 | 13.60 | 21.45 | 253,754 | 964 |
| aryn-deformable-detr (r-0287/r-0288) | 8.07 | 17.08 | 6.17 | 12.86 | 7.03 | 4.32 | 22.35 | 9.73 | 16.20 | 78,593 | 964 |
| paddleocr-vl v1, layout-only check (r-1383 run, `check_v1_layout_only`) | 18.97 | 37.15 | 14.06 | 20.78 | 8.90 | 27.23 | 36.54 | 15.69 | 23.94 | 30,577 | 963 |
| paddleocr-vl-1-5 (r-1383/r-1384) | 19.76 | 39.81 | 14.57 | 22.33 | 10.90 | 26.05 | 36.06 | 16.49 | 24.57 | 28,460 | 964 |

- **Mapped view.**
  - The DocStructBench checkpoint lands with the DocLayNet detectors: 10.57 mAP, against 10.19 (same architecture, DocLayNet checkpoint) and 10.58 (heron).
  - It has the best text AP of the three detectors (19.55) and the best AP75 (9.85), but a lower AP50 than the DocLayNet checkpoint (18.41 vs 22.30).
  - It stays about half of PaddleOCR-VL. Most of that gap is page-number (2.67 vs 26-27). The PP models have a dedicated `number` class, while `abandon` lumps page numbers in with headers and margin notes.
- **Agnostic view (no class table).** 14.91 / 23.26 is the best of the four detectors (DocLayNet checkpoint 13.20 / 21.22, heron 13.60 / 21.45), below PaddleOCR-VL (15.69-16.49).
- **Box sizes (mapped).** AP_s 1.38, AP_m 3.40, AP_l 11.66.

### Confusion diagnostic (`confusion_diagnostic.json`)
- Method: each raw box with score ≥ 0.3 gets the class of its best-IoU GT box (IoU ≥ 0.5), or `none`.
  - `abandon`: 1,538 of 14,415 boxes score ≥ 0.3. Of those, 285 match a page-number box, 30 match text or title, and 1,223 match nothing.
    - The unmatched boxes are mostly running headers, catchwords and margin notes, which TextBite leaves unannotated. Page-number AP is low because these outrank many true page numbers.
    - A position or size rule might separate them, but it was not tried, to avoid tuning on the test pages.
  - `plain text` → text 5,589, none 11,313, title 230. Many paragraph boxes do not match TextBite's text regions at IoU 0.5, a granularity difference.
  - `title` → title 1,620, none 2,703, text 58.
  - `figure` → none 736, text 290. Decorations and illustrations are unannotated in TextBite, and some text blocks are called figures.
- This diagnostic was computed after scoring. The map was not changed because of it.

## Cost
- **Scored run.** 103 s wall = **0.029 GPU-h**, one process on physical GPU 4 (bus 93:00, PID 3843105). The per-process samples show it on no other GPU, and predict.py printed `CUDA_VISIBLE_DEVICES = 4`.
  - Speed: 0.104 s/page in the predict loop (image decode included), 0.107 s/page wall.
  - Peak GPU memory sampled: 2,456 MiB.
- **Smoke test** (16 pages, GPU 4): 13 s.
- **All GPU work of this job** (smoke + TextBite on GPU 4 + HORAE on GPU 5): 164 GPU-s = **0.046 GPU-h** of the 1 GPU-h cap, wall clock 16:54:40-16:56:39 CET. GPUs 4 and 5 were idle (no compute process, 1 MiB used) at launch.

## Deviations
- None from the E-B7-03 zero-shot protocol, apart from the checkpoint's own input size (1024 instead of 1120).
- The images are another session's restored copies, only read.

## Code changes (uncommitted)
- `experiments/E-B7-03/views.py`:
  - `docstructbench` added as a `--source` choice;
  - `DOCSTRUCTBENCH` label list added, which `check-mapping` now also checks;
  - docstring updated.
- `experiments/E-B7-03/mapping_textbite.json` and `mapping_horae-lsv2.json`: a `docstructbench` source added. Existing entries are byte-identical, and `check-mapping` passes.
- `predict.py` and `doclaynet_zeroshot.py` are unchanged.

## Files (not in the repo)
- Predictions: `$DATA_ROOT/_preds/docstructbench-historical/textbite/` (`pred.json` with 103,621 boxes, `named.json`, `views/`, predict log, GPU samples). The smoke output is in `smoke-textbite16/`.
- Work files: `$DATA_ROOT/_work/docstructbench-historical/` (`textbite/coco`, `images_docstructbench.json`, scripts `run_gpu.sh`, `score.sh`, `confusion.py`, `make_run.py`, `scores/`, `logs/`, `dl/`).
- No method-card change. `cards/methods/doclayout-yolo.md` does not name the DocStructBench checkpoint yet. The proposed rows point to it, as r-1625/r-1626 do, and name the checkpoint in the conditions.

## Archive

Predictions, views, scores and logs: Drive `experiments/E-B7-03/docstructbench-historical-outputs.tar.zst` (md5 484f98ad703d7405a109ba03a4e97b98, 57 files). Local copies deleted 2026-12-19. Result rows: `results/inbox/20261219-experimenter-doclayout-yolo-docstructbench-textbite-zeroshot.csv` (ids assigned by the curator).
