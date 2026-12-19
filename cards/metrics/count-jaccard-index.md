---
id: metric/count-jaccard-index
type: metric
title: Count Jaccard Index
aliases: ["Count Jaccard", "Jaccard_article", "Jaccard_section", "Count Jaccard Similarity", "Jaccard Error Rate (name used in the newspaper-eval documentation)"]
blocks: [B7, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1; Sec. 7.1, p. 14 (definition and formula); Sec. 7.2 and Table 2, p. 15"
  - url: https://gitlab.teklia.com/adr/newspaper/evaluation
    where: "s2: commit 3016ea1 (master, 2026-07-06): newspaper_eval/layout/count_jaccard_similarity.py (jaccard lines 19-25, count_matches lines 28-86, count_class lines 89-119, macro_average lines 122-128, evaluate_count_jaccard_similarity lines 131-289), newspaper_eval/utils.py (lines 42-73), newspaper_eval/cli.py (line 80), docs/modules/ROOT/pages/usage/jaccard/index.adoc; source read as text on 2026-11-28, not run"
links:
  - paper/arxiv-2607.15082
  - dataset/finlam-la-liberte
  - method/tiramisu
  - method/finlam-bottom-up-pipeline
  - metric/article-separation-f1
  - code/teklia-newspaper-evaluation
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- Purpose: measure whether a system predicts the right number of elements at a hierarchy level, "without requiring exact matching of positions" (Sec. 7.1, p. 14). [s1]
- Formula as text: Jaccard(c_true, c_pred) = min(c_true, c_pred) / max(c_true, c_pred), where c_true and c_pred are the numbers of ground-truth and predicted elements (Sec. 7.1, p. 14). [s1]
- Range 0 (worst) to 1 (best); printed in percent in the paper (Sec. 7.1, p. 14; Table 2, p. 15). [s1]
- Computed at page level (Sec. 7.1, p. 14). [s1]
- Levels reported in the paper: number of articles (Jaccard_article) and number of sections (Jaccard_section) (Table 2, p. 15). [s1]

## Reference implementation
- Repository: https://gitlab.teklia.com/adr/newspaper/evaluation, command `newspaper-eval jaccard` (help text "Count Jaccard Similarity Metric."). [s2]
- `count_jaccard_similarity.py::jaccard(count_true, count_pred)` returns `min / max`, and returns `None` when its first argument is 0. [s2]
- Article and section counts are the numbers of masks built by `utils.py::_to_article_or_section_masks`, i.e. the highest article (or section) id on the page + 1. [s2]
- Aggregation: one value per page, then `macro_average` takes the mean over pages, skipping pages whose value is `None`; the article and section counts are stored under the page level as "ARTICLE" and "SECTION". [s2]
- The same command also outputs a per-class count Jaccard for zones (per page, and inside matched articles and sections using Hungarian matching at IoU 0.5); the paper does not report these. [s2] [s1]

## Known pitfalls
- It compares counts only: a page with the right number of articles in the wrong places scores 1 (definition, Sec. 7.1, p. 14). [s1]
- Naming: the tool's documentation and its output column call the same quantity "Jaccard Error Rate (%)", although by the formula higher is better. [s2]
- It is not the set-overlap Jaccard index (intersection over union of sets); it is a ratio of two counts (Sec. 7.1, p. 14). [s1]
- In `count_matches` at commit 3016ea1 the variable named `pred_masks` is built from `label.zones` and `target_masks` from `pred.zones` (lines 47-60), and the count score is `jaccard(len(target_masks), len(pred_masks))` (line 84); min / max is symmetric, but the `None` case then applies when the prediction has zero articles (or sections), so such a page is left out of the mean instead of scoring 0 (reading of the source, not run). [s2]
- Because the count is "highest id + 1", an id numbering with gaps changes the count (reading of `utils.py` line 57, not run). [s2]
- Sec. 7.1 (p. 14) says the index is computed "considering the sequence of blocks (BLEU_block) and articles (BLEU_article)", which does not match the columns of Table 2 (Jaccard_article, Jaccard_section); no block-level value is printed. [s1]
- The repository commit used for the paper's numbers is not stated in the paper. [s1]

## Which datasets use it
- `dataset/finlam-la-liberte` in `paper/arxiv-2607.15082`: Table 2 (p. 15), where the top-down model Tiramisu has the highest values (89.00 % article, 83.78 % section). [s1]

## Row convention in this knowledge base
- Rows use `metric/count-jaccard-index` with `level=article` or `level=section` in `conditions`; only article-level rows exist, r-0111 and r-0117 of `results/results.csv` (merged from `results/inbox/L-000023.csv`). [s1]
