---
id: paper/arxiv-1502.05082
type: paper
title: "What makes for effective detection proposals?"
aliases: ["Hosang et al. 2015", "Hosang et al. TPAMI 2016", "What makes for effective detection proposals"]
blocks: [B1]
status: found
scope: unsure
sources:
  - url: https://arxiv.org/abs/1502.05082v3
    where: "s1: arXiv PDF v3 (1 Aug 2015, 16 pages, 'TPAMI final version'), local copy data/papers/arxiv-1502.05082.pdf (sha256 1dbcc738...849a4), read in full 2026-12-19: Abstract p. 1; Sec. 1 p. 1-2; Sec. 2 and Table 1 p. 2-4; Sec. 3 p. 4-6; Sec. 4 with Fig. 6-10 p. 6-10; Sec. 5 with Tables 2-5 and Fig. 11-15 p. 10-14; Sec. 6 p. 14-15; Appendix A p. 15-16"
  - url: https://export.arxiv.org/api/query?id_list=1502.05082
    where: "s2: arXiv API record, queried 2026-12-19: authors Jan Hosang, Rodrigo Benenson, Piotr Dollar, Bernt Schiele; published 2015-02-17; updated 2015-08-01 (v3); primary category cs.CV; DOI 10.1109/TPAMI.2015.2465908; comment 'TPAMI final version, duplicate proposals removed in experiments'"
  - url: https://cocodataset.org/#detection-eval
    where: "s3: official COCO 'Detection Evaluation' page (content https://cocodataset.org/dataset/detection-eval.htm, fetched 2026-12-19, sha256 2e434ed6...ab579), Sec. 2 'Metrics', note on AR with the link 'proposal evaluation' to http://arxiv.org/abs/1502.05082"
links:
  - metric/coco-ar
  - metric/recall
  - paper/arxiv-1405.0312
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Compares 12 detection-proposal methods and 4 baselines on repeatability, ground-truth recall on PASCAL VOC 2007, ImageNet 2013 and MS COCO 2014, and their effect on DPM (LM-LLDA), R-CNN and Fast R-CNN detection (Abstract p. 1; Sec. 1 p. 1-2). [s1]
- Introduces the average recall (AR): recall averaged over IoU 0.5 to 1 for a fixed number of proposals (Sec. 4.1 p. 8; Sec. 4.2 p. 9). [s1]
- Finds that AR correlates with detection mAP better than recall at IoU 0.5 (Sec. 5.4, Fig. 13, p. 12-13). [s1]
- Recommends AR as the primary metric for evaluating proposals (Sec. 6 p. 15). [s1]
- Published in TPAMI (DOI 10.1109/TPAMI.2015.2465908); an earlier version appeared at BMVC 2014 as "How good are detection proposals, really?" (ref. [17], p. 2). [s1] [s2]

## Task(s) addressed
- Class-agnostic bounding-box detection proposals for natural-image object detection; not documents (Sec. 1 p. 2). [s1]
- For this knowledge base it matters only as the origin of AR. The COCO evaluation page links this paper as the source of its AR metric. COCO AR is used for layout and table detection (B1, B5). [s3]
- Scope set to `unsure` for the curator. The proposal methods and natural-image results are out of scope (HANDOVER section 2); the metric is in scope. [s1] [s3]

## Method
- No layout method. The paper is an evaluation study; no method card was created. [s1]
- Proposal recall uses a one-to-one matching between proposals and annotations, so one proposal cannot cover two objects (Sec. 4.1 p. 8). [s1]
- AR = 2 * integral from 0.5 to 1 of recall(o) do = (2/n) * sum over i of max(IoU(gt_i) - 0.5, 0) (Appendix A, p. 15). [s1]
- This equals the average best overlap (ABO) truncated at 0.5 IoU. ABO usually lets one proposal match several annotations; the paper uses greedy bipartite matching instead (Appendix A, p. 15). [s1]
- Repeatability is a separate measure: the area under the recall-versus-IoU curve from 0 to 1, between proposals on an image and on a perturbed copy (Sec. 3.1 and footnote 3, p. 5). [s1]
- Defined in `metric/coco-ar`, with the differences between this AR and COCO AR. [s1] [s3]

## Datasets used
- PASCAL VOC 2007 test, ~5,000 images, 20 categories, all boxes including "difficult" (Sec. 4.1 p. 8). [s1]
- ImageNet 2013 validation, ~20,000 images, 200 categories (Sec. 4.1 p. 8). [s1]
- MS COCO 2014 validation, 80 categories, crowd annotations excluded (Sec. 4.1 p. 8). [s1]
- No dataset cards created: natural-image datasets are out of scope (HANDOVER section 2). [s1]

## Reported results
- All numbers are natural-image proposal and detection results (Fig. 6-15, Tables 2-5). None were copied to `results/inbox/`, because they are out of scope. [s1]
- The metric-relevant findings are on `metric/coco-ar`: correlation of AR with mAP of 0.928 (LM-LLDA with box regression), 0.978 (R-CNN without box regression), 0.961 and 0.877 (Fast R-CNN without and with box regression), PASCAL VOC 2007, 1,000 proposals (Sec. 5.4 p. 12; Fig. 13 panels a-d, p. 13). [s1]
- Restricting AR to IoU 0.5-0.7 raises the correlation for Fast R-CNN with box regression to 0.949 (Sec. 5.4, p. 13). [s1]

## Code and weights
- The paper says all evaluation scripts and proposal boxes are public, via the project page http://goo.gl/uMhkAs (Sec. 1 and footnote 1, p. 2); the link was not followed. [s1]
- No model weights; the paper releases evaluation data only. [s1]

## Limitations stated by authors
- The analysis covers only the case where every method produces the same number of proposals. With more proposals AR rises while detector performance saturates (Sec. 5.4, p. 13). [s1]
- AR does not perfectly predict detection performance, even though the relation is close to linear (Sec. 5.4, p. 13). [s1]
- For detectors that correct localisation (Fast R-CNN with box regression), a narrower IoU range predicts mAP better (Sec. 5.4 p. 13; Sec. 6 p. 15). [s1]
- Video proposal methods are out of the paper's scope; only methods with public code were evaluated (Sec. 1 p. 2; Sec. 2 p. 2). [s1]

## Leads raised
- None. The paper's subject (natural-image proposals) is out of scope; the COCO API `check_code` lead was already proposed by L-000153. [s1]

## Open questions

- Curator L-000456 (2026-12-19): the Fig. 13 correlations were attached to the wrong detectors (LM-LLDA and Fast R-CNN without box regression swapped). Checked on a render of p. 13 and corrected here and on `metric/coco-ar`. The rest of this card was not verified in this run.
