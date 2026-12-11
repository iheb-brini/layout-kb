# E-B6-01 part 2: glmocr layout stage on OmniDocBench v1.5

## What was run
- GLM-OCR 0.1.5 layout stage (PP-DocLayoutV3, GLM-OCR defaults and post-processing); zero-shot, no training.
- Boxes mapped to the 10 OmniDocBench layout classes with the map in config.yaml (ours, not official) and scored
  with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet), the same config as the PaddleOCR-VL run
  (runs/20261128-experimenter-paddleocrvl-omnidocbench). Layout only; no end-to-end parsing.

## Result (fractions)
- pages evaluated: 1355; layout mAP@[.5:.95] = 0.5120116422340639; mAP@.5 = 0.6435592035395078
- pages failed in inference: 0; mean s/page: 0.167
- peak GPU memory used (MiB, whole GPU): 7795

## Surprises / problems
- Timing: inference wall clock 307 s (23:17:15 to about 23:22:22, 2026-12-10) incl. 7.8 s model load = 0.085 GPU-h on
  1 A100-40GB (GPU 0); sum of per-page times (model + post-process, batch 8) 225.7 s = 0.063 GPU-h, mean 0.167 s/page;
  wall 0.221 s/page incl. load and image I/O. Slowest pages are newspapers (0.566 s/page batch share). Whole script
  (inference + conversion + eval + examples) 23:17:15 to 23:23:25, about 6 min.
- Peak GPU memory 7795 MiB of 40960 (whole GPU, sampled every 5 s; baseline 1 MiB). Smoke test peaked at 7061 MiB.
- Failed pages: 0 of 1355 (no RESUME needed). One page has zero predicted boxes:
  `color_textbook_..._人教新起点英语5A电子课本_page_004.png` (GT: 1 figure + 9 text_mask, i.e. almost nothing scorable).
- PIL DecompressionBombWarning on `jiaocaineedrop_jiaocai_needrop_en_3222.jpg` (10142x14342 px); warning only, page was
  predicted normally.
- Per-class AP (mAP@[.5:.95]): table 0.923, text 0.680, isolate_formula 0.658, figure 0.657, table_footnote 0.538,
  title 0.521, abandon 0.376, table_caption 0.299, formula_caption 0.238, figure_caption 0.231.
  Weakest: figure_caption (0.231), formula_caption (0.238), table_caption (0.299), abandon (0.376). mAP75 = 0.564.
- Per data_source mAP (mAP@.5): best research_report 0.689 (0.801), academic_literature 0.626 (0.795); then magazine 0.535,
  book 0.522, PPT2PDF 0.519, exam_paper 0.491, newspaper 0.485, colorful_textbook 0.473; worst note 0.380 (0.475).
- conversion_stats.json: 1355/1355 pages with preds, all size_equal (no swapped/other sizes), unknown_labels empty.
  30078 raw boxes -> 29636 eval boxes. Dropped: 433 vision_footnote boxes not near a table (of 592; the other 159 became
  table_footnote), 9 unmapped (inline_formula), 0 containers. dots regex salvage / token cap: not applicable (0).
  figure_title 642 split into figure_caption 323 + table_caption 319.
- Comparison with PaddleOCR-VL (runs/20261128-experimenter-paddleocrvl-omnidocbench, PP-DocLayoutV2): GLM-OCR layout
  (PP-DocLayoutV3) mAP 0.5120 vs 0.4986 (+0.013), mAP50 0.6436 vs 0.6284 (+0.015), mAP75 0.5643 vs 0.5430. Largest
  per-class gains: title +0.055, table_caption +0.028, isolate_formula +0.027, abandon +0.026; small losses on text
  (-0.013), formula_caption (-0.009), figure (-0.007). Per source: newspaper +0.068 (0.485 vs 0.417), colorful_textbook
  +0.027, book +0.022; magazine -0.024 (0.535 vs 0.559), research_report -0.012. Both runs keep the detector's per-box
  confidence, so this pair is like for like; the no-score caveat (every box scored 1.0, no ranking inside a page,
  lower COCO AP) applies to the VLM parsers MinerU2.5 and dots.ocr, not to GLM-OCR or PaddleOCR-VL.
- Deviations / fixes: none in code; run as in the pack (PARSER=glmocr GPU_ID=0 BATCH=8, DOTS_ATTN unused for glmocr).
  Same pack differences as the smoke test (recorded there): the pack calls the image processor, model and
  apply_layout_postprocess itself (as PPDocLayoutDetector.process does), skips the per-image retry fallback and the
  label_task_mapping filter (so abandon labels are kept, as the README says); threshold_by_class is None in the config;
  batch 8 instead of the yaml default 1 (fixed input resize, so results should not change).
- Smoke run (20 pages, mAP 0.6037) moved to $DATA_ROOT/_smoke_runs/E-B6-01/20261210-experimenter-glm-ocr-omnidocbench-smoke20.
