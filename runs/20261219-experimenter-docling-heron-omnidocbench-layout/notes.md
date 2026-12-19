# E-B6-01 add-on: docling-heron on OmniDocBench v1.5 layout

Approved by the user on 2026-12-19 as a short job on GPUs 4-5 (cap 3 GPU-h for three detectors). The r-0315 heron weights run zero-shot on all 1,355 OmniDocBench v1.5 pages. Their DocLayNet-style labels are mapped to the OmniDocBench classes by our own map. Scoring is exactly as for r-0393, r-0395, r-0397, r-0399 and r-1387.

## What was run
- **Model.** `docling-project/docling-layout-heron@8f39ad3c`, `model.safetensors` sha256 `00333a43…9e0c`. Same pin and sha as `E-B2-02/setup.sh` and r-0315.
  - transformers 4.57.6, `RTDetrV2ForObjectDetection` with `RTDetrImageProcessor`; torch 2.5.1 cu124, fp32.
  - Input 640x640 resize (`preprocessor_config.json`).
  - `post_process_object_detection` with threshold 0.0, as in r-0315. With that threshold the model returns all its 300 queries per page (406,500 boxes = 1,355 x 300). `--max-det 300` has no effect on this path.
  - The toolkit keeps the 100 best-scored boxes per page. Minimum score 0.00998, so no box has score 0 (which the toolkit would read as 1.0).
  - Batch 8.
- **Predictor.** `experiments/E-B2-02/predict.py`. The image list comes from `detectors_odb.py images --classes heron`: all 17 heron classes are listed as categories, so predict.py drops nothing. The map decides what is dropped.
  - Heron uses the transformers path and was not affected by the Ultralytics GPU rewrite. Its memory showed on physical GPU 4 (peak 2,563 MiB).
- **Scorer, data and checks.** The same as the DocStructBench run (`config.yaml`).
  - Toolkit v1_5 59b103c4, `detection_eval`, mmeval COCODetection bbox, maxDets 100. GT `reference` blocks unmapped.
  - Data: HF 91fe284b, restored from Drive, sha256 checked.
  - The r-0393 prediction file rescores identically in this toolkit env.

## Label map: DocLayNet (+ heron extras) -> OmniDocBench (ours, not official)
This is `detectors_odb.py MAP_DOCLAYNET`, the same map as the DocLayout-YOLO DocLayNet run. The full table with reasons is in `runs/20261219-experimenter-doclayout-yolo-omnidocbench-layout/notes.md`.

The 11 DocLayNet classes map as follows:
- Text and List-item -> text.
- Title and Section-header -> title.
- Picture -> figure; Table -> table.
- Caption -> proximity split (table_caption if the nearest predicted table is nearer than the nearest predicted figure, else figure_caption).
- Formula -> isolate_formula.
- Page-header, Page-footer and Footnote -> abandon.

The heron extras (classes 11-16):

| heron | OmniDocBench | Why |
| --- | --- | --- |
| Document Index | text | table of contents (PP `content` -> text) |
| Code | figure | GT `code_txt` -> figure (PP `algorithm` -> figure) |
| Checkbox-Selected, Checkbox-Unselected | dropped | glyph-sized marks; no OmniDocBench class |
| Form | dropped | container drawn over its own fields; no OmniDocBench class, and keeping it would double-count the text inside |
| Key-Value Region | dropped | form field regions; no OmniDocBench class. Mapping them to text was an option, but it was not tested |

`table_footnote` and `formula_caption` cannot be produced and score AP 0.

## Result (toolkit fractions shown as %, all 1,355 pages, 0 failed)

| | coco-map | AP50 | AP75 | title | text | abandon | figure | figure_caption | table | table_caption | table_footnote | isolate_formula | formula_caption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **docling-heron (this run, caption proximity)** | **37.48** | **50.22** | 39.17 | 51.03 | 64.98 | 27.51 | 70.17 | 30.82 | 81.60 | 6.67 | 0.00 | 42.00 | 0.00 |
| same, every Caption -> figure_caption | 36.66 | 48.88 | 38.34 | 51.03 | 64.98 | 27.51 | 70.17 | 29.30 | 81.60 | 0.00 | 0.00 | 42.00 | 0.00 |
| DocLayout-YOLO DocLayNet (same map, same day) | 31.17 | 42.43 | 32.09 | 34.03 | 62.64 | 19.01 | 56.36 | 24.21 | 70.71 | 5.82 | 0.00 | 38.95 | 0.00 |
| PaddleOCR-VL-1.5 (r-1387) | 51.54 | 64.92 | 56.58 | 52.57 | 68.54 | 37.93 | 65.94 | 23.42 | 93.51 | 29.08 | 53.49 | 66.27 | 24.65 |
| PaddleOCR-VL v1 (r-0393) | 49.86 | 62.84 | 54.30 | 46.58 | 69.23 | 34.95 | 66.39 | 21.19 | 92.40 | 27.05 | 53.04 | 63.04 | 24.69 |

- **Overall.** Heron is the stronger of the two DocLayNet-label detectors (+6.3 mAP over DocLayout-YOLO DocLayNet). It is still 12.4 below PaddleOCR-VL v1.
  - About 7.8 points of that gap are the two classes the map cannot produce.
  - On the classes it can produce, heron is level with or above v1 on title (51.0 vs 46.6), figure (70.2 vs 66.4) and figure_caption (30.8 vs 21.2).
  - It is below v1 on text, abandon, table, table_caption and isolate_formula.
- **Caption.** The proximity split gives +0.82 mAP over "all figure_caption": table_caption 6.67, figure_caption +1.52. 566 of 14,141 captions went to table_caption.
- **Box sizes.** AP_s 9.32, AP_m 11.39, AP_l 41.39.
- **By data source** (mAP): PPT2PDF 29.66, academic_literature 47.70, book 36.36, colorful_textbook 31.09, exam_paper 33.59, magazine 45.17, newspaper 43.94, note 15.86, research_report 40.46. Mean 35.98.
- **Boxes.** 406,500 raw, 363,726 scored and 42,774 dropped: Key-Value Region 30,097, Form 8,009, Checkbox-Unselected 3,976, Checkbox-Selected 692. Code (4,401) went to figure and Document Index (903) to text (`conversion_stats.json`).
- **By page name.** On the 170 pages named `docstructbench_*` heron gets 42.58, against 36.58 on the rest (`subset_docstructbench_named.json`). These pages are easier for every model; see the DocStructBench run.
- **Reported number.** results.csv, cards/ and the OmniDocBench paper (Table 6, v1.0) report nothing for heron on OmniDocBench.

## Cost
- **Scored run.** 155 s wall = **0.043 GPU-h**, one process on physical GPU 4, model load included. 1,355/1,355 pages ok.
  - 0.110 s/page in the predict loop (0.114 s/page wall).
  - Peak GPU memory sampled: 2,563 MiB.
  - A 16-page smoke test took 11 s.
- **All three detector runs together:** 0.230 GPU-h. Details in the DocStructBench run's notes.

## Code changes (uncommitted)
- `experiments/E-B6-01/detectors_odb.py` (new).
- `experiments/E-B2-02/predict.py`: `torch.cuda.init()` on the YOLO path. The heron path is unchanged.

## Files
- Predictions: `$DATA_ROOT/_preds/E-B6-01-detectors-odb/docling-heron/`.
- Work: `$DATA_ROOT/_work/E-B6-01-detectors-odb/`.
- Weights: `$DATA_ROOT/_weights/docling-layout-heron/`.
- Method card: `cards/methods/docling-heron.md`.

## Archive

Predictions, toolkit scores, subset scores and logs: Drive `experiments/E-B6-01/E-B6-01-detectors-odb-outputs.tar.zst` (md5 aaa0382045160cb418d919f484dbbd26, 140 files). Local copies deleted 2026-12-19. Result rows r-1625 to r-1630.
