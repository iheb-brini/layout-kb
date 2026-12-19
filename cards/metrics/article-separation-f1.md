---
id: metric/article-separation-f1
type: metric
title: Article Separation (AS@IoU) precision, recall, F1 and matched mIoU
aliases: ["AS", "AS@0.5", "Article Separation metric", "article segmentation F1", "article mIOU", "metric/article-separation-miou"]
blocks: [B7, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1; Sec. 7.1 'Article separation quality', p. 13; Sec. 7.2 and Table 2, p. 15"
  - url: https://gitlab.teklia.com/adr/newspaper/evaluation
    where: "s2: commit 3016ea1 (master, 2026-07-06): newspaper_eval/article_separation/miou.py (get_metrics lines 22-80, evaluate_article_segmentation lines 83-220), newspaper_eval/matching.py (lines 6-38), newspaper_eval/utils.py (_to_article_or_section_masks lines 42-73), docs/modules/ROOT/pages/usage/article_separation/index.adoc; GitLab API project record 386 (license); source read as text on 2026-11-28, not run"
links:
  - paper/arxiv-2607.15082
  - dataset/finlam-la-liberte
  - method/tiramisu
  - method/finlam-bottom-up-pipeline
  - metric/count-jaccard-index
  - metric/reading-order-bleu
  - code/teklia-newspaper-evaluation
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- Purpose: score how well predicted articles coincide with ground-truth articles on a newspaper page, introduced as "AS (Article Separation)" in `paper/arxiv-2607.15082` (Sec. 7.1, p. 13). [s1]
- Each article, predicted or ground truth, is represented by one mask: the union of its constituent blocks (Sec. 7.1, p. 13). [s1]
- Matching: the Hungarian algorithm finds a one-to-one assignment between predicted and ground-truth masks that maximises overlap; a pair is a valid match if its mask IoU passes a threshold (IoU >= 0.5 for AS@0.5) (Sec. 7.1, p. 13). [s1]
- Counts: TP = valid matches, FP = predicted articles without a valid match, FN = ground-truth articles without a valid match; the paper names TP, FP and FN after the matching (Sec. 7.1, p. 13), and the code defines them per page as tp = number of matches, fp = predicted masks - tp, fn = target masks - tp (`get_metrics` lines 52-54). [s1] [s2]
- Formulas as text: Precision = TP / (TP + FP); Recall = TP / (TP + FN); F1 = 2 TP / (2 TP + FP + FN) (formulas as coded in `get_metrics` and `evaluate_article_segmentation`; the paper names the three scores without formulas). [s2] [s1]
- Companion score mIoU: the mean mask IoU over the matched pairs only (Sec. 7.1, p. 13). [s1]
- Scale: printed in percent in the paper (Table 2, p. 15). [s1]

## Reference implementation
- Repository: https://gitlab.teklia.com/adr/newspaper/evaluation, MIT License, command `newspaper-eval article`. [s2]
- `newspaper_eval/utils.py::_to_article_or_section_masks`: one binary mask per article id; every zone's rectangle (x, y, width, height) is filled into the mask of its article; zones with id -1 are ignored; the number of masks is the highest id + 1. [s2]
- Masks are rasterised at reduced size: default `mask_height=250`, with width scaled by the same factor ("a lower value will speed up computation"). [s2]
- `newspaper_eval/matching.py::hungarian_matching`: `scipy.optimize.linear_sum_assignment` on the cost matrix 1 - IoU, then pairs with IoU >= `iou_threshold` are kept; default `iou_threshold=0.5`. [s2]
- `newspaper_eval/article_separation/miou.py::get_metrics`: matching is done per page; TP, FP, FN and the list of matched IoUs are accumulated over all pages, and precision, recall, F1 and mIoU are computed once from the totals (micro-average over the dataset). [s2]
- The same function is run at two levels, `Level.ARTICLE` and `Level.SECTION`; the command prints one row per level with precision, recall, F1, mIoU, predicted count and target count. [s2]

## Known pitfalls
- The mask is a union of block rectangles, so the score depends on block detection as well as on grouping: a system with coarser or missing blocks gets different article masks even if its grouping is right (Sec. 7.1, p. 13; mask construction in `utils.py`). [s1] [s2]
- mIoU is averaged over matched pairs only, so it does not penalise missed or spurious articles: in Table 2 Arcanum has mIOU 82.37 % with F1 59.42 %, while Tiramisu has mIOU 77.83 % with F1 70.69 % (Table 2, p. 15). [s1]
- Masks are compared at 250 pixels of height by default, so small articles are represented by few pixels; the paper does not state the mask size used for its numbers. [s2] [s1]
- The paper says a match must "exceed" the threshold; the code keeps pairs with IoU greater than or equal to it. [s1] [s2]
- The paper prints F1 and mIOU only (no precision or recall) and only at article level; section-level F1 is produced by the tool but not reported (Table 2, p. 15). [s1] [s2]
- Table 2's caption reads "at AS@0.5"; no other threshold is reported (Table 2, p. 15). [s1]
- The repository's commit used for the paper's numbers is not stated in the paper; the code facts above are for commit 3016ea1 only. [s1] [s2]

## Which datasets use it
- `dataset/finlam-la-liberte` in `paper/arxiv-2607.15082` (Table 2, p. 15). [s1]

## Row convention in this knowledge base
- Rows use `metric/article-separation-f1` for the F1 at AS@0.5; the mIoU values of Table 2 are in the paper and method cards only; the F1 rows are r-0110 and r-0116 of `results/results.csv` (merged from `results/inbox/L-000023.csv`). [s1]
