---
id: metric/kendall-tau
type: metric
title: "Kendall's tau (rank correlation between predicted and ground-truth reading order)"
aliases: ["Kendall tau", "Kendall's τ", "kendall-tau", "tau-a", "Kendall rank correlation coefficient"]
blocks: [B4]
status: verified
scope: in
sources:
  - url: https://archive.org/details/sim_biometrika_1938-06_30_part-i-ii   # s1
    where: "Kendall, 'A New Measure of Rank Correlation', Biometrika 30 (1938), DOI 10.1093/biomet/30.1-2.81; scanned issue, article on PDF pages 83-95 = printed pp. 81-93: Sec. 2 and eq. (1) pp. 81-82; Sec. 4 p. 83; Sec. 5-6 pp. 83-84; Sec. 8-9 p. 85; eqs. (5)-(7) p. 89. Carded as paper/doi-10-1093-biomet-30-1-2-81"
  - url: https://arxiv.org/abs/2606.04166v1   # s2
    where: "Orli paper, Sec. 4.2 'Evaluation Metrics', p. 11; Table 4 and caption, p. 14; Sec. 5.3, pp. 13-14 (as recorded in cards/papers/arxiv-2606.04166.md)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/metrics.py   # s3
    where: "commit f495aee: `from scipy.stats import kendalltau` (line 28); compute_ordering_metrics lines 198-244 (match_threshold 0.5, fewer than 2 matches -> NaN, tau from kendalltau(pred_ranks, gt_ranks) at line 240); aggregate_metrics lines 366-370 (mean over pages, NaN skipped); read as text 2026-12-19, not run"
  - url: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kendalltau.html   # s4
    where: "SciPy v1.18.0 docs page read 2026-12-19: parameter `variant` 'Default is ‘b’'; Notes: tau_b = (P - Q) / sqrt((P + Q + T) * (P + Q + U)), T and U = ties only in x and only in y; `nan_policy` default 'propagate'"
  - url: experiments/E-B4-03/ro_metrics.py   # s5
    where: "our scorer, git 8e12418: module docstring lines 1-29; score_page lines 220-245; aggregate lines 252-271"
  - url: results/results.csv   # s6
    where: "rows with metric = metric/kendall-tau (27 rows: 4 reported, 23 reproduced), columns result_id, kind, conditions, source; read 2026-12-19"
links: [paper/doi-10-1093-biomet-30-1-2-81, paper/arxiv-2606.04166, method/orli, metric/matched-line-coverage, metric/spearman-footrule, metric/reading-order-edit-distance, metric/average-relative-distance, dataset/ohg, dataset/fcr, dataset/read-abp, dataset/textbite, dataset/ocr-d-layout-gt-dta, dataset/arams-28k, dataset/omnidocbench-v1-5]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition (primary source)

- Primary source: M. G. Kendall, "A New Measure of Rank Correlation", Biometrika 30, 1938, pp. 81-93 (`paper/doi-10-1093-biomet-30-1-2-81`). [s1]
- For n items with an objective order and a second ranking, each of the n(n-1)/2 pairs scores +1 if the ranking keeps the pair's order and -1 if it reverses it; Sigma = sum of scores (Sec. 2, pp. 81-82). [s1]
- tau = 2 Sigma / (n(n-1)) (eq. (1), p. 82). [s1]
- Written with C concordant and D discordant pairs: Sigma = C - D and C + D = n(n-1)/2, so tau = (C - D) / (C + D) = 1 - 4D / (n(n-1)); the paper writes the same count as Sigma = 2k - n(n-1)/2 with k concordant pairs (Sec. 4, p. 83). [s1]
- Range [-1, 1]; +1 if and only if the orders agree, -1 if and only if one is the exact reverse; higher is better (Sec. 8, p. 85). [s1]
- Symmetric: the same value whichever ranking is taken as the reference (Sec. 6, pp. 83-84). [s1]
- Null standard error when all n! orders are equally likely: sigma_tau = (1/3) sqrt(2(2n+5) / (n(n-1))) (eq. (6), p. 89). [s1]
- The 1938 paper defines tau for rankings without ties (the variant later called tau-a); ties are not treated there (whole text, pp. 81-93). [s1]

## How it is used for reading order

- Orli paper: tau(t, m) = 1 - 4 D(t, m) / (n(n-1)), D = discordant pairs among the n matched lines, computed on matched line instances only and reported with matched-line coverage (Sec. 4.2, p. 11). [s2]
- Orli reference implementation: one-to-one matched lines with score >= 0.5 are ranked by GT index and by predicted index, then `scipy.stats.kendalltau(pred_ranks, gt_ranks)`; pages with fewer than 2 such lines give NaN and are skipped in the page mean (metrics.py lines 198-244, 366-370). [s3]
- `scipy.stats.kendalltau` returns tau-b by default; with no ties (T = U = 0) tau-b = (P - Q) / (P + Q), which is Kendall's 1938 tau; rank vectors built from distinct indices have no ties. [s4] [s3] [s1]
- Our scorer (E-B4-03 `ro_metrics.py`): GT is a partial order; per page, C and D are counted over GT-ordered pairs only, kendall-tau = (C - D) / (C + D); for a total order this is "the usual Kendall tau" (docstring lines 17-20; score_page lines 231-240). [s5]
- Our scorer reports the macro mean over pages (`aggregate`, key `kendall-tau`) and also a pooled micro value; pages with no GT pair are not scored (lines 252-268). [s5]
- Our scorer raises an error if the prediction misses a GT item or repeats one, so it scores ordering of given items, not detection (score_page lines 223-228). [s5]

## Known pitfalls

- Partial orders: Kendall 1938 compares two complete rankings; our E-B4-03 convention ignores pairs the GT leaves unordered, so its value is not the 1938 tau when the GT is not a total order. [s1] [s5]
- Matched subsets: both Orli and our PaddleOCR-VL rows score only GT items matched to a prediction; a value on a small matched subset can be high while many items are missing, so read coverage or the matched-item condition next to it. [s2] [s6]
- Variant: library defaults differ from the 1938 definition when ties exist (SciPy default tau-b). [s4] [s1]
- Aggregation: a page mean (macro) and a pooled-pairs mean (micro) differ; pages with many items weigh more in the micro value. [s5]
- Converted values: the Orli paper converts TBLR and FDTD numbers from Kendall distance (average swaps) "to approximate Kendall τ using the average number of lines per page", so those comparison values are approximations (Table 4 caption, p. 14). [s2]
- Separate slugs in results.csv: `metric/kendall-tau-distance` (D / (C + D), lower is better; 9 HyePress-RO rows between r-0120 and r-0130; r-0121 and r-0123 in that range are `metric/spearman-footrule`) and `metric/kendall-tau-b-pixel-vs-object` (tau-b between metric rankings, r-0562 to r-0571) are not this metric. [s6] [s5]

## Which datasets use it

- OHG, FCR and READ-ABP line-level reading order (Orli Table 4, p. 14). [s2]
- TextBite, OCR-D-LAYOUT-GT-DTA, AraMS-28k and OmniDocBench v1.5 in our runs (E-B4-03 convention). [s6]

## Reported results (rows in results/results.csv)

- `paper/arxiv-2606.04166` (Orli, Table 4, p. 14): r-0088 (OHG), r-0090 (FCR), r-0092 (READ-ABP zero-shot), r-0093 (READ-ABP fine-tuned). [s6]

## Reproduced results (rows in results/results.csv)

- Rule baselines and LayoutReader port on GT regions/lines, run 20261201-experimenter-reading-order-historical-layoutreader: TextBite r-0215, r-0217, r-0219, r-0221; OCR-D-LAYOUT-GT-DTA r-0223, r-0225, r-0227, r-0229; AraMS-28k r-0231, r-0233, r-0235, r-0237. [s6]
- LayoutReader port after the output-reading fix, run 20261219-experimenter-reading-order-historical-layoutreader-fix: r-0790 (TextBite), r-0792 (OCR-D-LAYOUT-GT-DTA), r-0794 (AraMS-28k); their conditions say they supersede r-0221, r-0229, r-0237, whose values came from reading the port output inverted. [s6]
- PaddleOCR-VL-matched subsets: TextBite r-0239, r-0241 (run 20261129-experimenter-reading-order-historical); OCR-D-LAYOUT-GT-DTA r-0243, r-0245, r-0247 (run 20261201-experimenter-reading-order-historical-pvl-ocrd-all). [s6]
- OmniDocBench v1.5 rule baselines on GT blocks, run 20261217-experimenter-rule-reading-order-omnidocbench: r-0553, r-0556, r-0559. [s6]

## Open questions

- The conditions of r-0239 to r-0247 do not name the scorer file; whether they used `ro_metrics.py` was not checked here. [s6]
- Whether any reading-order paper defines a tie-aware or partial-order Kendall tau that matches our E-B4-03 convention was not searched. [s5]
