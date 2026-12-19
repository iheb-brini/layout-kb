---
id: metric/coco-ar
type: metric
title: "COCO AR (average recall, AR@[IoU=.50:.95])"
aliases: ["AR", "mAR", "AR@100", "AR^max=100", "AR@1", "AR@10", "average recall", "Average Recall (AR) @[ IoU=0.50:0.95 | area=all | maxDets=100 ]"]
blocks: [B1, B2, B5]
status: found
scope: in
sources:
  - url: https://cocodataset.org/#detection-eval
    where: "s1: official COCO 'Detection Evaluation' page (content served from https://cocodataset.org/dataset/detection-eval.htm, fetched 2026-12-19, HTTP 200, sha256 2e434ed6...ab579): Sec. 2 'Metrics' (block 'Average Recall (AR)' and 'AR Across Scales', and the numbered notes below the list); Sec. 3 'Evaluation Code' (params list; eval struct field 'recall')"
  - url: https://github.com/cocodataset/cocoapi/blob/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9/PythonAPI/pycocotools/cocoeval.py
    where: "s2: official reference implementation, cocoapi master head 8c9bcc3c (raw file fetched 2026-12-19, sha256 e514af40...10534, read as text, not run): header comment L25-28 and L51-52; computeIoU L175-176; evaluateImg L235-313 (top-maxDet cut L259-260, matching L273-296, crowd and area ignore L250-254 and L297-299); accumulate L315-420 (recall array L335, top-maxDet per image L362, npig L372-374, tps L375, rc and recall L384-392); _summarize L427-457 (recall branch L445-451, mean over entries > -1 L452-455); _summarizeDets L466-471 (stats[6]-stats[11]); Params.setDetParams L506-510"
  - url: https://arxiv.org/abs/1502.05082v3
    where: "s3: Hosang, Benenson, Dollar, Schiele, 'What makes for effective detection proposals?', arXiv v3 (1 Aug 2015, TPAMI final version), local copy data/papers/arxiv-1502.05082.pdf (sha256 1dbcc738...849a4) read in full: Abstract p. 1; Sec. 1 p. 2; Sec. 4.1 'Metrics' p. 8; Sec. 4.2 'Average Recall' p. 9; Sec. 5.1 'Localisation' p. 11; Sec. 5.4 and footnote 5 p. 12-13; Sec. 6 'Average Recall' p. 15; Appendix A p. 15-16"
  - url: results/results.csv
    where: "s4: rows with metric = metric/coco-ar (8 rows on 2026-12-19: r-0695, r-0699, r-0718, r-0722, r-0730, r-0734, r-1497, r-1501), columns result_id, method, dataset, split, value, unit, kind, conditions, source"
  - url: runs/20261217-experimenter-table-transformer-pubtables-structure
    where: "s5: our run (experiment E-B5-01), log.txt L66-71 (pycocotools AR lines: maxDets 1 / 10 / 100 and area small / medium / large); same printout for the detection run in runs/20261217-experimenter-table-transformer-pubtables-detection/log.txt L212-217 and metrics.json key coco.all12"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s6: Smock et al., PubTables-1M, arXiv v3, local copy data/papers/arxiv-2110.00061.pdf: Table 3 p. 7, caption 'Test performance of models on PubTables-1M using object detection metrics', column header 'AR' with no IoU range or detection limit stated"
links:
  - metric/coco-map
  - metric/coco-ap50
  - metric/coco-ap75
  - metric/recall
  - paper/arxiv-1502.05082
  - paper/arxiv-1405.0312
  - paper/arxiv-2110.00061
  - dataset/pubtables-1m
  - method/table-transformer
  - method/faster-rcnn
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- COCO AR is "the maximum recall given a fixed number of detections per image, averaged over categories and IoUs". [s1]
- The IoUs are 10 thresholds, .50:.05:.95, as for COCO AP. [s1] [s2]
- As a formula: AR@M = mean over IoU thresholds t in {0.50, 0.55, ..., 0.95} and over classes k with ground truth of TP(t, k, M) / G(k). [s1] [s2]
- G(k) is the number of non-ignored ground-truth boxes of class k (`npig`). TP(t, k, M) is the number of non-ignored detections of class k, among the M top-scoring per image, matched at threshold t. [s2]
- COCO reports six AR numbers: AR at 1, 10 and 100 detections per image, and AR small, medium and large at 100 detections (area < 32^2, 32^2 to 96^2, > 96^2). [s1] [s2]
- In `summarize()` these are `stats[6]` to `stats[11]`; "AR" without a qualifier usually means `stats[8]`, AR at maxDets 100, area all. [s2] [s5]
- COCO makes no distinction between AR and "mAR". [s1]

## Origin

- The metric was introduced by Hosang et al. as "a novel metric, the average recall (AR)" for detection proposals. [s3]
- Their AR is the recall averaged between IoU 0.5 and 1, for a fixed number of proposals per image (Sec. 4.1 p. 8; Sec. 4.2 p. 9). [s3]
- As a formula (Appendix A, p. 15): AR = 2 * integral from 0.5 to 1 of recall(o) do = (2/n) * sum over i of max(IoU(gt_i) - 0.5, 0). Here IoU(gt_i) is the overlap of annotation i with its matched proposal. [s3]
- Proposals are matched to annotations one to one, by a greedy bipartite matching (Sec. 4.1 p. 8; Appendix A p. 15). [s3]
- The authors chose the lower bound 0.5 because it is the PASCAL detection criterion (footnote 5, p. 12). [s3]
- They motivate the linear weighting by the almost linear rise of detector score with IoU between 0.4 and 0.8 (Sec. 5.1 'Localisation', p. 11). [s3]
- On PASCAL VOC 2007, at 1,000 proposals per method (Sec. 5.4, p. 12), AR correlates with detector mAP at 0.928 (LM-LLDA with box regression), 0.978 (R-CNN without box regression), 0.961 and 0.877 (Fast R-CNN without and with box regression) (Fig. 13 panels a-d, p. 13). [s3]
- The COCO page links this paper and says COCO AR "is related to the metric of the same name used in proposal evaluation but is computed on a per-category basis". [s1]

## Reference implementation

- `COCOeval` in `pycocotools/cocoeval.py`, `iouType="bbox"`, default parameters: `iouThrs` 0.50:0.05:0.95, `maxDets` [1, 10, 100], four area ranges. [s2]
- `evaluateImg` keeps the top `maxDet` detections per image and class by score. Matching is greedy: in score order, each detection takes the unmatched ground truth with the highest IoU at or above the threshold. [s2]
- `accumulate` pools the top `maxDet` detections of every image and computes recall = cumulative true positives / `npig`. The last value is stored in `recall[t, k, a, m]`. [s2]
- `recall` is -1 for settings with no ground truth; `_summarize` averages only the entries above -1. [s2]
- Ground truth marked `iscrowd` or `ignore`, or outside the area range, is ignored. A detection matched to it counts neither as a true positive nor in `npig`. [s2]
- In this repository, the README rows (r-0718, r-0722) and our reproduced rows (r-0730, r-0734) name Table Transformer's evaluation (`src/main.py --mode eval`) in their `conditions`; only r-0730 also names `detr/datasets/coco_eval.py` with pycocotools as the scorer. The paper rows (r-0695, r-0699, r-1497, r-1501) do not state the scorer. [s4]

## Known pitfalls

- AR ignores false positives: `rc = tp / npig` uses no false-positive count. Extra low-scoring boxes can raise AR but never lower it. [s2]
- Hosang et al. state the same for proposals: AR "will necessarily increase" with the number of proposals while detector performance saturates (Sec. 5.4, p. 13). [s3]
- The detection limit changes the number a lot. In our PubTables-1M structure run, AR is 0.443 at 1, 0.856 at 10 and 0.935 at 100 detections per image. [s5]
- In our detection run, AR is 0.902 at 1 detection and 0.986 at 100. [s5]
- A column headed only "AR" does not say which limit or IoU range was used. The PubTables-1M paper's Table 3 has such a column. [s6]
- Our reproduced rows record it as AR@100 from the pycocotools printout. [s4] [s5]
- The page says all metrics allow at most 100 detections per image "across all categories". The code applies the limit per image and per class (L175-176, L259-260). [s1] [s2]
- COCO AR is not Hosang's AR. COCO uses 10 discrete thresholds up to 0.95 and averages per class. Hosang's AR integrates IoU 0.5 to 1 and is class agnostic. Values from the two are not comparable. [s1] [s3]
- AR small, medium and large use absolute pixel areas, so they change when images are rescaled; small objects may be absent. The detection run prints AR small = -1.000 because there are no small tables. [s2] [s5]
- Classes without ground truth are skipped (recall -1), as for COCO AP. [s2]

## Which datasets use it

- In this repository (8 rows, 2026-12-19), only PubTables-1M uses it, all with values in `fraction`. [s4]
- Reported, Table Transformer (DETR R18): detection r-0695 (0.981, paper) and r-0718 (0.985, README); structure r-0699 (0.942, paper) and r-0722 (0.935, README). [s4]
- Reported, Faster R-CNN R18: detection r-1497 (0.866) and structure r-1501 (0.762), paper Table 3. [s4]
- Reproduced, Table Transformer released weights: detection r-0730 (0.9855) and structure r-0734 (0.935). [s4]

## Open questions

- Table Transformer's `detr/datasets/coco_eval.py` wrapper was not read here; whether it changes any COCOeval parameter is unchecked.
- The PubTables-1M paper does not say which detection limit its "AR" column uses.
- CocoEval.m (Matlab) was not read.
- Curator L-000456 (2026-12-19): every claim line was checked against s1-s6 (COCO page and cocoeval.py re-fetched, same sha256; Hosang et al. read in full with Fig. 13 rendered; run logs L66-71 and L212-217 and `metrics.json`; PubTables-1M Table 3; `results/results.csv`). Two lines failed and were fixed. (1) The Fig. 13 correlations were attached to the wrong detectors: the panels read (a) LM-LLDA with box regression 0.928, (b) R-CNN without 0.978, (c) Fast R-CNN without 0.961, (d) Fast R-CNN with 0.877. (2) "All PubTables-1M AR rows come from Table Transformer's evaluation" was true only of the README and reproduced rows; the paper rows state no scorer.
