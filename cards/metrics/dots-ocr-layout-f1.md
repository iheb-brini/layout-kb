---
id: metric/dots-ocr-layout-f1
type: metric
title: "Layout detection F1 with two-stage matching (dots.ocr paper)"
aliases: ["Layout Detection Metric (dots.ocr)", "Detection (F1)", "confidence-free layout F1"]
blocks: [B6, B1]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2512.02498v4            # s1
    where: "Supplementary Sec. 8 Layout Detection Metric, paragraphs 'Core Idea', 'Category-Aware and Category-Agnostic Modes', 'Two-Stage Matching Process', 'Final Calculation', pp. 12-13"
  - url: https://arxiv.org/abs/2512.02498v4            # s2
    where: "Supplementary Sec. 8, Algorithm 1 (lines 1-31), p. 13"
  - url: https://arxiv.org/abs/2512.02498v4            # s3
    where: "Sec. 5.1, paragraph 'Evaluation Metric', p. 7"
  - url: https://arxiv.org/abs/2512.02498v4            # s4
    where: "Table 3, p. 7; Table 4 and Table 5, p. 8 (column 'Detection (F1)')"
  - url: https://github.com/studio-dots-ai/dots.ocr     # s5
    where: "File tree at commit 36d7248: tools/ contains download_model.py, elo_score_prompt.py, eval_omnidocbench.md only; read 2026-11-28"
  - url: https://huggingface.co/dots-studio/dots.ocr    # s6
    where: "Model page README.md, 'Benchmark Results' section 2, 'Layout Detection' table and its note; read 2026-11-28"
links:
  - paper/arxiv-2512.02498
  - method/dots-ocr
  - dataset/omnidocbench
  - dataset/dots-ocr-bench
  - metric/coco-map
  - metric/layout-f1-iou-50-95
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- A confidence-free F1 score for layout detection, introduced in the dots.ocr paper to evaluate autoregressive (generative) layout output. [s1] [s3]
- Motivation given: standard mAP needs per-box confidence scores, which autoregressive models do not natively produce, and mAP is sensitive to annotation inconsistencies. [s3]
- Inputs: predicted boxes P, ground-truth boxes G, IoU threshold τ. Outputs: Precision, Recall, F1. [s2]
- Stage 1 (one-to-one): optimal bipartite matching between P and G with the Hungarian algorithm on an IoU-based cost matrix; each matched pair with IoU ≥ τ is a true positive (count TP1) and both boxes are removed. [s1] [s2]
- Stage 2 (after clustering): the unmatched predictions P' and the unmatched ground truths G' are each clustered into merged boxes P_merged and G_merged; a second optimal bipartite matching is run on the merged sets; each pair with IoU ≥ τ is a true positive (count TP2). [s1] [s2]
- Clustering: spatially adjacent boxes are grouped by geometric heuristics, "e.g., high vertical overlap and small horizontal gap for line merging, followed by high horizontal overlap and small vertical gap for paragraph merging". [s1]
- Counts: TP = TP1 + TP2; FP = number of merged predicted boxes left unmatched; FN = number of merged ground-truth boxes left unmatched. [s2]
- Formulas: Precision = TP / (TP + FP); Recall = TP / (TP + FN); F1 = 2 × Precision × Recall / (Precision + Recall). [s2]
- Category-aware mode: matching and clustering are done within each category; TP, FP and FN are counted per category "and then aggregated". [s1]
- Category-agnostic mode: categories are ignored and all boxes are treated as one group. [s1]
- Intended effect: a model that predicts, for example, three separate lines for a paragraph annotated as one block is rewarded instead of penalised. [s1]

## Reference implementation
- None found. The paper gives no link to code for this metric. [s1]
- The official repository at commit 36d7248 has no layout F1 script; `tools/` holds only `download_model.py`, `elo_score_prompt.py` and `eval_omnidocbench.md`. [s5]

## Known pitfalls
- The IoU threshold is given only as an example ("a predefined threshold (e.g., 0.5)"); the value behind the reported numbers is not fixed in the text. [s1]
- The paper does not say whether the reported "Detection (F1)" values use the category-aware or the category-agnostic mode. [s3] [s4]
- The clustering heuristics have no stated thresholds for "high overlap" and "small gap", so the metric cannot be re-implemented exactly from the paper. [s1]
- How per-category counts are "aggregated" in category-aware mode (summed counts or averaged scores) is not specified. [s1]
- Stage 1 counts true positives per box, while stage 2 counts true positives per merged pair and takes FP and FN as the numbers of unmatched merged boxes (Algorithm 1, lines 25-27); an unmatched cluster therefore counts once however many original boxes it contains. [s2]
- It is presented as a replacement for mAP, not as an equivalent: it uses no confidence scores, and the paper reports no mAP alongside it. [s3] [s4]
- The official model page reports "F1@IoU=.50:.05:.95" and "F1@IoU=.50" for layout detection on dots.ocr-bench but does not define the matching procedure; whether it is this metric is not stated. [s6]

## Which datasets use it
- OmniDocBench, in the ablation tables of the dots.ocr paper (Tables 3, 4 and 5); Sec. 5.1 states the ablation models are evaluated on OmniDocBench with this metric for layout detection. [s3] [s4]
- Reported values for the full dots.ocr model: 0.849 (Table 5); row r-0061 in `results/results.csv`. [s4]
