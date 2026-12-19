# E-B6-01 add-on: PaddleOCR-VL-1.5 layout stage (PP-DocLayoutV3) zero-shot on DocLayNet test

The user approved this on 2026-12-19 as a short job on GPUs 4-5 (cap 2 GPU-h for both models).

This run takes the PaddleOCR-VL-1.5 layout boxes on all 4,999 DocLayNet v1.0 test pages and scores them with the scorer of the DocLayNet-trained rows r-0189..r-0194 (E-B2-02). DocLayNet is not named as PP-DocLayoutV3 training data, but this was not checked; see "Caveats".

## What was run
- **Model.** PaddleOCR 3.7.0 with `pipeline_version="v1.5"`: layout model PP-DocLayoutV3@241f8bdf, VLM PaddleOCR-VL-1.5@c58f4eb0.
  - paddlex 3.7.2, paddlepaddle-gpu 3.2.1 cu126.
  - The env was rebuilt with `setup_vl15.sh`. Its package list is identical to the OmniDocBench 1.5 run's.
  - Weights were downloaded from HF at the pinned revisions and sha256-checked (`env.txt`).
  - The inference.yml `label_list` was checked against the 25 labels in `label_map.json`.
- **Layout stage only.** `paddleocrvl_infer.py --pipeline-version v1.5 --layout-only`, unchanged.
  - The boxes are the pipeline's own `layout_det_res`: the full pipeline stores the same boxes, which was checked on 6 pages in `runs/20261219-experimenter-paddleocr-vl-1-5-omnidocbench-layout`.
  - Pipeline defaults: threshold 0.3 for every class, layout NMS on, unclip 1.0, the default merge modes, orientation and unwarping off.
  - `paddlex_pipeline_config.yaml` is identical to the OmniDocBench 1.5 run's.
  - The axis-aligned `coordinate` boxes are scored.
- **Page list.** `doclaynet_zeroshot.py pages` writes test.json's images in an OmniDocBench-style list, so `paddleocrvl_infer.py` needed no change.
- **Data.** DocLayNet v1.0 core, official test split.
  - 4,999 PNG pages of 1025×1025, with 66,531 GT boxes in 11 classes.
  - GT is the official `COCO/test.json` (sha256 `37ccce8c…4fe1`).
  - It was restored from Drive (`datasets/doclaynet/E-B2-04-doclaynet-raw.tar.zst.part-00..07`, part md5s and whole-stream md5 OK), test members only.
- **Coordinates.** The pipeline gets the 1025-px PNG and returns boxes in that pixel frame, which is the GT frame. No scaling is applied.

## Label map (ours, not official; `label_map.json`, code in `experiments/E-B6-01/doclaynet_zeroshot.py`)
- **Rule.** The rule is the same as for the DocStructBench run:
  - One DocLayNet target per model label, and boxes are never copied.
  - The map was fixed before scoring. The confusion diagnostic was computed afterwards and not used to change it.

| PP-DocLayoutV3 label | DocLayNet class | why |
| --- | --- | --- |
| doc_title | Title | |
| paragraph_title | Section-header | |
| text, abstract, content, reference, vertical_text | Text | PP has no list class, so `text` also holds list items. `content` = table of contents; `reference` = reference block (as E-B6-01 LABEL_MAP) |
| reference_content | List-item | One bibliography entry. DocLayNet was assumed to label these as list items; this assumption was not checked against the guideline, and the diagnostic below supports it |
| header, header_image | Page-header | |
| footer, footer_image | Page-footer | |
| number | Page-header if the box's vertical centre is in the upper half of the page, else Page-footer | A page number has no top/bottom label. This is the same rule as DocStructBench `abandon` |
| footnote, vision_footnote | Footnote | `vision_footnote` = note under a table or figure |
| figure_title | Caption | figure and table captions |
| image, chart, seal | Picture | |
| table | Table | |
| display_formula | Formula | |
| aside_text, algorithm, formula_number, inline_formula | dropped | Margin text, code, equation numbers and span-level formulas have no DocLayNet class. They are kept in the agnostic view |

- **Coverage.** All 11 DocLayNet classes are reachable, so the mapped view equals the full 11-class view.
  - List-item is reachable only through `reference_content`. Most DocLayNet list items are bullet or numbered lists, which PP calls `text`.
  - Title is reachable through `doc_title`.

## Views (all scored by `experiments/E-B2-02/eval_coco.py`: pycocotools 2.0.11 COCOeval bbox, default parameters, maxDets 100, values in %)
- **mapped (primary) = full11.** All 66,531 GT boxes and the 73,420 mapped prediction boxes, scored per class.
- **agnostic.** Every GT box is one class, and so is every raw box (91,399, dropped labels included). There is no extra NMS. This is the convention of r-0624..r-0629 and `experiments/E-B7-03/views.py`.
- **agnostic-mapped (diagnostic).** The same as agnostic, without the 17,979 dropped boxes. 13,604 of those are `inline_formula`.

## Result (4,999/4,999 pages ok, 0 failed; 5 pages without any box)

| view | mAP | AP50 | AP75 | Caption | Footnote | Formula | List-item | Page-footer | Page-header | Picture | Section-header | Table | Text | Title |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **mapped = full11 (11 cl.)** | **33.78** | **53.53** | 30.50 | 33.63 | 31.71 | 16.61 | 13.39 | 23.88 | 26.19 | 40.50 | 38.70 | 73.31 | 61.11 | 12.52 |
| same, mean over the 9 classes DocStructBench reaches | 38.40 | | | | | | | | | | | | | |
| agnostic | 57.59 | 82.46 | 58.90 | | | | | | | | | | | |
| agnostic-mapped | 58.40 | 84.28 | 59.31 | | | | | | | | | | | |
| *DocLayout-YOLO DocStructBench, zero-shot (this pack), mapped 9 cl. / full11 / agnostic* | 37.40 / 30.60 / 53.41 | 59.39 / 48.59 / 76.95 | | | | | | | | | | | | |
| *DocLayout-YOLO DocLayNet ckpt (r-0191/r-0192)* | 76.28 | 90.52 | 81.19 | 75.26 | 68.92 | 74.63 | 82.35 | 61.78 | 74.72 | 76.96 | 71.87 | 84.04 | 85.61 | 82.91 |
| *docling-heron (r-0189/r-0190)* | 68.90 | 86.19 | 74.59 | 73.63 | 72.82 | 65.18 | 79.03 | 52.70 | 71.18 | 78.29 | 62.87 | 83.61 | 83.49 | 35.07 |
| *class-agnostic: DocLayNet ckpt r-0624 / heron r-0627* | 81.90 / 78.39 | | | | | | | | | | | | | |

- **Gap to the trained models.** Over all 11 classes the gap is −42.5 mAP to the DocLayNet-trained DocLayout-YOLO and −35.1 to heron. Class-agnostic it is −24.3 to the DocLayNet checkpoint (57.6 vs 81.9) and −20.8 to heron (78.39).
- **Against DocLayout-YOLO DocStructBench.**
  - Class-agnostic, PaddleOCR-VL-1.5 is better: 57.6 vs 53.4 (AP50 82.5 vs 77.0).
  - On the 9 classes both models reach it is about level, 38.4 vs 37.4.
  - It wins clearly on Footnote (31.7 vs 0.1) and Table (73.3 vs 67.8).
  - It loses on Picture (40.5 vs 48.1), Page-footer (23.9 vs 31.5), Page-header (26.2 vs 31.5), Text (61.1 vs 66.5) and Section-header (38.7 vs 42.4).
- **List-item 13.4 and Title 12.5** are the price of PP's label set. Plain lists come out as `text` (7,291 boxes matched to List-item GT), and `doc_title` boxes mostly sit on DocLayNet Section-headers (341 vs 135 on Title).
- **Box sizes (mapped).** AP_s 10.8, AP_m 18.3, AP_l 39.1.

### Score threshold check (diagnostic, `diagnostic_layout_threshold_0.05.json`; not a proposed row)
- The pipeline default keeps only boxes with score ≥ 0.3. The DocLayNet-trained rows were scored at conf 0.001 or threshold 0, and a high threshold cuts the high-recall end of the PR curve.
- The same run with `--layout-threshold 0.05` (121,055 raw boxes; 403 s on GPU 5) gives:
  - mapped **34.30** / AP50 54.45, which is +0.5;
  - agnostic 58.47 / 83.80, which is +0.9.
- So the default threshold explains only a small part of the gap. The reported rows use the pipeline default, as asked.

### Confusion diagnostic (`view_stats.json`)
- Method: each raw box with score ≥ 0.3 is assigned the class of its best-IoU GT box (IoU ≥ 0.5), or no match.
  - `text` → Text 25,979, **List-item 7,291**, none 6,062.
  - `reference_content` → **List-item 1,984**, Text 125. This supports the map choice.
  - `paragraph_title` → Section-header 6,576.
  - `doc_title` → Section-header 341, Title 135.
  - `number` → Page-footer 1,838, Page-header 585, none 2,067. The many unmatched ones suggest (not checked) that DocLayNet often draws one footer box around the page number and other footer text.
  - `vision_footnote` → Text 651, Caption 233, Footnote 24. Table and figure notes appear to be mostly Text in DocLayNet.
  - `footnote` → Footnote 310.
  - `content` → Table 71. DocLayNet appears to label tables of contents as Table.
  - `aside_text` → none 2,030, Page-header 377.
  - `algorithm` → Text 169.
  - `footer_image` / `header_image` → Picture 127 / 223. DocLayNet appears to label logos in headers and footers as Picture. Our map sends them to Page-header/footer.
- A different map would change the per-class numbers. The mapped number belongs to this map only.

## Caveats
- **Possible training overlap is not checked.** PP-DocLayoutV3's training data is not listed in what this run read (HF model card not read here). If DocLayNet pages were in it, this is not strictly zero-shot. The same caution applies to the DocStructBench checkpoint, whose training pool is not public.
- **Two kinds of error are mixed.** The mapped numbers mix detection quality with the mismatch between the label sets and box conventions. The agnostic view removes the label part, but not the box-granularity part: for example, page numbers versus footer blocks, and text lines versus paragraphs.

## Cost
- **Scored run.** 345 s wall = **0.096 GPU-h**, one process on physical GPU 5 (bus 99:00, PID 3767493 in the per-process samples; no sample of it on any other GPU).
  - The time includes the pipeline build, which loads the unused VLM.
  - Speed: 0.069 s/page wall; chunk means 0.061 s/page (median 0.056).
  - Peak GPU memory sampled: 11,426 MiB.
- **All GPU work of both models**:
  - YOLO smoke 12 s and full 209 s (GPU 4);
  - PP smoke 11 s, full 345 s and threshold diagnostic 403 s (GPU 5).
  - In total 980 GPU-s = **0.272 GPU-h** of the 2 GPU-h cap, wall clock 16:12:39-16:38:01 CET on 2026-12-19.
  - GPUs 0-3, 6 and 7 were not used. The per-process nvidia-smi samples show our processes only on buses 93:00 and 99:00.

## Code changes (uncommitted)
- `experiments/E-B6-01/doclaynet_zeroshot.py` (new) holds:
  - the page list and image list;
  - named boxes from PaddleOCR-VL raw JSON or predict.py output;
  - the two label maps;
  - the views and the confusion diagnostic.
- No existing file was changed: `paddleocrvl_infer.py`, `setup_vl15.sh`, `predict.py` and `eval_coco.py` are as at HEAD.

## Files (not in the repo)
- **Predictions.** `$DATA_ROOT/_preds/doclaynet-zeroshot-general/paddleocr-vl-1-5/`:
  - `pages.json`;
  - `full/` (raw_json per page, `timings.jsonl`, `named.json`, log);
  - `diag_thr005/`, `smoke16/` and the GPU samples.
- **Views, per-view metrics and eval logs.** `$DATA_ROOT/_work/doclaynet-zeroshot-general/scores/paddleocr-vl-1-5{,-diag-thr005}/`.
- **Env, weights and data restored for this run.**
  - `$DATA_ROOT/_envs/vlm-parser-paddleocr-vl-1-5`;
  - `$DATA_ROOT/_weights/PaddleOCR-VL-1.5`;
  - `$DATA_ROOT/_weights/PP-DocLayoutV3`;
  - `$DATA_ROOT/doclaynet/raw` (test only, shared with the DocStructBench run).
- **Method card.** `cards/methods/paddleocr-vl-1-5.md` does not exist.

## Archive

Predictions, view files, scores and logs: Drive `experiments/E-B6-01/doclaynet-zeroshot-general-outputs.tar.zst` (md5 8862ade91f46c0fd174d89a5109206ec, 10124 files). Local copies deleted 2026-12-19. Result rows: `results/inbox/20261219-experimenter-paddleocr-vl-1-5-doclaynet-zeroshot.csv` (ids assigned by the curator).
