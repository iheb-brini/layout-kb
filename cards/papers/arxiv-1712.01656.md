---
id: paper/arxiv-1712.01656
type: paper
title: "Open Evaluation Tool for Layout Analysis of Document Images"
aliases: ["DIVA Layout Analysis Evaluator paper", "Alberti et al. 2017 (ICDAR-OST)", "DIVA-eval"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/1712.01656v1
    where: "s1. arXiv v1 (23 Nov 2017), PDF https://arxiv.org/pdf/1712.01656v1, 5 PDF pages, read in full. Page numbers are PDF pages: p.1 abstract, Sec. I, Fig. 1; p.2 Sec. II, III, IV intro, footnotes 3-9; p.3 Eq. (1)-(9), Sec. IV-A to IV-F; p.4 Sec. IV-F end, IV-G, IV-H, Sec. V, Fig. 2-3; p.5 Sec. VI, acknowledgment, references"
  - url: https://export.arxiv.org/api/query?search_query=ti:Open+AND+ti:Evaluation+AND+ti:Layout+AND+ti:Tool&max_results=5
    where: "s2. arXiv API record 1712.01656v1: title, four authors (Michele Alberti, Manuel Bouillon, Rolf Ingold, Marcus Liwicki), published 2017-11-23, comment 'The 14th IAPR International Conference on Document Analysis and Recognition (ICDAR), HIP: 4th International Workshop on Historical Document Imaging and Processing, Kyoto, Japan, 2017', journal_ref 'ICDAR-OST 2017', doi 10.1109/ICDAR.2017.311. Fetched 2026-12-19"
  - url: https://api.crossref.org/works/10.1109/ICDAR.2017.311
    where: "s3. Crossref record: same title, container '2017 14th IAPR International Conference on Document Analysis and Recognition (ICDAR)', pages 43-47, published 2017-11. Fetched 2026-12-19"
  - url: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator
    where: "s4. Repository (paper footnote 5 URL github.com/DIVA-DIA/LayoutAnalysisEvaluator redirects here with HTTP 301). GitHub API: licence LGPL-3.0, Java, 23 stars, last commit 87a11ede on 2019-05-17; README lines 4-6 list the ICDAR 2017 and ICDAR 2019 HDRC Chinese competitions. Fetched 2026-12-19"
links: [metric/diva-layout-mean-iu, metric/frequency-weighted-iou, dataset/diva-hisdb, code/diva-dia-diva-layout-analysis-evaluator, paper/doi-10-1109-icfhr-2016-0093]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)

- Presents a free, open-source tool that evaluates layout analysis of document images at pixel level, as a standalone Java application and as a RESTful web service on DIVAServices (Abstract p.1) [s1]
- Supports single-label and multi-label pixel ground truth and outputs exact match, Hamming score, and per-class, macro- and micro-averaged precision, recall, F1 and Jaccard index (IU) (Sec. IV p.2-3) [s1]
- Recommends the Jaccard index (IU) if one number must be used (Sec. IV-F p.4; Sec. VI p.5) [s1]
- Used for the ICDAR 2017 competition on Layout Analysis for Challenging Medieval Manuscripts (Abstract p.1) [s1]
- Authors Michele Alberti, Manuel Bouillon, Rolf Ingold, Marcus Liwicki (University of Fribourg); ICDAR 2017 (HIP / ICDAR-OST workshop), pp. 43-47, DOI 10.1109/ICDAR.2017.311 (title block p.1) [s1] [s2] [s3]

## Task(s) addressed

- Evaluation of pixel-level page segmentation / layout analysis, tested on historical documents but meant for any pixel-level classification (Sec. I p.1) [s1]
- Blocks: B3 (historical pages, DIVA-HisDB) and B7 (historical/handwritten domain layouts) [s1]

## Method

- Metric definitions are carded in `metric/diva-layout-mean-iu` (Mean IU, Eq. 1 and 9) [s1]
- Macro average ψ^M = (1/|C|) Σ_c ψ_c (Eq. 1); micro average ψ^µ = Σ_c ψ_c · f_c with f_c = pixels whose GT set contains c over the total number of GT labels (Eq. 2-3) (p.3) [s1]
- Exact match EM = |{p : L'_p = L_p}| / N (Eq. 4); Hamming score H = 1 − (1/(n·|C|)) Σ |L'_i ⊕ L_i| (Eq. 5) (p.3) [s1]
- Precision P_c = TP_c/(TP_c+FP_c) (Eq. 6); recall R_c = TP_c/(TP_c+FN_c) (Eq. 7); F1_c = 2TP_c/(2TP_c+FP_c+FN_c) (Eq. 8); IU_c = TP_c/(TP_c+FP_c+FN_c) (Eq. 9) (p.3) [s1]
- Accuracy (TP_c+TN_c)/n (Eq. 10) is omitted from the tool because it is biased towards the majority class and TN (Sec. IV-G p.4) [s1]
- Number of output values: 2 + (|Ψ|−2)·(|C|+2) = 4·|C| + 10 (footnote 15 p.4) [s1]
- Multi-label: one 2×2 contingency table per class, since a full multi-label confusion matrix would have 2^{2n} entries (Sec. V p.4) [s1]
- Visualisation colours each pixel: black correct background, red background predicted as foreground, light blue foreground predicted as background, green fully correct foreground, yellow foreground of the wrong class (Fig. 1 caption p.1; Sec. IV-H p.4) [s1]
- Jar inputs: GT image encoded as in DIVA-HisDB, prediction image with the same encoding, optional CSV output file and visualisation directory (Sec. III p.2) [s1]

## Datasets used

- `dataset/diva-hisdb`: GT encoding of the competition database; example images from CB55 (Sec. III p.2; Fig. 1 p.1; Sec. V p.4) [s1]
- No split is evaluated; the paper contains no experiments (pp.1-5) [s1]

## Reported results

- None: the paper reports no numeric scores, so no rows were written to results/inbox (pp.1-5) [s1]

## Code and weights

- Code: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator (LGPL-3.0, Java, last commit 2019-05-17); the paper states LGPL v3 (footnotes 5-6 p.2) [s1] [s4]
- Web service: DIVAServices, http://divaservices.unifr.ch/api/v2/ (footnote 8 p.2; reachability not checked) [s1]
- Weights: not applicable (evaluation tool) [s1]

## Limitations stated by authors

- Inputs are pixel-label images only; PAGE XML polygon input is planned future work (Sec. VI p.5) [s1]
- The authors advise against reducing performance to a single score (Sec. IV p.2; Sec. IV-F p.4) [s1]

## Leads raised

- None new: `check_code` for the evaluator is already proposed in leads/inbox/L-000150-3.json, and the ICDAR 2017 competition paper [2] in leads/inbox/L-000028-3.json (Sec. III p.2; ref. [2] p.5) [s1]
