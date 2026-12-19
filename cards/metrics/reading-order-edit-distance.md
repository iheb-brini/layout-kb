---
id: metric/reading-order-edit-distance
type: metric
title: "Reading-order edit distance (OmniDocBench 'Read Order Edit', normalised edit distance)"
aliases: ["Read Order Edit", "Read OrderEdit", "Reading Order Edit", "R-orderEdit", "reading order NED", "ro-edit-distance"]
blocks: [B4, B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2412.07626v2
    where: "s1: arXiv PDF v2 (25 Mar 2025, CVPR 2025): Sec. 3.2 p. 4; Sec. 3.3 p. 5; Sec. 4.1 'Reading Order Extraction' p. 5; Sec. 4.2 'Adjacency Search Match' and 'Ignore Handling' p. 5-6; Sec. 4.3 'Reading Order' p. 6-7; Table 2 p. 6; Table 5 p. 6; Sec. 5.1 p. 7; Suppl. Sec. III p. 13 and Sec. V 'Ignore handling' p. 14; reference [21] p. 9"
  - url: https://github.com/opendatalab/OmniDocBench/tree/59b103c4b47d3a01fada83491585d6512a40c0bc
    where: "s2: commit 59b103c4 (2026-04-10, head of branch v1_5 on 2026-12-17): dataset/end2end_dataset.py (get_page_elements lines 53-95, filtered_out_ignore lines 117-122, get_order_paired lines 125-143, process_get_matched_elements lines 253-340); metrics/cal_metric.py (call_Edit_dist lines 139-184); configs/end2end.yaml; utils/match_quick.py (gt_position / pred_position, lines 287-326 and 440-441); README.md ('Updates' 2025/09/25, 'End-to-End Evaluation' table header, end2end.yaml field explanations); licence Apache-2.0 per GitHub API; read as text on 2026-12-19, not run"
  - url: experiments/E-B4-03/ro_metrics.py
    where: "s3: our own scorer, module docstring lines 1-29 and score_page lines 220-246 (git 8e12418)"
  - url: runs/20261217-experimenter-rule-reading-order-omnidocbench/notes.md
    where: "s4: lines 11, 21 and section 'Which number is which' (lines 72-79)"
  - url: results/results.csv
    where: "s5: rows with metric = metric/reading-order-edit-distance (111 rows after the curator merge of L-000207: 85 reported, 26 reproduced), columns result_id, source and conditions; read 2026-12-19"
links:
  - paper/arxiv-2412.07626
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-0
  - dataset/omnidocbench-v1-5
  - dataset/textbite
  - dataset/ocr-d-layout-gt-dta
  - dataset/arams-28k
  - dataset/xdocparse
  - metric/reading-order-bleu
  - metric/average-relative-distance
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- Primary source: `paper/arxiv-2412.07626` (OmniDocBench, CVPR 2025) evaluates reading order "using the Normalized Edit Distance as metric" (Sec. 4.3, p. 6). [s1]
- Normalized Edit Distance is cited to Levenshtein (1966), reference [21] (Sec. 4.3, p. 6; references, p. 9). [s1]
- Scope in the paper: "It only involves text components, with tables, images, and ignored components excluded from the final reading order calculation" (Sec. 4.3, p. 6-7). [s1]
- Ignored components "participate in matching but are excluded from metric calculations": headers, footers, page numbers, page footnotes, and captions and footnotes of figures and tables (Sec. 4.2 'Ignore Handling', p. 6). [s1]
- Order source for the prediction: after element extraction, "the start and end positions of the extracted content in the original markdown are recorded for subsequent reading order calculation" (Sec. 4.1, p. 5). [s1]
- Ground truth: annotators add reading order to the layout boxes; all components except headers, footers and page notes carry reading order, "over 16,000 annotations" (Sec. 3.2.1 and 3.2.2, p. 4; Sec. 3.3, p. 5). [s1]
- Scale: fraction 0-1, lower is better (Table 2 header 'Read OrderEdit ↓', p. 6). [s1]
- The paper gives no formula beyond the name; the exact computation below is taken from the official toolkit. [s1] [s2]

## Formula as implemented (toolkit, branch v1_5 @ 59b103c4)
- Per page, the sequence compared is a list of GT reading-order indices, not characters: each matched text unit carries `gt_position` = the GT `order` field (or, when `order` is falsy, the GT item's `position` value, else an empty string) and `pred_position` = its position in the predicted markdown (utils/match_quick.py lines 287-326, 440-441). [s2]
- `gt` = all GT order indices of the page's scored text units, sorted ascending; `pred` = GT order indices of matched units, arranged by ascending predicted position (end2end_dataset.py `get_order_paired`, lines 125-132). [s2]
- Page score = `Levenshtein.distance(gt, pred) / max(len(pred), len(gt))`; pages where both lists are empty give no sample (lines 134-143). [s2]
- Units scored: GT categories text_block, title, code_txt, code_txt_caption, reference after removing figure_caption, figure_footnote, table_caption, table_footnote, code_algorithm, code_algorithm_caption, header, footer, page_footnote, page_number, equation_caption (lines 274-276, 327-333). [s2]
- Display formulas (equation_isolated) go to the formula metric, not to reading order (lines 315-320); tables are matched separately (lines 287-302). [s2]
- GT text blocks linked by a `truncated` relation are merged into one unit with the order of the first piece (`get_page_elements`, lines 53-95). [s2]
- The reading-order samples are scored by the registered `Edit_dist` metric (configs/end2end.yaml, `reading_order: metric: [Edit_dist]`). [s2]
- `call_Edit_dist` returns three aggregates: `ALL_page_avg` (per page sum of edits / sum of max lengths, then mean over pages), `edit_whole` (sum of edits / sum of max lengths over all samples) and `edit_sample_avg` (mean of per-sample ratios) (cal_metric.py lines 168-184). [s2]
- With one reading-order sample per page, `ALL_page_avg` equals `edit_sample_avg`, i.e. the macro mean of page scores; `edit_whole` is a length-weighted micro mean (cal_metric.py lines 168-184). [s2]
- Matching method: `quick_match` (Adjacency Search Match) by default; `no_split` "will not output attribute-level results or reading order results" (configs/end2end.yaml; README end2end.yaml explanations). [s2]
- In v1.5 the matching became "Hybrid Matching", letting formulas and text match each other (README 'Updates' 2025/09/25). [s2]

## Known pitfalls
- End-to-end number: it mixes ordering with text recognition and matching; a GT unit with no matched prediction stays in `gt` but not in `pred`, so missed content counts as deletions (get_order_paired lines 126-133). [s2]
- Predicted text with no GT match carries no GT index and does not enter `pred`, so hallucinated or extra paragraphs are not penalised by this metric (lines 126-128). [s2]
- Paragraph splitting is absorbed by Adjacency Search Match merging/splitting before the score (Sec. 4.2, p. 5); a split GT unit matched by several predictions contributes its indices in the merged entry (`gt_position` list, match_quick.py line 440). [s1] [s2]
- Order values that are falsy are dropped (`[x for x in ... if x]`, lines 130 and 133). A GT unit whose `order` is 0 or missing first falls back to its `position` value or an empty string (match_quick.py lines 306, 325, 440); if that is also falsy it is removed from both lists. Whether OmniDocBench stores order 0 was not checked. [s2]
- Version matters: the paper (981 pages) reports EN and ZH columns separately; the v1.5 leaderboard (1,355 pages per README) removed the EN/ZH grouping and averages over all pages (Table 2, p. 6; README 'Updates' 2025/09/25). [s1] [s2]
- The README does not say which of the three aggregates (`ALL_page_avg`, `edit_whole`, `edit_sample_avg`) is printed in the leaderboard column; see Open questions. [s2]
- Captions are excluded because models place them differently (e.g. Nougat puts image captions at the end of the page) (Suppl. Sec. V, p. 14). [s1]
- Layout matters: Table 5 reports per-layout means with large variances (e.g. MinerU single-column 0.311, variance 0.187, linked by the authors to handwritten notes) (Table 5, p. 6; Suppl. Sec. III, p. 13). [s1]

## Which datasets use it
- `dataset/omnidocbench-v1-0` (paper version, 981 pages; Table 2 and Table 5, p. 6). [s1]
- `dataset/omnidocbench-v1-5` (toolkit leaderboard column 'Read Order Edit'; README 'End-to-End Evaluation'). [s2]

## Row convention in this knowledge base
- One slug covers two different computations; read `conditions` before comparing rows. [s2] [s3]
- Toolkit convention (OmniDocBench "Read Order Edit"): rows from parser papers and r-0555, r-0558, r-0561 (our rule baselines under the toolkit convention with every GT block given, an oracle match). [s4]
- Our E-B4-03 convention (`ro-edit-distance` in ro_metrics.py): per page, sum over totally ordered GT chains of Levenshtein(prediction restricted to the chain, chain) / sum of chain lengths; chains of length >= 2 only; pages without an ordered GT pair are not scored; prediction must contain every GT item. [s3]
- E-B4-03 rows are therefore an ordering-only score on given items and are not the toolkit number (notes 'Which number is which'). [s4]

## Reported results (rows in results/results.csv)
- OmniDocBench v1.0, paper `paper/arxiv-2510.14528`: r-0006, r-0007; v1.5: r-0002. [s5]
- `paper/arxiv-2509.22186`: r-0009; `paper/arxiv-2512.02498`: r-0057, r-0058 (OmniDocBench) and r-0063 (`dataset/xdocparse`); `paper/arxiv-2603.10910`: r-0068. [s5]
- Secondary report (`paper/arxiv-2410.21169`, survey table copying OmniDocBench v1.5 numbers): r-0799, r-0803, r-0807, r-0811, r-0815, r-0819, r-0823, r-0827, r-0831, r-0836, r-0840, r-0844, r-0848, r-0852, r-0856, r-0860, r-0864, r-0868, r-0872, r-0876, r-0880, r-0884, r-0888, r-0892, r-0896, r-0900, r-0904, r-0908, r-0912. [s5]
- From the primary source: r-1446 to r-1493, 48 rows (Table 2 EN/ZH and Table 5 per layout, 8 systems; merged by curator lead L-000207). [s1] [s5]

## Reproduced results (rows in results/results.csv)
- OmniDocBench v1.5, rule baselines on GT blocks (run 20261217-experimenter-rule-reading-order-omnidocbench): r-0554, r-0557, r-0560 (our content view) and r-0555, r-0558, r-0561 (toolkit convention, cross-checked against the toolkit `get_order_paired` with max difference 0.0). [s4] [s5]
- E-B4-03 convention on historical sets (conditions name ro_metrics.py): TextBite r-0216, r-0218, r-0220, r-0222, r-0791; OCR-D Layout GT DTA r-0224, r-0226, r-0228, r-0230, r-0793; ARAMS 28k r-0232, r-0234, r-0236, r-0238, r-0795. [s5]
- PaddleOCR-VL matched-subset rows (only GT items matched by PaddleOCR-VL at IoU >= 0.5 are scored; conditions do not name the scorer file): TextBite r-0240, r-0242; OCR-D Layout GT DTA r-0244, r-0246, r-0248. [s5]
- r-0791, r-0793, r-0795 supersede r-0222, r-0230, r-0238 per their conditions (LayoutReader output-reading fix). [s5]

## Open questions
- Which aggregate (`ALL_page_avg`, `edit_whole` or `edit_sample_avg`) is the number in the paper's Table 2 and the v1.5 leaderboard; show_result.py / end2end_run_eval.py were not read for this.
- Whether the v1.0 paper numbers were produced with the same `get_order_paired` code (branch v1_0 not read).
- Whether any OmniDocBench GT element has `order` 0 (dropped by the falsy filter).
