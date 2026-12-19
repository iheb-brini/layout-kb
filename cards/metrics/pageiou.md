---
id: metric/pageiou
type: metric
title: PageIoU
aliases: ["Page IoU", "Precision@PageIoU", "Recall@PageIoU", "F1-score@PageIoU"]
blocks: [B6, B1]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s1 — Sec. 4.2.1 'PageIoU: A New Metric for Layout Quality', pp. 14-15 (definition and formula); Fig. 4, p. 15"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s2 — Sec. 5.2.1, pp. 22-23; Table 9, p. 22"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s3 — Sec. 4.3 and Fig. 7, pp. 17-18"
  - url: https://arxiv.org/pdf/2410.21169v5
    where: "s4 — survey paper/arxiv-2410.21169, Appendix I.1, Eq. (3), p. 36 (added 2026-12-19, scout L-000001)"
links:
  - paper/arxiv-2410.21169
  - paper/arxiv-2509.22186
  - method/mineru2-5
  - dataset/omnidocbench
  - dataset/d4la
  - dataset/doclaynet
  - metric/coco-map
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- PageIoU is a page-level coverage metric introduced in `paper/arxiv-2509.22186` to measure spatial consistency between a predicted layout and the ground truth without matching individual boxes. [s1]
- Inputs: predicted boxes P = {bbox_i, i = 1..n} and ground-truth boxes G = {bbox_j, j = 1..m} on one page. [s1]
- Coverage map: for every pixel p in M, the non-background region of the page, G_cover(p) = number of ground-truth boxes that contain p; P_cover(p) is defined the same way from the predicted boxes. [s1]
- Formula as text: PageIoU(P, G) = sum over p in M of min(P_cover(p), G_cover(p)) / sum over p in M of max(P_cover(p), G_cover(p)). [s1]
- The paper writes the same quantity as |P_cover ∩ G_cover| / |P_cover ∪ G_cover|, where intersection and union are the pixel-wise minimum and maximum of the coverage counts and |.| sums over pixels. [s1]
- Range as used in the paper's example: 0.78 for a coarse paragraph-level prediction and 0.97 for a line-level prediction that visually fits better (Fig. 4). [s1]
- Motivation given: IoU-threshold metrics such as mAP penalise a prediction whose granularity differs from the annotation (Fig. 4: Recall@IoU0.5 of 1.0 for the coarse case and 0.6 for the finer one). [s1]

## Reference implementation

- None is cited: the paper gives no repository, file or function for PageIoU. [s1] [s2]

## Derived scores used in the paper

- Table 9 reports Precision@PageIoU, Recall@PageIoU and F1-score@PageIoU per broad category (Textual, Image, Table, Equation, Page Margins) and for "Full Page", printed on a 0-100 scale. [s2]
- The "Full Page" score assesses spatial overlap "without considering category labels". [s2]
- For the comparison all labels of every model and dataset are mapped to the five broad categories. [s2]
- In `results/results.csv` (r-0010 to r-0018) rows from this paper use `metric/pageiou` with `score=` (precision, recall or f1) and `category=` written in `conditions`. [s2]

## Known pitfalls

- The paper defines PageIoU itself but not how precision, recall and F1 "@PageIoU" are obtained from it (no formula, threshold or page-aggregation rule). [s1] [s2]
- In Table 9 some F1 cells are higher than both the P and the R cell of the same row and category (MinerU2.5, OmniDocBench, Table: P 96.0, R 98.1, F1 98.4), so F1 is not the harmonic mean of the printed P and R. [s2]
- How the non-background region M is obtained from a page image is not stated. [s1]
- The label mapping to the five broad categories is not listed, so per-category numbers cannot be recomputed from the paper alone. [s2]
- By its definition the metric compares pixel coverage counts only: the formula contains no class term (the Full Page score ignores labels), no reading-order term and no one-to-one matching of predicted to annotated regions. [s1] [s2]
- The paper reports no mAP for the models in Table 9, so this source gives no way to relate PageIoU scores to COCO mAP. [s1] [s2]

## Which datasets use it

- In `paper/arxiv-2509.22186`: OmniDocBench (layout annotations), D4LA test set, DocLayNet validation set, all zero-shot (Table 9). [s2]
- Also used inside the same paper's data engine: pairwise PageIoU between several stochastic inference runs flags hard layout pages (IMIC). [s3]

## Note added 2026-12-19 (scout, L-000001)

- Source s4: https://arxiv.org/pdf/2410.21169v5, `paper/arxiv-2410.21169`, Appendix I.1, Eq. (3), p. 36 (survey, secondary). [s4]
- The survey gives the same formula (sum of pixel-wise min over sum of pixel-wise max of the coverage counts over the non-background region M) and credits it to MinerU2.5 (appendix ref. [54]). [s4]
- It presents Page-IoU as a fix for fixed-IoU-threshold metrics when annotation granularity differs from reasonable predictions. [s4]
