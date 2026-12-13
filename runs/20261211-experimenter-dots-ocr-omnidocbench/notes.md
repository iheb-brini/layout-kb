# E-B6-01 part 2: dots layout stage on OmniDocBench v1.5

## What was run
- dots.ocr, prompt_layout_only_en, HF transformers 4.51.3, greedy, attn flash_attention_2; zero-shot, no training.
- Boxes mapped to the 10 OmniDocBench layout classes with the map in config.yaml (ours, not official) and scored
  with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet), the same config as the PaddleOCR-VL run
  (runs/20261128-experimenter-paddleocrvl-omnidocbench). Layout only; no end-to-end parsing.

## Result (fractions)
- pages evaluated: 1355; layout mAP@[.5:.95] = 0.38865311588213775; mAP@.5 = 0.49523004181752367
- pages failed in inference: 0; mean s/page: 20.821
- peak GPU memory used (MiB, whole GPU): 30343

## Surprises / problems
- Timing: one uninterrupted run (no crash, no RESUME). Script 00:54:02 to 08:46:59 on 2026-12-11 (7 h 53 min);
  inference wall clock 28310 s = 7.86 GPU-h on 1 A100-40GB (GPU 2), incl. 18.1 s model load. Sum of per-page
  generate times 28212.4 s = 7.84 GPU-h, mean 20.82 s/page, median 13.5 s/page (batch 1, as dots.ocr in the pack).
  The smoke projection (20-25 s/page, 8-9 GPU-h) held. Time grows about linearly with output length (~1 s per
  predicted box, median 31 new tokens per box): newspaper 68.6 s/page (151 pages = 2.88 GPU-h, 37% of the total),
  exam_paper 26.6, magazine 17.5, colorful_textbook 17.2, book 15.4, academic_literature 14.3, research_report 13.5,
  note 9.1, PPT2PDF 6.0 s/page. Slowest pages ~225 s (the 8192-token cap pages below).
- Peak GPU memory: metrics.json says 30343 MiB (whole GPU, 5 s samples, baseline 1 MiB), but that is a single
  plateau of 64 samples (~01:35-01:40, minutes 40.8-46.0 of inference, during ordinary yanbaopptmerge slides with
  1708x2212 model input) after which usage fell to 9427 MiB, below the 11365 MiB held just before. Neither the pack
  nor the DotsOCR remote code calls torch.cuda.empty_cache, so the dots process should not give memory back; the
  plateau was probably another process briefly on GPU 2 (not verified; no other run in runs/ used GPU 2). The dots
  process itself grew monotonically to 15041 MiB (from minute 110 to the end, incl. all newspaper and 8192-token
  pages); treat ~15.0 GiB as the dots.ocr peak. Smoke test peaked at 7677 MiB.
- Failed pages: 0 of 1355 (timings.jsonl all success; no RESUME needed). No page with zero predicted boxes.
  PIL DecompressionBombWarning on one 145 Mpixel image (warning only; smart_resize caps model input at 11.29 Mpixel,
  largest model input 2716x4144 for jiaocaineedrop_jiaocai_needrop_en_3984.jpg).
- Token cap / regex salvage: 8 pages hit the 8192 new-token cap, all newspapers, and exactly those 8 needed the regex
  salvage (dots_parse: json 1347, regex 8). The cap is hit by repetition loops, not by genuinely dense pages:
  3 pages loop on one identical box (41a09cb6..._1: 239 duplicate boxes of 280; a9c9e381..._1: 213 of 282;
  Chicago Tribune p032: 206 of 269), the WashingtonPost p042 answer walks a 2-column "Text" grid down past the page
  bottom (y up to ~6960 on a 4368-px-high input; only 74 boxes survived post-processing). 658 exact-duplicate boxes
  in total are scored as false positives (convert_parsers.py does no dedup); this hurts newspaper AP.
- Per-class AP (mAP@[.5:.95]): table 0.839, figure 0.534, title 0.479, text 0.479, table_caption 0.474,
  isolate_formula 0.379, figure_caption 0.376, abandon 0.326, table_footnote 0.000, formula_caption 0.000.
  mAP75 0.426; by size AP_s 0.082, AP_m 0.159, AP_l 0.440 (PaddleOCR-VL 0.296 / 0.261 / 0.545).
  Weakest: formula_caption 0 (structural: dots.ocr's DocLayNet label set has no formula-number class),
  table_footnote 0 (dots has one Footnote class; FOOTNOTE_PG turned only 10 boxes into table_footnote, the other 66
  went to abandon, and none of the 10 matched), then abandon 0.326, figure_caption 0.376, isolate_formula 0.379.
  Over the 8 classes dots can emit, the mean AP is 0.486 (PaddleOCR-VL on the same 8: 0.526).
- Per data_source mAP (mAP@.5): best note 0.605 (0.748), research_report 0.526 (0.639), academic_literature 0.508
  (0.602); then magazine 0.442, PPT2PDF 0.419, exam_paper 0.415, colorful_textbook 0.413, book 0.379;
  worst newspaper 0.334 (0.426).
- conversion_stats.json: 1355/1355 pages with preds, all size_equal (0 swapped/other), unknown_labels empty,
  29926 boxes in = 29926 out (0 unmapped, 0 containers, 0 dropped footnotes: FOOTNOTE_PG never drops).
  Raw labels: Text 17416, Title 2188, Page-header 1806, List-item 1518, Section-header 1512, Picture 1555,
  Page-footer 1304, Formula 1165, Caption 864, Table 522, Footnote 76. Caption split 568 figure_caption / 296
  table_caption. Eval classes: text 18934, title 3700, abandon 3176, figure 1555, isolate_formula 1165,
  figure_caption 568, table 522, table_caption 296, table_footnote 10.
- Comparison: dots.ocr layout mAP 0.3887 / mAP50 0.4952 / mAP75 0.4264 vs PaddleOCR-VL 0.4986 / 0.6284 / 0.5430
  (-0.110 / -0.133) and GLM-OCR 0.5120 / 0.6436 / 0.5643 (-0.123 / -0.148). Per class vs PaddleOCR-VL: big gains on
  table_caption +0.203 (0.474 vs 0.271) and figure_caption +0.164 (0.376 vs 0.212), title +0.014; losses on
  table_footnote -0.530 and formula_caption -0.247 (structural zeros), isolate_formula -0.252, text -0.213,
  figure -0.130, table -0.085, abandon -0.023. Per source vs PaddleOCR-VL: note +0.231 (0.605 vs 0.375) and
  colorful_textbook -0.033 are the only close/positive ones; research_report -0.175, book -0.121,
  academic_literature -0.118, magazine -0.117, newspaper -0.083, exam_paper -0.086, PPT2PDF -0.080.
  Caveats: (1) dots.ocr gives no confidence, so every box is scored 1.0 and COCO AP cannot rank confident boxes
  ahead of weak ones (ties are broken arbitrarily); PaddleOCR-VL and GLM-OCR keep real detector scores, so part of
  the gap is the metric, not the boxes. (2) The two structurally-zero classes cost dots 0.078 of the 10-class mean
  relative to PaddleOCR-VL (whose AP on them sums to 0.777). So the gap is not a like-for-like quality ranking;
  the 8-class comparison (0.486 vs 0.526) is closer to one, still with caveat (1).
- Deviations / fixes: none in code during this run; run exactly as the orchestrator started it
  (PARSER=dots GPU_ID=2 DOTS_ATTN=flash_attention_2, DOTS_MAX_NEW_TOKENS=8192 default; BATCH=8 is recorded in
  command.txt/config.yaml but dots runs batch 1 in parsers_infer.py). The parsers_infer.py resume/close fix of
  2026-12-11 was already in place at start (not exercised: 0 done at start, no resume). The einops fix from the smoke
  test is in the env. Inference log also at $DATA_ROOT/_logs/run-dots.log; large outputs (raw JSON, timings, GPU
  samples, 16 MB) in $DATA_ROOT/omnidocbench/preds/20261211-experimenter-dots-ocr-omnidocbench.
- Smoke run (20 pages, mAP 0.5006) moved to $DATA_ROOT/_smoke_runs/E-B6-01/20261210-experimenter-dots-ocr-omnidocbench-smoke20.

## Archive / cleanup (2026-12-11)
- Large outputs (all E-B6-01 omnidocbench preds, _smoke_runs/E-B6-01, 16 parser logs; 4195 files) archived to Drive as E-B6-01-parsers-outputs.tar.zst (6434453 B, md5 9d6cbb46fd84d9ce41f3776fbfb11e7a, https://drive.google.com/file/d/1MXQ9Q46uAPuCAbvBnKuCOQ51cpd3Bsr0/view) + .sha256 (https://drive.google.com/file/d/1sD2Y1kiR5__-mLOQYsJTzrBBtoo062Ey/view). Local preds, envs, weights and OmniDocBench GT/src deleted after MD5 verification; OmniDocBench raw GT (1.2 GB) was not archived (re-downloadable).
