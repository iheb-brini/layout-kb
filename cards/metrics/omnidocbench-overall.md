---
id: metric/omnidocbench-overall
type: metric
title: "OmniDocBench Overall (end-to-end parsing score, v1.5 and later)"
aliases: ["Overall", "OmniDocBench Overall", "Overall score", "Overall↑", "OmniDocBench v1.5 Overall"]
blocks: [B6]
status: verified
scope: in
sources:
  - url: https://github.com/opendatalab/OmniDocBench/blob/59b103c4b47d3a01fada83491585d6512a40c0bc/README.md
    where: "s1: README.md at commit 59b103c4 (2026-04-10, head of branch v1_5 on 2026-12-19): 'Overview' line 88; 'Updates' 2025/09/25 entry lines 68-72; 'End-to-End Evaluation' lines 410-414 (formula); leaderboard table 'Comprehensive evaluation of document parsing on OmniDocBench (v1.5)' lines 416-849 (header lines 419-429, PaddleOCR-VL row lines 465-472); CDM paragraph line 904"
  - url: https://github.com/opendatalab/OmniDocBench/blob/59b103c4b47d3a01fada83491585d6512a40c0bc/tools/generate_result_tables.ipynb
    where: "s2: notebook at commit 59b103c4 (last changed in commit 644aa259, 2025-11-06), cell 1 'overall result: not distinguishing between Chinese and English, page-level average', raw JSON lines 86-110 (overall formula line 110)"
  - url: https://github.com/opendatalab/OmniDocBench/blob/59b103c4b47d3a01fada83491585d6512a40c0bc/metrics/show_result.py
    where: "s3: metrics/show_result.py get_page_split lines 83-139 at commit 59b103c4; metrics/cal_metric.py call_Edit_dist lines 140-184 at the same commit; read as text, not run"
  - url: https://github.com/opendatalab/OmniDocBench/blob/66489b1cba746369d3312e8238248143e086d130/README.md
    where: "s4: README.md on branch main at commit 66489b1c (2026-12-17): 'Updates' 2026/04/30 line 84, 2026/04/10 v1.5 -> v1.6 entry lines 86-89, 2025/09/25 entry lines 97-100; 'End-to-End Evaluation' lines 532-537 (formula, table caption 'v1.6_full'); notebook formula unchanged on main (tools/generate_result_tables.ipynb raw line 366)"
  - url: https://arxiv.org/abs/2412.07626v2
    where: "s5: arXiv PDF v2 (25 Mar 2025), Table 2 and caption, p. 6 (columns TextEdit, FormulaEdit, FormulaCDM, TableTEDS, TableEdit, Read OrderEdit, OverallEdit, each EN/ZH); local copy data/papers/arxiv-2412.07626.pdf, text searched for 'overall' 2026-12-19; 981 pages: Sec. 3.3 'Page Diversity', p. 5"
  - url: https://api.github.com/repos/opendatalab/OmniDocBench
    where: "s6: GitHub API repository record queried 2026-12-19: license spdx_id Apache-2.0, default_branch main, pushed_at 2026-12-17T10:07:23Z"
  - url: results/results.csv
    where: "s7: rows with metric = metric/omnidocbench-overall (74 rows after the L-000211 merge, all kind reported), columns result_id, method and source; read 2026-12-19"
links:
  - paper/arxiv-2412.07626
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-5
  - dataset/omnidocbench-v1-0
  - metric/teds
  - metric/teds-s
  - metric/reading-order-edit-distance
  - method/paddleocr-vl
  - method/mineru2-5
  - method/glm-ocr
  - method/dots-ocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: the official OmniDocBench repository README; no paper defines this score. The OmniDocBench paper (arXiv v2) reports an "OverallEdit" column instead, a different metric (see pitfalls) [s1] [s5]

## Definition
- Introduced with the v1.0 -> v1.5 update of 2025/09/25: "The **Overall** metric is now calculated as ((1 - text Edit distance) * 100 + table TEDS + formula CDM) / 3" (README 'Updates', line 71). [s1]
- Formula as text: Overall = ((1 - Text Edit Distance) x 100 + Table TEDS + Formula CDM) / 3 (README 'End-to-End Evaluation', line 414). [s1]
- Text Edit Distance is a normalised edit distance in 0-1 (lower is better); Table TEDS and Formula CDM are on 0-100 (higher is better); Overall is on 0-100, higher is better (leaderboard header 'Overall↑', 'Text Edit↓', 'Formula CDM↑', 'Table TEDS↑', lines 419-429). [s1]
- The three parts have equal weight 1/3; Table TEDS-S and Read Order Edit are printed in the same table but are not part of Overall (formula line 414; header lines 419-429). [s1]
- Input: the model's Markdown output for the whole page; "The evaluation uses the model's Markdown output of the entire PDF page parsing results as the prediction" (line 412). [s1]
- Same v1.5 update removed the Chinese/English grouping; the leaderboard averages over all pages (README 'Updates', line 71). [s1]

## How the reference implementation computes it
- The score is not computed by the evaluation run itself; it is computed afterwards in `tools/generate_result_tables.ipynb`, cell 1, from `<ocr_type>_quick_match_metric_result.json` (raw lines 86-110). [s2]
- Line 110: `df['overall'] = ((1-df['text_block_Edit_dist'])*100 + df['display_formula_CDM'] + df['table_TEDS'])/3`. [s2]
- Text part: `result['text_block']['all']['Edit_dist']['ALL_page_avg']`, i.e. text blocks only, page-level average (line 105). [s2]
- `ALL_page_avg`: per page, sum of Levenshtein edits / sum of max(len(gt), len(pred)) over that page's matched samples, then mean over pages (cal_metric.py `call_Edit_dist`, lines 168-184). [s3]
- Formula and table parts: `result[category]['page'][metric]['ALL'] * 100`, for `display_formula` CDM and `table` TEDS (lines 99-101). [s2]
- The 'page' value is a mean of sample scores within each page, then a mean over pages (show_result.py `get_page_split`, lines 129-134). [s3]
- If the result file has no CDM (or no TEDS) entry, the notebook writes 0 for that part (lines 102-103), so Overall drops by a third of the missing score. [s2]
- The data frame is rounded to 3 decimals before line 110 computes Overall (`.round(3)`, line 109). [s2]
- CDM runs only in a separate CDM environment, called as `CDM` in the config; `CDM_plain` only exports formula pairs in CDM input format (README line 904). [s1]
- Toolkit licence Apache-2.0 (GitHub API). [s6]

## Known pitfalls
- Not the paper's "OverallEdit": arXiv v2 Table 2 reports OverallEdit (lower is better, 0-1) separately for EN and ZH on the 981-page v1.0 set; it has no 0-100 Overall column (Table 2, p. 6). [s5]
- In this knowledge base that older score has its own slug, `metric/omnidocbench-overall-edit` (e.g. r-0003, r-0004, r-0005). [s7]
- Benchmark version changes the number: v1.5 added 374 pages and changed matching (hybrid matching of formulas and text) and DPI (README lines 68-72). [s1]
- v1.6 (2026/04/10) keeps the same Overall formula but adds 296 harder pages and a new matching method (MGAM), and v1.7 followed on 2026/04/30; main now shows a 'v1.6_full' table (README main lines 84-89, 532-537). [s4]
- So Overall values from v1.5 and v1.6 leaderboards are not comparable; record the version in `dataset` and `conditions`. [s1] [s4]
- Recomputing from the printed leaderboard row is not exact: PaddleOCR-VL row Text Edit 0.035, Formula CDM 91.22, Table TEDS 90.89 gives (96.5 + 91.22 + 90.89)/3 = 92.87, printed Overall 92.86 (lines 465-472). [s1]
- Formula recognition (CDM) and text recognition carry two thirds of the weight; Overall is an end-to-end parsing score, not a layout detection score (formula line 414). [s1]
- The same model can carry different Overall values in different sources: README v1.5 row MinerU2.5 90.93 (line 497) vs r-0008 90.67 and r-0897 90.67; GLM-OCR 94.35 (line 447) vs r-0067 and r-0909 94.62. [s1] [s7]
- The README does not state model versions, prompts or inference settings for leaderboard rows (table lines 416-849). [s1]

## Which datasets use it
- `dataset/omnidocbench-v1-5`: "This benchmark includes 1355 PDF pages" (README line 88); leaderboard in README lines 416-849. [s1]
- Later OmniDocBench versions v1.6 / v1.7 (branch main). [s4]

## Reported results (rows in results/results.csv)
- Primary paper of method: r-0001 (PaddleOCR-VL, cites arXiv 2510.14528v4 Table 2), r-0008 (MinerU2.5), r-0067 (GLM-OCR). [s7]
- Secondary report (`paper/arxiv-2410.21169`, survey table copying OmniDocBench v1.5 numbers): r-0796, r-0800, r-0804, r-0808, r-0812, r-0816, r-0820, r-0824, r-0828, r-0832, r-0833, r-0837, r-0841, r-0845, r-0849, r-0853, r-0857, r-0861, r-0865, r-0869, r-0873, r-0877, r-0881, r-0885, r-0889, r-0893, r-0897, r-0901, r-0905, r-0909. [s7]
- From the primary source (README v1.5 leaderboard, lines 416-849): r-1584 to r-1624, one row per model (41 rows). [s1] [s7]

## Reproduced results (rows in results/results.csv)
- None: no row with `kind` reproduced uses this metric (2026-12-19). [s7]

## Open questions
- Which exact code produced the printed leaderboard values (the notebook rounds inputs to 3 decimals; the PaddleOCR-VL row recomputes to 92.87, not 92.86).
- Whether the v1.5 leaderboard rows were all re-run with the same v1.5 code, or partly carried over from earlier runs.
- Several survey-copied rows differ from the README v1.5 row for the same model (e.g. DeepSeek-OCR-2 r-0865 91.09 vs README 89.17; Dolphin-1.5 r-0881 83.21 vs README 85.07); flagged in `blocks/B6-vlm-parsers/index.md` (curator, L-000211), together with Mistral OCR r-0833 74.82 vs README 78.83.
- CDM and TEDS primary definitions are not carded from their defining papers yet (CDM: arXiv 2409.03643, proposed as a lead).
