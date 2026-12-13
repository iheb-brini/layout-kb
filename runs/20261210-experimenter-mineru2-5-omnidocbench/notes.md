# E-B6-01 part 2: mineru layout stage on OmniDocBench v1.5

## What was run
- MinerU2.5-2509-1.2B Stage I (layout_detect), mineru-vl-utils 2.0.10, transformers back end; zero-shot, no training.
- Boxes mapped to the 10 OmniDocBench layout classes with the map in config.yaml (ours, not official) and scored
  with the OmniDocBench v1_5 toolkit `detection_eval` (COCODet), the same config as the PaddleOCR-VL run
  (runs/20261128-experimenter-paddleocrvl-omnidocbench). Layout only; no end-to-end parsing.

## Result (fractions)
- pages evaluated: 1355; layout mAP@[.5:.95] = 0.37712681559375294; mAP@.5 = 0.488148987223013
- pages failed in inference: 0; mean s/page: 3.438
- peak GPU memory used (MiB, whole GPU): 6113

## Surprises / problems
- Timing: 1355 pages on 1 A100-40GB (GPU 1, batch 8, transformers back end). Sum of per-page times (batch share, final
  attempt per page) 4658.6 s = 1.294 GPU-h, mean 3.438 s/page; incl. the 15 re-inferred pages 4689.9 s = 1.303 GPU-h.
  GPU-occupied wall clock about 80 min = about 1.34 GPU-h: segment 1 23:17:50 to about 23:29:20 (2026-12-10, 343 pages,
  2.0 s/page, then the disk-quota crash), segment 2 23:34:59 to 00:42:38 (1012 pages, inference wall 4055 s, 4.0 s/page),
  segment 3 (resume 2) 00:53:49 to 00:55:56 (15 pages in 55 s, then conversion + eval + examples). Elapsed start to finish
  98 min incl. the two interruptions (about 6 + 11 min idle). Model load 8.0 / 13.3 / 17.3 s per segment. s/page depends
  on page density, not on the restarts (the GT order puts the sparse PPT2PDF slides first): newspaper 9.87, colorful_textbook
  4.32, exam_paper 4.15, book 2.82, magazine 2.64, academic_literature 2.22, note 1.95, research_report 1.82, PPT2PDF 1.19.
  This is 21x slower than GLM-OCR's layout stage (0.167 s/page); Stage I is autoregressive box/label token generation.
- Peak GPU memory 6113 MiB of 40960 (whole GPU 1, sampled every 5 s over all three segments, baseline 1 MiB); smoke 6109.
- Failed pages: 0 of 1355 in the final state (metrics.json pages_failed 0, status success for all 1355); no page with zero
  boxes (pages_empty 0).
- 15 empty raw JSON files (fixed): the disk-quota crash in segment 1 (home quota, Errno 122; the log itself was cut, so the
  traceback is missing and only the orchestrator's "resume 1 ... after disk-quota crash" line remains) hit while pages
  329-343 of the run order (15 academic_literature/book pages, e.g. docstructbench_llm-raw-scihub-o.O-ceat.200407001.pdf_3)
  had been predicted and their raw files opened but not flushed. The files stayed 0 bytes; RESUME counted them as done, so
  segment 2 skipped them and convert_parsers.py then crashed with JSONDecodeError ("Expecting value: line 1 column 1").
  Fix by the orchestrator on 2026-12-11 in experiments/E-B6-01/parsers_infer.py: raw JSON files are closed explicitly
  (write errors now raise) and resume treats unparsable raw JSONs as not done. Resume 2 (RESUME=1, same RUN_ID, GPU 1)
  re-inferred exactly these 15 pages (2.31 s/page) and finished. timings.jsonl therefore has 1370 lines (15 duplicates;
  metrics use the last entry per page).
- Per-class AP (mAP@[.5:.95]): table 0.847, table_footnote 0.473, figure 0.460, title 0.433, table_caption 0.419,
  text 0.405, abandon 0.283, figure_caption 0.252, isolate_formula 0.200, formula_caption 0.000. mAP75 = 0.418.
  Weakest: formula_caption (0.000), isolate_formula (0.200), figure_caption (0.252), abandon (0.283).
  * formula_caption 0.0: MinerU2.5 emitted no formula_number boxes on any page (raw labels have none), so the class has
    no predictions at all.
  * isolate_formula 0.200 (PaddleOCR-VL 0.630, GLM-OCR 0.658): (a) MinerU's equation box includes the equation number,
    e.g. book_en_...Caminha Muniz Neto A)_0085: pred x 513-1074 vs GT equation_isolated 516-704 + equation_caption
    1012-1074; (b) multi-line display math comes as per-line `equation` boxes inside an `equation_block`, while GT has one
    equation_isolated for the whole block (same page: GT 244,965-1023,1372 = MinerU's equation_block). Our map drops all
    167 equation_blocks as containers and scores the 1378 line boxes (GT has 1050 equation_isolated). Mapping
    equation_block -> isolate_formula and dropping its children would likely raise this class; not done (pack map kept).
  * text 0.405 (vs 0.69 / 0.68): 21666 text predictions vs 14202 GT text_block (+271 reference). Lists are scored as items
    (list wrapper dropped), while GT sometimes annotates a whole list as one text_block (and sometimes as items), and
    MinerU splits text more finely. Without scores, the extra boxes are false positives at full confidence.
- Per data_source mAP (mAP@.5): best research_report 0.662 (0.802), magazine 0.528 (0.677), academic_literature 0.483
  (0.612); then book 0.441, PPT2PDF 0.414, newspaper 0.355, colorful_textbook 0.318, exam_paper 0.312; worst note 0.265
  (0.342).
- conversion_stats.json: 1355/1355 pages with preds, all size_equal (no swapped/other sizes), unknown_labels empty.
  34614 raw boxes -> 33653 eval boxes. Dropped: 851 containers (all 167 equation_block + 684 of 741 list wrappers; the
  other 57 lists had no child inside and fell back to text), 110 unmapped (image_footnote, not an eval class),
  0 footnotes. No image_block wrappers appeared. abandon 3351 = header 1567 + page_number 955 + footer 693 + aside_text 76
  + page_footnote 60. dots regex salvage / token cap: not applicable (0).
- Comparison: MinerU2.5 mAP 0.3771 / mAP50 0.4881 vs PaddleOCR-VL 0.4986 / 0.6284 (-0.122 / -0.140) and GLM-OCR
  0.5120 / 0.6436 (-0.135 / -0.155). MinerU2.5 is better only on table_caption (0.419 vs 0.271 / 0.299) and
  figure_caption (0.252 vs 0.212 / 0.231); worse on every data_source (smallest gap magazine 0.528 vs 0.559 / 0.535,
  largest exam_paper 0.312 vs 0.501 / 0.491). Caveat: MinerU2.5 gives no box confidence, so every box is scored 1.0 and
  COCO AP has no ranking of boxes; PaddleOCR-VL and GLM-OCR keep their detector scores. Part of the gap is this scoring
  artefact, and part is the label/granularity mismatch above (formula number, equation blocks, lists); the numbers are
  not a fair ranking of MinerU2.5's layout quality.
- Deviations / fixes: run as in the pack (PARSER=mineru GPU_ID=1 BATCH=8). Two restarts with RESUME=1 (after the disk
  quota crash, and after the empty-raw-file conversion crash); code fix in parsers_infer.py as above, no change to the
  label map or eval. mineru-vl-utils logs every page's raw model output at DEBUG level, so log.txt / the run log is
  about 3 MB; the raw JSON files do not store raw_text for this parser.
- Smoke run (20 pages, all PPT2PDF, mAP 0.5936) moved to
  $DATA_ROOT/_smoke_runs/E-B6-01/20261210-experimenter-mineru2-5-omnidocbench-smoke20.
- Cleanup after the run: deleted $DATA_ROOT/_envs/vlm-parser-hf5 (6.8 GB), $DATA_ROOT/_weights/MinerU2.5-2509-1.2B
  (2.2 GB) and $DATA_ROOT/_weights/PP-DocLayoutV3_safetensors (128 MB); MinerU2.5 and GLM-OCR were the only users.
  Weights revision is recorded in config.yaml and the env in env.txt, so both can be re-created.

## Archive / cleanup (2026-12-11)
- Large outputs (all E-B6-01 omnidocbench preds, _smoke_runs/E-B6-01, 16 parser logs; 4195 files) archived to Drive as E-B6-01-parsers-outputs.tar.zst (6434453 B, md5 9d6cbb46fd84d9ce41f3776fbfb11e7a, https://drive.google.com/file/d/1MXQ9Q46uAPuCAbvBnKuCOQ51cpd3Bsr0/view) + .sha256 (https://drive.google.com/file/d/1sD2Y1kiR5__-mLOQYsJTzrBBtoo062Ey/view). Local preds, envs, weights and OmniDocBench GT/src deleted after MD5 verification; OmniDocBench raw GT (1.2 GB) was not archived (re-downloadable).
