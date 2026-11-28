---
id: metric/matched-line-coverage
type: metric
title: "Matched-line coverage"
aliases: ["Cov.", "coverage", "matched-line coverage", "gt_coverage"]
blocks: [B4, B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2606.04166v1            # s1
    where: "Sec. 4.2 'Evaluation Metrics', p. 11 (last paragraph); Sec. 4.1, p. 11 (sentence 'Since Orli generates line geometry and order jointly ...')"
  - url: https://arxiv.org/abs/2606.04166v1            # s2
    where: "Sec. 5.2, pp. 12-13; Table 3, p. 13"
  - url: https://arxiv.org/abs/2606.04166v1            # s3
    where: "Sec. 5.3, pp. 13-14; Table 4, p. 14"
  - url: https://arxiv.org/abs/2606.04166v1            # s4
    where: "Table 2, p. 12"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/metrics.py   # s5
    where: "orli/metrics.py at commit f495aee: match_baselines lines 122-154; compute_ordering_metrics lines 198-244; evaluate_page lines 285-334; aggregate_metrics lines 337-391 (gt_coverage lines 372-376, pred_coverage lines 374-377)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/orli/configs.py   # s6
    where: "orli/configs.py at commit f495aee: OrliSegmentationTestConfig lines 123-131 (tolerance 10.0, match_threshold 0.5)"
  - url: https://github.com/mittagessen/orli/blob/f495aeede391640aedab9ab552ac0099d6e25a6c/README.md   # s7
    where: "README.md at commit f495aee: sections 'Scores' (column 'Cov.') and 'Evaluation'"
links: [paper/arxiv-2606.04166, method/orli, metric/spearman-footrule, metric/kendall-tau, metric/cbad-f-value, dataset/cbad-2019, dataset/ohg, dataset/fcr, dataset/read-abp, dataset/orli-composite-corpus, code/mittagessen-orli]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Definition

- Matched-line coverage is "the fraction of ground-truth lines that could be paired with a predicted line before the ordering metric was computed". [s1]
- It is reported next to reading-order scores when a model predicts line geometry and order jointly, because normalised Spearman footrule and Kendall's tau are then computed on matched line instances only. [s1]
- Formula as text: coverage = (number of ground-truth lines matched to a predicted line) / (number of ground-truth lines); range 0 to 1, higher is better. [s1]
- The paper does not state the matching rule or the threshold that makes a pair count as matched. [s1]
- It appears as column "Cov." in Tables 2, 3 and 4 of `paper/arxiv-2606.04166`. [s4] [s2] [s3]

## Reference implementation

- Repository https://github.com/mittagessen/orli, file `orli/metrics.py`, run through `orli test --load model.safetensors test.arrow`. [s5] [s7]
- Matching (`match_baselines`): a symmetric score is computed for every predicted/ground-truth pair of resampled polylines, and one-to-one pairs are chosen with `scipy.optimize.linear_sum_assignment`. [s5]
- A pair counts as matched for ordering when its score is at least `match_threshold` (default 0.5) (`compute_ordering_metrics`). [s5] [s6]
- Per page, `gt_coverage` = `num_matched_for_ordering` / `num_gt`; the dataset value is the mean over pages that have at least one ground-truth line (`aggregate_metrics`). [s5]
- The same function also returns `pred_coverage` = matched lines / predicted lines; the paper does not report it. [s5] [s1]
- The pair score depends on a pixel tolerance (`--tolerance`, default 10.0); the values used for the paper's numbers are not stated. [s6] [s1]

## Known pitfalls

- Ordering scores of two models are "not directly comparable" when their coverage differs substantially, because each is computed on its own matched subset. [s2]
- Order-only baselines that sort existing ground-truth line instances (TBLR, FDTD quoted from Quirós and Vidal 2022) have no coverage value; the author says their ordering scores "should be read together with Orli's coverage rather than as direct end-to-end comparisons". [s3]
- The author treats the bias as negligible when coverage exceeds 0.99 (OHG and FCR, high-resolution base model). [s3]
- Coverage counts only ground-truth lines; extra predicted lines do not lower it (they lower precision). [s1] [s5]
- In the reference implementation, pages with fewer than two matched lines give no ordering value and are skipped in the footrule and Kendall tau averages, but still count in the coverage average. [s5]
- The definition is tied to this paper and its code; no other paper using it has been read for this card. [s1]

## Which datasets use it

- In `paper/arxiv-2606.04166`: held-out test split of the composite corpus (Table 2), cBAD 2019 test set (Table 3), OHG, FCR and ABP (Table 4). [s4] [s2] [s3]
- Example values, high-resolution base model: cBAD 2019 0.9406, OHG 0.9993, FCR 0.9905, ABP 0.8071. [s2] [s3]
