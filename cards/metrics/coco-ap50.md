---
id: metric/coco-ap50
type: metric
title: "COCO AP50 (AP at IoU=.50)"
aliases: ["AP50", "AP@0.5", "mAP@0.5", "mAP50", "AP^IoU=.50", "AP@[IoU=0.50]", "PASCAL VOC metric (COCO naming)"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://cocodataset.org/#detection-eval
    where: "s1: official COCO 'Detection Evaluation' page (content served from https://cocodataset.org/dataset/detection-eval.htm, fetched 2026-12-19, sha256 2e434ed6...ab579): Sec. 2 'Metrics' (list of 12 metrics and the notes below it), Sec. 3 'Evaluation Code' (params list), Sec. 4 'Analysis Code' (C50 curve)"
  - url: https://github.com/cocodataset/cocoapi/blob/8c9bcc3cf640524c4c20a9c40e89cb6a2f2fa0e9/PythonAPI/pycocotools/cocoeval.py
    where: "s2: official reference implementation, cocoapi master head 8c9bcc3c (read as text 2026-12-19, not run): _prepare L84-119, evaluate L121-161, computeIoU L163-190, evaluateImg L235-313, accumulate L315-420, summarize/_summarize L422-457, _summarizeDets L458-470, Params.setDetParams L502-511"
  - url: https://arxiv.org/abs/1405.0312v3
    where: "s3: Lin et al., 'Microsoft COCO: Common Objects in Context', arXiv v3 (21 Feb 2015), read in full: Sec. 4.3 p. 6 (crowd regions ignored in evaluation); Sec. 6 p. 7 (metrics deferred to the evaluation server); Sec. 7 p. 9 (IoU >= 0.5 as the standard correct-detection criterion)"
  - url: runs/20261216-experimenter-coco-map-behaviour-doclaynet-val
    where: "s4: our run (experiment E-B1-02), table.md rows identity, jitter-px-1/2/3, jitter-rel-0.05/0.1, pad-px-2, pad-px--2, base, base-merge5, base-merge1; condition definitions in experiments/E-B1-02/README.md L19-25"
  - url: results/results.csv
    where: "s5: rows with metric = metric/coco-ap50 (64 rows after r-1821, recounted by the curator in L-000411 on 2026-12-19), columns result_id, dataset, split, kind, conditions (scorer named in conditions)"
links:
  - metric/coco-map
  - paper/arxiv-1405.0312
  - dataset/doclaynet
  - dataset/pubtables-1m
  - dataset/omnidocbench-v1-5
  - dataset/textbite
  - dataset/horae-lsv2
  - dataset/glosat
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- The COCO page lists AP^IoU=.50 as "AP at IoU=.50 (PASCAL VOC metric)", one of the 12 COCO detection metrics. [s1]
- The page calls it the traditional single-IoU AP, as opposed to the primary COCO AP averaged over IoU .50:.05:.95. [s1]
- AP is averaged over all categories; COCO makes no distinction between AP and mAP, so "AP50" and "mAP@0.5" name the same number. [s1]
- Box and mask versions are identical except that IoU is computed on boxes or on masks. [s1]
- Formula as text, for one class c at IoU threshold t = 0.5: sort all detections of class c over all images by score; mark each true or false positive by the matching rule below; at rank i, recall r_i = TP_i / G_c and precision p_i = TP_i / (TP_i + FP_i), where G_c is the number of non-ignored ground-truth boxes of class c. [s2]
- Make precision non-increasing from the right: p_i = max(p_i, p_{i+1}, ...). [s2]
- AP_c = mean of the interpolated precision at the 101 recall points 0, 0.01, ..., 1.00; a recall point above the highest recall reached counts as precision 0. [s2]
- AP50 = mean of AP_c over the classes that have at least one non-ignored ground-truth box, with area range "all" and at most 100 detections. [s2]
- The paper that introduced COCO uses IoU >= 0.5 between predicted and ground-truth box as "the standard requirement" for a correct detection. [s3]

## Reference implementation

- `COCOeval` in `PythonAPI/pycocotools/cocoeval.py` (or `CocoEval.m`) of the COCO API; the page says the same code runs on the test server. [s1] [s2]
- AP50 is `stats[1]` of `summarize()`: `_summarize(1, iouThr=.5, maxDets=100)`, area "all" (L461). [s2]
- It reads `eval['precision'][t]` at the IoU index for 0.5 from the array of shape T x R x K x A x M = 10 x 101 x K x 4 x 3 (L334, L441-444). [s2]
- Default parameters: iouThrs 0.50:0.05:0.95 by `np.linspace`, recThrs 0:0.01:1, maxDets [1, 10, 100], area "all" = [0, 1e5^2] (L502-511). [s2]
- Matching, per image and class, in score order: each detection takes the not-yet-matched ground truth with the highest IoU, provided IoU >= 0.5 (L273-296). [s2]
- Non-ignored ground truth is preferred: ground truth is sorted ignored-last and the search stops at the first ignored box once a regular match exists (L257, L283-284). [s2]
- Crowd ground truth (`iscrowd=1`) is ignored, may absorb several detections, and detections matched to it count neither as TP nor FP (L109, L280, L294, L375-376). [s2]
- Detection sort uses a stable merge sort "to be consistent as Matlab implementation" (L259, L364-366). [s2]
- Precision is tp / (tp + fp + eps), with eps = `np.spacing(1)` (L385). [s2]
- Interpolation and 101-point sampling: L398-405. [s2]
- A class with no non-ignored ground truth is skipped and keeps precision -1; `_summarize` averages only entries > -1 (L334, L373-374, L452-455). [s2]

## Known pitfalls

- The page calls AP50 the "PASCAL VOC metric", but the code samples interpolated precision at 101 recall points. Whether this equals the PASCAL VOC devkit AP is not checked here (see Open questions). [s1] [s2]
- The 100-detection limit: the page says "at most 100 top-scoring detections per image (across all categories)". The code applies the limit per image and per class, because it truncates the detections of each (image, class) pair (L148-158, L175-176, L260). [s1] [s2]
- A user-set `ignore` field on ground truth is overwritten by `iscrowd` in `_prepare` (L108-109), so only `iscrowd` decides what is ignored. [s2]
- Classes without ground truth are left out of the mean, so false positives of such a class cost nothing. [s2]
- Much more tolerant of box offsets than COCO mAP on DocLayNet val (GT against perturbed copies of itself). Gaussian edge noise of SD 1 / 2 / 3 px gives AP50 99.4 / 95.4 / 84.1 against mAP 81.7 / 63.3 / 49.6. [s4]
- Boxes grown by 2 px on every side give AP50 99.0 (mAP 62.6); shrunk by 2 px, AP50 93.9 (mAP 51.3). [s4]
- Relative edge noise of 5 % of the box side leaves AP50 at 100.0 (mAP 70.5); at 10 % AP50 is 98.5 (mAP 42.9). [s4]
- AP50 depends on the class list. On DocLayNet val, the same imperfect predictions give AP50 59.7 with the 11 classes, 73.7 after merging to 5 classes and 80.1 with 1 class. [s4]
- Same class mean as COCO mAP: every class has the same weight, whatever its number of boxes. [s2]
- Rows in this repository were scored with different implementations: pycocotools via `experiments/E-B2-02/eval_coco.py`, the TATR repository evaluation, and the OmniDocBench toolkit (mmeval COCODetection). Check `conditions` before comparing values across rows. [s5]

## Which datasets use it

The rows of `results/results.csv` with `metric/coco-ap50` (64 rows after r-1821: 7 reported, 57 reproduced). Every row's scorer is the one named in its `conditions`; the groups below come from those fields. [s5]

- DocLayNet (`dataset/doclaynet`), reported: r-0044 (Docling Heron, as a fraction). [s5]
- DocLayNet, reproduced with pycocotools via `experiments/E-B2-02/eval_coco.py`: r-0190, r-0192, r-0194, r-0196, r-0200, r-0488, r-0490, r-0492, r-0494, r-0757, r-0759, r-0761, r-0763, r-1818, r-1820. [s5]
- PubTables-1M (`dataset/pubtables-1m`), reported (fractions): r-0693, r-0697, r-1495, r-1499 (paper Table 3; the last two are the Faster R-CNN rows) and r-0716, r-0720 (repository README). [s5]
- PubTables-1M, reproduced with the TATR repository evaluation (`src/main.py --mode eval`): r-0728 (detection), r-0732 (structure, 6 classes). [s5]
- GloSAT (`dataset/glosat`), reproduced with pycocotools via `eval_coco.py`: r-0250 (zero-shot TATR), r-0253 (fine-tuned). [s5]
- HORAE (`dataset/horae-lsv2`), reproduced: r-0286, r-0290, r-0292, r-0294, r-0296, r-0298, r-0300, r-0302, r-0310, r-0314, r-0318, r-1386. [s5]
- TextBite (`dataset/textbite`), reproduced: r-0288, r-0304, r-0306, r-0308, r-0312, r-0316, r-0320, r-0322, r-0324, r-0326. Rows r-1013, r-1015, r-1017, r-1019 and r-1382 use a 150-page subset; r-1384 is the full test set. [s5]
- OmniDocBench v1.5 layout (`dataset/omnidocbench-v1-5`), reproduced with the OmniDocBench toolkit (`detection_eval`, mmeval COCODetection): r-0394, r-0396, r-0398, r-0400, r-0776, r-0778, r-1388, r-1626, r-1628, r-1630. [s5]

## Open questions

- PASCAL VOC AP (Everingham et al., IJCV 2010) is the origin of the "IoU >= 0.5" convention that the COCO page cites. Its exact interpolation (11-point in VOC2007, all-point later) has not been read from a primary source; lead proposed (L-000153-1).
- mmeval `COCODetection` (OmniDocBench rows) and Ultralytics `mAP50` were not checked against pycocotools. Do they use the same 101-point interpolation and per-class 100-detection limit?
- The "which datasets" list groups rows by the `conditions` text in results.csv, a secondary source; check each against its run folder or paper.
