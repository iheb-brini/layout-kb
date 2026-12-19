---
id: paper/arxiv-1405.0312
type: paper
title: "Microsoft COCO: Common Objects in Context"
aliases: ["MS COCO", "COCO", "Lin et al. 2014"]
blocks: [B1]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/1405.0312v3
    where: "s1: arXiv PDF v3 (21 Feb 2015, 15 pages, read in full 2026-12-19): Abstract p. 1; Sec. 1 p. 1-2; Sec. 3.1 p. 3-4; Sec. 4.3 p. 5-6; Sec. 5 p. 6; Sec. 6 p. 6-7; Sec. 7 p. 8-9 with footnote 1 p. 8 and Table 1 p. 9; Sec. 8 p. 10 with footnote 2; Appendix II and Table 2 p. 11-14"
  - url: https://export.arxiv.org/api/query?id_list=1405.0312
    where: "s2: arXiv API record, queried 2026-12-19: 10 authors, first Tsung-Yi Lin, last Piotr Dollar; published 2014-05-01; updated 2015-02-21 (v3); primary category cs.CV"
  - url: https://cocodataset.org/#detection-eval
    where: "s3: official COCO 'Detection Evaluation' page (served from https://cocodataset.org/dataset/detection-eval.htm, fetched 2026-12-19), Sec. 2 'Metrics' and Sec. 3 'Evaluation Code'"
  - url: https://github.com/cocodataset/cocoapi/tree/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9
    where: "s4: official COCO API repository, master head 8c9bcc3c; license.txt (BSD-style text, 'Copyright (c) 2014, Piotr Dollar and Tsung-Yi Lin'); GitHub API (2026-12-19) reports licence 'Other' (NOASSERTION), last push 2024-04-17"
links:
  - metric/coco-ap50
  - metric/coco-map
  - metric/coco-ap75
  - metric/coco-ar
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces MS COCO, a dataset of everyday scenes with per-instance segmentation masks: 91 object categories, 2.5 million labelled instances, 328,000 images (Abstract p. 1; Sec. 1 p. 2). [s1]
- Describes the crowdsourced annotation pipeline: category labelling, instance spotting, instance segmentation, then segmentation verification (Sec. 4, Fig. 3, p. 4-6). [s1]
- Compares dataset statistics with ImageNet, PASCAL VOC 2012 and SUN (Sec. 5, Fig. 5, p. 6-7). [s1]
- Gives DPM baselines for box detection and for segmentation from detections (Sec. 7, Table 1, Fig. 9, p. 8-10). [s1]
- The paper does not define the COCO metrics: "A full discussion of evaluation metrics will be added once the evaluation server is complete" (Sec. 6, p. 7). The metrics are defined on the official evaluation page and in the COCO API code. [s1] [s3] [s4]

## Task(s) addressed
- Natural-image object detection and instance segmentation, not documents (Sec. 1 p. 1-2). [s1]
- It matters for this knowledge base for two reasons. The COCO annotation format and its evaluation code, the COCO API, are the de facto standard for layout detection (B1); `metric/coco-map` and `metric/coco-ap50` are defined by them. [s3] [s4]
- Scope set to `unsure` for the curator: the paper is out of scope (section 2), but its format and metric are in scope. [s3]

## Method
- No layout method. The paper's detector is DPM release 5 (DPMv5-P trained on PASCAL VOC 2012, DPMv5-C trained on COCO), used as a baseline only (Sec. 7 p. 8-9). [s1]
- A detection counts as correct when the IoU between the predicted and ground-truth box is at least 0.5, "the standard requirement" (Sec. 7 p. 9). [s1]
- For the purpose of evaluation, regions marked as crowds are ignored and do not affect a detector's score (Sec. 4.3 p. 6). [s1]

## Datasets used
- MS COCO itself. The 2014 release has 82,783 train, 40,504 val and 40,775 test images; the cumulative 2015 release is planned at 165,482 train, 81,208 val and 81,434 test images (Sec. 6 p. 6). [s1]
- The 2014 release covers 80 of the 91 categories; 11 categories have no segmentations (Sec. 6 p. 7; Table 2 p. 14). [s1]
- PASCAL VOC 2012, for the cross-dataset DPM comparison (Sec. 7, Table 1, p. 9). [s1]
- The Table 1 experiments use a 55,000-image subset taken before the final train/val/test split (Sec. 7 and footnote 1, p. 8). [s1]
- No `dataset/coco` card was created: natural images are out of scope for this knowledge base (HANDOVER section 2). [s1]

## Reported results
- Table 1 (p. 9) gives per-class DPM AP on PASCAL VOC 2012 and MS COCO. These numbers are natural-image baselines and were not copied to `results/inbox/` (out of scope). [s1]
- Rows in this repository that use the COCO metric family are listed in `cards/metrics/coco-ap50.md` and `cards/metrics/coco-map.md`. [s3]

## Code and weights
- The paper points to the project website http://mscoco.org/ (Sec. 8, footnote 2, p. 10). [s1]
- Evaluation code: COCO API, `cocoeval.py` (Python) and `CocoEval.m` (Matlab), named on the official evaluation page. [s3] [s4]
- Repository licence text is BSD-style; the GitHub API reports it as "Other" (NOASSERTION). [s4]
- No model weights are released with the paper. [s1]

## Limitations stated by authors
- Only "thing" categories are labelled, not "stuff" (Sec. 3.1 p. 3; Sec. 8 p. 10). [s1]
- Segmentation was not collected for 11 categories in the 2014 release (too many instances, ambiguous, confusable, or too few instances) (Sec. 6 p. 7). [s1]
- Above 10-15 instances of a category in an image, the rest are labelled as one "crowd" region (Sec. 4.3 p. 6). [s1]
- The Table 1 experiments are preliminary and were run before the final dataset split (footnote 1, p. 8). [s1]

## Leads raised
- L-000153-1: `read_paper` for the PASCAL VOC challenge paper (Everingham et al., IJCV 2010, ref. [2] of this paper), the origin of the IoU 0.5 AP convention. [s1]
- L-000153-2: `check_code` for `code/cocodataset-cocoapi`, the reference implementation of `metric/coco-map` and `metric/coco-ap50`. [s4]

## Curator note (L-000209, 2026-12-19)

- Scope set to `in` by the curator: the paper is kept only as the origin of the COCO annotation format and the COCO metric family, both named in HANDOVER section 2. Its natural-image content stays out of scope: no `dataset/coco` card and no result rows [s3] [s4]

## Note (L-000195, scout, 2026-12-19)

- The paper does not define AP75 either: no IoU threshold of 0.75 appears in the text, and metrics are deferred to the evaluation server (Sec. 6, p. 7). [s1]
- AP75 ("AP at IoU=.75 (strict metric)") is defined on the official evaluation page and computed as `stats[2]` by `cocoeval.py`; see `cards/metrics/coco-ap75.md`. [s3] [s4]

## Note (L-000196, scout, 2026-12-19)

- The paper does not define AR (average recall) either; metrics are deferred to the evaluation server (Sec. 6, p. 7). [s1]
- AR is defined on the official evaluation page, which credits proposal evaluation (arXiv 1502.05082), and is computed as `stats[6]`-`stats[11]` by `cocoeval.py`; see `cards/metrics/coco-ar.md` and `cards/papers/arxiv-1502.05082.md`. [s3] [s4]
