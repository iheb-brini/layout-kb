# E-B6-01 add-on: DocLayout-YOLO (DocLayNet checkpoint) on OmniDocBench v1.5 layout

Approved by the user on 2026-12-19 as a short job on GPUs 4-5 (cap 3 GPU-h for three detectors). The E-B2-02 / r-0191 DocLayNet checkpoint is run zero-shot on all 1,355 OmniDocBench v1.5 pages, with DocLayNet labels mapped to the OmniDocBench classes by our own map. It is scored exactly like r-0393, r-0395, r-0397, r-0399 and r-1387.

## What was run
- **Model.** `juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained@51b2c54a`, file `doclayout_yolo_doclaynet_imgsz1120_docsynth_pretrain.pt`, sha256 `0ddfc7f4…b1db`. Same pin and sha as `E-B2-02/setup.sh` and r-0191.
  - doclayout-yolo 0.0.4, torch 2.5.1 cu124, fp32.
  - imgsz 1120, conf 0.001, NMS IoU 0.7, max 300 boxes, batch 8. These are exactly the r-0191 settings; for YOLO, the E-B2-02 setting is 0.001, not 0.0.
  - The toolkit keeps the 100 best-scored boxes per page.
- **Predictor.** `experiments/E-B2-02/predict.py`, with the GPU fix described in the DocStructBench run's notes (`runs/20261219-experimenter-doclayout-yolo-docstructbench-omnidocbench-layout/notes.md`, "GPU incident"). The image list comes from `detectors_odb.py images --classes doclaynet`: the model's 11 names, nothing dropped inside predict.py.
- **Scorer, data and checks.** The same as the DocStructBench run (`config.yaml`).
  - Toolkit v1_5 59b103c4, `detection_eval`, mmeval COCODetection bbox, maxDets 100. GT `reference` blocks unmapped.
  - Data: HF 91fe284b, restored from Drive, sha256 checked.
  - The r-0393 prediction file rescores identically in this toolkit env.
- **GPU.** The first full run (170 s) went to physical GPU 0 because of the Ultralytics `CUDA_VISIBLE_DEVICES` rewrite. It was repeated on GPU 5 after the fix.
  - Both runs have the same 191,432 boxes and identical scores, and every metric is identical.
  - The GPU 5 run is reported.

## Label map: DocLayNet -> OmniDocBench (ours, not official)
This is `detectors_odb.py MAP_DOCLAYNET`, shared with the docling-heron run. It follows the PaddleOCR-VL map (`convert_to_omnidocbench.py LABEL_MAP`) wherever DocLayNet has a counterpart.

| DocLayNet | OmniDocBench | Why |
| --- | --- | --- |
| Text | text | GT `text_block` -> text |
| List-item | text | OmniDocBench has no list class; list items are annotated as text blocks |
| Title | title | GT `title` covers document and section titles |
| Section-header | title | as PP-DocLayoutV2 `paragraph_title` -> title |
| Picture | figure | GT `figure` |
| Table | table | GT `table` |
| Caption | table_caption or figure_caption | DocLayNet has one caption class. **Proximity split**, the rule used for PP `figure_title`: table_caption if the nearest predicted table is nearer (box gap) than the nearest predicted figure, else figure_caption. A sensitivity run with every Caption -> figure_caption is in `layout_metrics_caption-figure.json` |
| Formula | isolate_formula | DocLayNet Formula is a display formula. Its boxes include the equation number, while OmniDocBench boxes the number separately (`equation_caption` -> formula_caption) |
| Page-header | abandon | GT `header` -> abandon |
| Page-footer | abandon | GT `footer` and `page_number` -> abandon |
| Footnote | abandon | GT `page_footnote` -> abandon (PP `footnote` -> abandon). Not table_footnote: DocLayNet footnotes are page footnotes |

The heron extras (not in this checkpoint) are Document Index -> text, Code -> figure, and Checkbox-*, Form and Key-Value Region dropped.

**Classes this map cannot produce:** `table_footnote` and `formula_caption`. DocLayNet has no table-footnote or equation-number class, so both score AP 0 and pull the 10-class mean down by construction. That is about 7.8 points against the DocStructBench run's 53.12 + 24.79 on those two classes. dots.ocr (r-0399) has the same issue for these two classes.

## Result (toolkit fractions shown as %, all 1,355 pages, 0 failed)

| | coco-map | AP50 | AP75 | title | text | abandon | figure | figure_caption | table | table_caption | table_footnote | isolate_formula | formula_caption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **DocLayout-YOLO DocLayNet (this run, caption proximity)** | **31.17** | **42.43** | 32.09 | 34.03 | 62.64 | 19.01 | 56.36 | 24.21 | 70.71 | 5.82 | 0.00 | 38.95 | 0.00 |
| same, every Caption -> figure_caption | 30.50 | 41.31 | 31.42 | 34.03 | 62.64 | 19.01 | 56.36 | 23.35 | 70.71 | 0.00 | 0.00 | 38.95 | 0.00 |
| DocLayout-YOLO DocStructBench (same day) | 56.14 | 68.16 | 60.45 | 58.70 | 77.13 | 36.21 | 66.18 | 46.01 | 83.93 | 48.77 | 53.12 | 66.53 | 24.79 |
| PaddleOCR-VL-1.5 (r-1387) | 51.54 | 64.92 | 56.58 | 52.57 | 68.54 | 37.93 | 65.94 | 23.42 | 93.51 | 29.08 | 53.49 | 66.27 | 24.65 |
| PaddleOCR-VL v1 (r-0393) | 49.86 | 62.84 | 54.30 | 46.58 | 69.23 | 34.95 | 66.39 | 21.19 | 92.40 | 27.05 | 53.04 | 63.04 | 24.69 |

- **Overall.** Far below the parsers: -18.7 mAP against v1.
  - About 7.8 points of the gap are the two classes the map cannot produce.
  - The rest comes from every class. Title (34.0) and abandon (19.0) are low because of granularity: DocLayNet splits and merges headers, section headers and list items differently from OmniDocBench.
  - Isolate_formula is low (39.0) because DocLayNet formula boxes include the equation number.
- **Caption.** The proximity split is worth +0.67 mAP over "all figure_caption". It recovers table_caption 5.82 from 0 and changes figure_caption by +0.86.
  - Only 389 of 8,777 captions went to table_caption. DocLayNet's Caption class sits mostly near pictures, and many OmniDocBench table captions are probably detected as Text or Section-header.
- **Box sizes.** AP_s 3.96, AP_m 8.41, AP_l 34.20.
- **By data source** (mAP): PPT2PDF 15.49, academic_literature 44.91, book 32.70, colorful_textbook 23.09, exam_paper 27.94, magazine 37.76, newspaper 34.51, note 5.59, research_report 33.50. Mean 28.39.
- **Same checkpoint on DocLayNet test:** 76.28 (r-0191). The zero-shot drop on OmniDocBench is large, as on TextBite (r-0311).
- **Boxes.** 191,432 raw, all mapped and scored (`conversion_stats.json`).
- **Possible overlap.** On the 170 pages named `docstructbench_*` this checkpoint scores 39.28, against 29.52 on the rest (`subset_docstructbench_named.json`). The DocLayNet checkpoint was not trained on DocStructBench, so this measures the pages' difficulty, not leakage. It is the control for the DocStructBench run's flag.
- **Reported number.** results.csv, cards/ and the OmniDocBench paper (Table 6, v1.0) report nothing for this checkpoint on OmniDocBench.

## Cost
- **Scored run.** 147 s wall = **0.041 GPU-h**, one process on physical GPU 5, model load included. 1,355/1,355 pages ok.
  - 0.106 s/page in the predict loop (0.108 s/page wall).
  - Peak GPU memory sampled: 2,817 MiB.
- **All three detector runs together:** 0.230 GPU-h, of which 355 GPU-s ran on GPU 0 by mistake. Details in the DocStructBench run's notes.

## Code changes (uncommitted)
- `experiments/E-B6-01/detectors_odb.py` (new).
- `experiments/E-B2-02/predict.py`: `torch.cuda.init()` on the YOLO path.

## Files
- Predictions: `$DATA_ROOT/_preds/E-B6-01-detectors-odb/doclayout-yolo-doclaynet/`. The GPU 0 copy is in `..._ran-on-gpu0/`.
- Work: `$DATA_ROOT/_work/E-B6-01-detectors-odb/`.
- Weights: `$DATA_ROOT/_weights/doclayout-yolo-doclaynet-docsynth/`.
- Method card: `cards/methods/doclayout-yolo.md`.

## Archive

Predictions, toolkit scores, subset scores and logs: Drive `experiments/E-B6-01/E-B6-01-detectors-odb-outputs.tar.zst` (md5 aaa0382045160cb418d919f484dbbd26, 140 files). Local copies deleted 2026-12-19. Result rows r-1389 to r-1394.
