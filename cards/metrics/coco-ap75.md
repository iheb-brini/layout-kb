---
id: metric/coco-ap75
type: metric
title: "COCO AP75 (AP at IoU=.75)"
aliases: ["AP75", "AP@0.75", "mAP@0.75", "mAP75", "AP^IoU=.75", "AP@[IoU=0.75]", "strict AP"]
blocks: [B1, B2, B5]
status: found
scope: in
sources:
  - url: https://cocodataset.org/#detection-eval
    where: "s1: official COCO 'Detection Evaluation' page (content served from https://cocodataset.org/dataset/detection-eval.htm, fetched 2026-12-19, HTTP 200, sha256 2e434ed6...ab579): Sec. 1 'Detection Evaluation'; Sec. 2 'Metrics' (list of 12 metrics and the notes below it); Sec. 3 'Evaluation Code' (params list, summarize()); Sec. 4 'Analysis Code' (C75 curve)"
  - url: https://github.com/cocodataset/cocoapi/blob/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9/PythonAPI/pycocotools/cocoeval.py
    where: "s2: official reference implementation, cocoapi master head 8c9bcc3c (raw file fetched 2026-12-19, sha256 e514af40...10534, read as text, not run): evaluate L121-161, computeIoU L163-190, evaluateImg L235-313 (matching L273-296), accumulate L315-420, summarize/_summarize L422-457, _summarizeDets L458-471, Params.setDetParams L502-511"
  - url: https://arxiv.org/abs/1405.0312v3
    where: "s3: Lin et al., 'Microsoft COCO: Common Objects in Context', arXiv v3 (21 Feb 2015), local copy data/papers/arxiv-1405.0312.pdf (sha256 6aae2fd9...99d3) read in full: Sec. 6 p. 7 (metrics deferred to the evaluation server); Sec. 7 p. 9 (IoU >= 0.5 as the standard correct-detection criterion); no 0.75 IoU threshold anywhere in the paper"
  - url: runs/20261216-experimenter-coco-map-behaviour-doclaynet-val
    where: "s4: our run (experiment E-B1-02), table.md first table, column AP75, rows jitter-px-1/2/3, jitter-rel-0.05/0.1, pad-px-2, pad-px--2, base, base-merge5, base-merge1; condition definitions in experiments/E-B1-02/README.md, section 'Conditions (perturb.py)'"
  - url: results/results.csv
    where: "s5: rows with metric = metric/coco-ap75 (8 rows on 2026-12-19: r-0694, r-0698, r-0717, r-0721, r-0729, r-0733, r-1496, r-1500; ids corrected by the curator, L-000456), columns result_id, method, dataset, split, value, unit, kind, conditions, source"
links:
  - metric/coco-map
  - metric/coco-ap50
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

- The COCO page lists AP^IoU=.75 as "AP at IoU=.75 (strict metric)", one of the 12 COCO detection metrics. [s1]
- It is one of the two single-IoU AP values on the page; the primary COCO AP averages over the 10 IoU thresholds .50:.05:.95. [s1]
- AP is averaged over all categories; COCO makes no distinction between AP and mAP, so "AP75" and "mAP@0.75" name the same number. [s1]
- Box and mask versions are identical except that IoU is computed on boxes or on masks. [s1]
- Formula as text, for one class c at IoU threshold t = 0.75: sort all detections of class c over all images by score; mark each true or false positive by the matching rule below; at rank i, recall r_i = TP_i / G_c and precision p_i = TP_i / (TP_i + FP_i), where G_c is the number of non-ignored ground-truth boxes of class c. [s2]
- Make precision non-increasing from the right: p_i = max(p_i, p_{i+1}, ...). [s2]
- AP_c = mean of the interpolated precision at the 101 recall points 0, 0.01, ..., 1.00; a recall point above the highest recall reached counts as precision 0. [s2]
- AP75 = mean of AP_c over the classes that have at least one non-ignored ground-truth box, with area range "all" and at most 100 detections. [s2]
- A detection matches a ground-truth box only if their IoU is at least 0.75: the match loop starts from `iou = min([t, 1-1e-10])` and skips any pair with IoU below it (L276, L286-287). [s2]
- The analysis section describes C75 as the "PR at IoU=.75 (AP at strict IoU)" curve, whose area "corresponds to AP IoU=.75 metric". [s1]
- The COCO paper itself does not define AP75: it defers metrics to the evaluation server (Sec. 6, p. 7) and uses only the IoU >= 0.5 criterion (Sec. 7, p. 9). [s3]

## Reference implementation

- `COCOeval` in `PythonAPI/pycocotools/cocoeval.py` (or `CocoEval.m`) of the COCO API; the page says the same code runs on the test server. [s1] [s2]
- AP75 is `stats[2]` of `summarize()`: `_summarize(1, iouThr=.75, maxDets=self.params.maxDets[2])`, area "all" (L462). [s2]
- `_summarize` picks the IoU index with `t = np.where(iouThr == p.iouThrs)[0]` and slices `eval['precision'][t]` (L441-443). [s2]
- The precision array has shape T x R x K x A x M (L334); with the defaults T = 10 IoU thresholds and R = 101 recall thresholds. [s1] [s2]
- Default parameters: iouThrs = `np.linspace(.5, 0.95, 10)`, recThrs 0:0.01:1, maxDets [1, 10, 100], area "all" = [0, 1e5^2] (L502-511). [s2]
- Matching, per image and class, in score order: each detection takes the not-yet-matched ground truth with the highest IoU at or above the threshold (L273-296). [s2]
- Crowd ground truth (`iscrowd=1`) is ignored and detections matched to it count neither as TP nor FP; the rules are the same as for AP50 (see `metric/coco-ap50`). [s2]
- Interpolation and 101-point sampling: L398-405 in `accumulate`. [s2]
- A class with no non-ignored ground truth keeps precision -1; `_summarize` averages only entries > -1 and returns -1 if none are left (L452-455). [s2]

## Known pitfalls

- The threshold index is found by exact float equality (`iouThr == p.iouThrs`, L442). If a user changes `iouThrs` so that no entry equals 0.75 exactly, the slice is empty and `_summarize` returns -1 instead of an AP (L442-455). [s2]
- The 100-detection limit: the page says "at most 100 top-scoring detections per image (across all categories)", but the code truncates the detections of each (image, class) pair (L148-158, L175-176, L260). [s1] [s2]
- Classes without ground truth are left out of the mean, and every class has the same weight, whatever its number of boxes. [s2]
- AP75 is far more sensitive to box offsets than AP50. On DocLayNet val (GT against perturbed copies of itself), Gaussian edge noise of SD 1 / 2 / 3 px gives AP75 92.9 / 63.8 / 46.3, against AP50 99.4 / 95.4 / 84.1 and mAP 81.7 / 63.3 / 49.6. [s4]
- Boxes grown by 2 px on every side give AP75 57.2; shrunk by 2 px, AP75 39.7 (DocLayNet val). [s4]
- Relative edge noise of 5 % of the box side gives AP75 94.8; at 10 % AP75 falls to 21.4 while AP50 stays at 98.5 (DocLayNet val). [s4]
- AP75 depends on the class list. The same imperfect predictions on DocLayNet val give AP75 33.0 with the 11 classes, 48.1 after merging to 5 classes and 40.0 with 1 class. [s4]
- Rows in this repository report AP75 as a fraction (0-1), following the source paper and README; mAP rows elsewhere are often in percent. Check `unit` before comparing. [s5]
- The README rows (r-0717, r-0721) and our reproduced rows (r-0729, r-0733) name the TATR repository evaluation (`src/main.py --mode eval`) in their `conditions`; only r-0729 also names `detr/datasets/coco_eval.py` and pycocotools as the scorer. The paper rows (r-0694, r-0698, r-1496, r-1500) do not state the scorer. [s5]

## Which datasets use it

The rows of `results/results.csv` with `metric/coco-ap75` (8 rows on 2026-12-19: 6 reported, 2 reproduced), all on PubTables-1M (`dataset/pubtables-1m`). [s5]

- Reported, paper Table 3 (arXiv 2110.00061v3, p. 7), Table Transformer (DETR R18): r-0694 (detection, 0.988), r-0698 (structure + functional analysis, 0.948). [s5]
- Reported, paper Table 3, Faster R-CNN R18 baseline: r-1496 (detection, 0.927), r-1500 (structure + functional analysis, 0.785). [s5]
- Reported, repository README for the released weights: r-0717 (detection, 0.989), r-0721 (structure, TATR-v1.0, 0.941). [s5]
- Reproduced with the released weights and the TATR repository evaluation (experiment E-B5-01): r-0729 (detection, 0.9892), r-0733 (structure, 0.9413). [s5]

## Open questions

- Does the TATR wrapper `detr/datasets/coco_eval.py` change anything relative to pycocotools `COCOeval.summarize()` for AP75 (e.g. how it merges per-process results)? Not read for this card.
- The Matlab `CocoEval.m` was not read; the page says it is equivalent to `cocoeval.py`.
- Why the class-merging effect on AP75 is not monotonic in run E-B1-02 (5 classes 48.1, 1 class 40.0) is not explained in the run notes read here.
- Curator L-000456 (2026-12-19): every claim line was checked against s1-s5 (COCO page sha256 2e434ed6...ab579 and cocoeval.py sha256 e514af40...10534 re-fetched and matching; COCO paper; run E-B1-02 `table.md`; `results/results.csv`). Two lines failed and were fixed. (1) Six of the eight row ids were off by one (the AR rows' ids: r-0718, r-0722, r-0730, r-0734, r-1497, r-1501 are `metric/coco-ar` rows); the values were right and are now on the AP75 ids. (2) "Rows were scored with the TATR repository evaluation ... per the rows' conditions" was true only of the README and reproduced rows; the paper rows state no scorer.
