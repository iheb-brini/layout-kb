---
id: method/column-aware-order
type: method
title: "Column-aware reading order (E-B4-03 rule `columns`)"
aliases: ["columns (E-B4-03 rule)", "column-aware rule", "column-aware ordering", "columns-rtl"]
blocks: [B4]
status: found
scope: in
sources:
  - url: experiments/E-B4-03/ro_rules.py
    where: "s1: repository file at commit 8e12418 (our own code, standard library only), read in full 2026-12-19: docstring lines 2 and 9-14 (definition of `columns`), lines 16-17 (leak guard: only bbox used, ties by shuffled input position), lines 27-28 (SPAN_FACTOR = 1.6, COL_OVERLAP = 0.3), lines 36-38 (mirror() for right-to-left), lines 77-126 (columns()), line 117 (band assignment by bisect_right), line 125 (assert every box output once)"
  - url: experiments/E-B4-03/README.md
    where: "s2: repository file at commit fd52088, read in full 2026-12-19: Methods table row `columns` and the note under it ('No official implementation was used. The two constants (1.6 and 0.3) are our choice'), row `*-rtl`; Leak guard bullets; Known risks item 5 ('The rule constants are ours')"
  - url: results/results.csv
    where: "s3: rows with method = method/column-aware-order, read 2026-12-19: r-0219, r-0220, r-0227, r-0228, r-0235, r-0236, r-0241, r-0242, r-0247, r-0248, r-0559, r-0560, r-0561 (13 rows, all kind = reproduced)"
  - url: runs/20261201-experimenter-reading-order-historical-layoutreader/notes.md
    where: "s4: line 5 (methods incl. columns and columns-rtl), lines 9-10 (TextBite), 18-19 (OCR-D-DTA), 27-28 (AraMS-28k), line 70 (LayoutReader vs xycut and columns on TextBite)"
  - url: runs/20261201-experimenter-reading-order-historical-pvl-ocrd-all/notes.md
    where: "s5: line 11 (columns@pvl-matched on OCR-D-DTA, 3419 pages), line 29 (columns@pvl-matched worse than naive@pvl-matched on tau and ned), line 30 (contrast with TextBite)"
  - url: runs/20261129-experimenter-reading-order-historical/notes.md
    where: "s6: line 11 (columns@pvl-matched on TextBite, 153 pages), line 66 (PaddleOCR-VL 0.987 vs columns@pvl-matched 0.925 on the same items)"
  - url: runs/20261217-experimenter-rule-reading-order-omnidocbench/notes.md
    where: "s7: line 7 (E-B4-03 rules imported unchanged), results table lines 32-37 (columns row), lines 41-48 (paired bootstrap columns - xycut), lines 52-57 (findings: layout type decides the winner)"
  - url: runs/20261219-experimenter-reading-order-historical-layoutreader-fix/notes.md
    where: "s8: line 8 (re-run: all 18 rule rows equal r-0215..r-0236 to 4 decimals), lines 44-45, 53-54, 62-63 (columns and columns-rtl scores)"
links: [method/top-to-bottom-order, method/xy-cut, method/layoutreader, method/paddleocr-vl, dataset/textbite, dataset/ocr-d-layout-gt-dta, dataset/arams-28k, dataset/omnidocbench-v1-5, metric/kendall-tau, metric/reading-order-edit-distance]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: this repository's own rule `columns` in experiments/E-B4-03/ro_rules.py; no paper introduces it [s1][s2]
The README states that no official implementation was used and that both constants are the experimenter's choice [s2]

## What it is (≤5 lines)
- A rule that orders the given boxes of a page by first grouping narrow boxes into columns, then reading band by band, column by column (docstring lines 9-14) [s1]
- Wide boxes that overlap two or more columns are "spanning" (headlines, column-wide titles) and cut the page into horizontal bands (docstring lines 10-12) [s1]
- It was written as one of three rule baselines (`naive`, `xycut`, `columns`) for experiment E-B4-03, reading order on historical documents (README, Methods table) [s2]
- Every row in results/results.csv that uses this id is a reproduced (our own) score; no reported row exists [s3]

## Paradigm
- rule-based; no training, two fixed constants (SPAN_FACTOR = 1.6, COL_OVERLAP = 0.3) (lines 27-28) [s1]

## Inputs / outputs
- Input: a list of items with a `bbox` (x0, y0, x1, y1); only the box is used, never the id (lines 16-17) [s1]
- In all runs the inputs are ground-truth regions, lines or blocks, so only ordering is measured (README, Question; conditions of every row) [s2][s3]
- Output: a permutation of the input items; an assert checks that no box is lost or duplicated (line 125) [s1]
- `columns-rtl` mirrors x (x → −x) before ordering, for right-to-left scripts (lines 36-38; README row `*-rtl`) [s1][s2]

## Key idea (≤5 lines)
- Narrow boxes (width ≤ 1.6 × median width) are joined into columns: connected components of x-overlap ≥ 0.3 × the narrower box's width (docstring lines 9-11; columns() union-find) [s1]
- A wide box overlapping ≥ 2 columns is spanning; one overlapping exactly one column joins it; one overlapping none becomes its own column (columns(), lines 77-126) [s1]
- Each column box goes to the band between the vertical centres of consecutive spanning boxes (bisect_right, line 117) [s1]
- Output: for each band top to bottom, its columns left to right (by left x extent), each column top to bottom; then the spanning box that closes the band (docstring lines 12-14) [s1]
- Ties are broken by the item's position in the shuffled input list, not by id (lines 16-17; README Leak guard) [s1][s2]

## Reported results
- None: no paper reports this rule; all 13 rows using this id are `reproduced` [s3]

## Reproduced results
- TextBite v1.0.2 test, box level, 840 pages: Kendall tau 0.8613, edit distance 0.0813 (r-0219, r-0220) [s3][s4]
- OCR-D-LAYOUT-GT-DTA, region level, 4399 pages: Kendall tau 0.8527, edit distance 0.1781 (r-0227, r-0228) [s3][s4]
- AraMS-28k, line level, 313 pages: Kendall tau 0.9549, edit distance 0.0003 (r-0235, r-0236) [s3][s4]
- TextBite test, PaddleOCR-VL-matched items, 153 pages: Kendall tau 0.9246, edit distance 0.0467 (r-0241, r-0242) [s3][s6]
- OCR-D-LAYOUT-GT-DTA, PaddleOCR-VL-matched regions, 3419 pages: Kendall tau 0.7796, edit distance 0.1822 (r-0247, r-0248) [s3][s5]
- OmniDocBench v1.5 GT blocks, content view, 1305 pages: Kendall tau 0.91, edit distance 0.17 (r-0559, r-0560) [s3][s7]
- OmniDocBench v1.5, toolkit text-block convention with oracle match, 1290 pages: edit distance 0.111 (r-0561) [s3][s7]
- The 2026-12-19 LayoutReader re-run repeated the rules; all rule rows matched r-0215..r-0236 to 4 decimals (notes line 8) [s8]
- `columns-rtl` (not in results.csv): TextBite tau 0.2483, OCR-D-DTA 0.8390, AraMS-28k 0.9593 (notes lines 10, 19, 28) [s4]

## Comparison notes from the runs
- TextBite: `columns` scores tau 0.861 against 0.802 for `xycut` and 0.364 for the layout-only LayoutReader port (notes line 70) [s4]
- OCR-D-DTA, PaddleOCR-VL-matched regions: `columns@pvl-matched` is worse than `naive@pvl-matched` on tau (0.780 vs 0.876) and edit distance (notes line 29) [s5]
- OmniDocBench content view: `columns` is significantly worse than `xycut` (paired bootstrap tau −0.016, 95% CI −0.026…−0.006); on text-only blocks the two tie (notes lines 41-52) [s7]
- OmniDocBench double-column pages: `columns` official edit 0.049 vs `xycut` 0.339; newspapers favour `xycut` (0.232 vs 0.395) (notes lines 53-57) [s7]

## Code / weights
- Code: experiments/E-B4-03/ro_rules.py, function columns(); run as `python3 -I ro_rules.py --pages pages.jsonl --out preds.jsonl --methods columns` (docstring and main()) [s1]
- No weights (no learning) [s1]

## Compute
- CPU only; README estimates rules plus scoring take minutes (UNVERIFIED in the README) [s2]
- Column grouping compares every pair of narrow boxes, so cost grows quadratically with boxes per page (columns(), nested loop) [s1]

## Open questions
- No published method was found that defines this exact rule; XY-Cut++ (arXiv 2504.10258, Liu, Li, Wei 2025) also masks spanning elements before cutting, but it was not read here and is not the source of this rule. A read_paper lead is proposed (L-000182-1).
- The constants 1.6 and 0.3 were not tuned or ablated in any run; sensitivity is unknown (README Known risks 5).
- Whether the README's "UNVERIFIED" runtime estimate holds was not checked here.
