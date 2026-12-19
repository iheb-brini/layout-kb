---
id: metric/coco-map
type: metric
title: COCO mAP
aliases: ["mAP", "AP", "mAP@[.5:.95]", "AP@[IoU=0.50:0.95]"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://github.com/ppwwyyxx/cocoapi/blob/2971b0430e0990f119c60c8708ca66d4a5fed5d0/PythonAPI/pycocotools/cocoeval.py
    where: "s1 — evaluateImg L235-313, accumulate L315-420, _summarize L427-472, Params.setDetParams L502-511; identical to the file in pycocotools 2.0.11"
  - url: runs/20261216-experimenter-coco-map-behaviour-doclaynet-val
    where: "s2 — our run, table.md and notes.md (experiment E-B1-02); box counts per class (Title 299, Text 49,186) and the noise model in experiments/E-B1-02/README.md lines 19 and 48, linked from notes.md line 4"
  - url: experiments/E-B2-02/eval_coco.py
    where: "s3 — our evaluation script: docstring lines 10-13 (COCOeval bbox, default parameters, per-class AP), line 48 (COCOeval call), lines 63-67 (per-class AP)"
  - url: results/results.csv
    where: "s4 — rows with metric/coco-map, counted 2026-12-19 by the curator (L-000209), 212 rows up to r-1583"
links:
  - dataset/doclaynet
  - metric/pageiou
created_by: experimenter
updated: 2026-12-19
dead_reason: null
---

## Definition

- For one class and one IoU threshold, detections of all images are sorted by score and marked true or false positive; AP is the mean of the interpolated precision at 101 recall points (0, 0.01, ..., 1). [s1]
- Matching is per image and per class: in score order, each detection takes the unmatched ground-truth box with the highest IoU at or above the threshold. [s1]
- COCO mAP is the mean over 10 IoU thresholds (0.50 to 0.95, step 0.05), the recall points and all classes that have ground truth. [s1]
- At most 100 detections per image and class are used. [s1]
- mAP@0.5 and mAP@0.75 use one threshold only; per-class AP is the same mean restricted to one class. [s1]
- Size groups by box area in pixels: small up to 32^2, medium 32^2 to 96^2, large from 96^2. [s1]

## Reference implementation

- `COCOeval` in `pycocotools/cocoeval.py`, `iouType="bbox"`, default parameters. [s1]
- Ours: `experiments/E-B2-02/eval_coco.py` calls it with default parameters and adds per-class AP. [s3]

## Known pitfalls

Measured on DocLayNet validation, ground truth against damaged copies of itself. [s2]

- Very sensitive to pixel errors on thin boxes: Gaussian edge noise of SD 1 / 2 / 3 px gives mAP 81.7 / 63.3 / 49.6. At 3 px, Table keeps 92.9 and Page-footer 15.8. [s2]
- Sensitive to the box convention: boxes 2 px too large on every side give mAP 62.6 but AP50 99.0. [s2]
- Every class weighs the same: losing Title (299 boxes) or Text (49,186 boxes) costs 9.1 points either way. [s2]
- Classes without ground truth are skipped, so wrong predictions of such a class cost nothing. [s1] [s2]
- Depends on the class list: the same predictions give 35.4 with 11 classes, 49.5 after merging to 5 and 43.3 with 1. [s2]
- Size groups use absolute pixels, so AP small, medium and large change when page and boxes are rescaled; mAP does not. [s1] [s2]
- AP small can rest on a handful of boxes: four DocLayNet classes have 2 to 13 small boxes, and AP small moved by 4.5 points between random seeds. [s2]
- False positives ranked below all true positives cost nothing; the same boxes mixed into the ranking halve the score (50.9). [s2]

## Which datasets use it

- In this repository (212 rows, 2026-12-19): DocLayNet 13 reported / 106 reproduced, D4LA 1 / 6, M6Doc 6 / 6, PubTables-1M 6 / 2, TextBite 0 / 16, HORAE-LSV2 0 / 12, OmniDocBench v1.5 0 / 7, and 1-3 rows each on 17 other datasets (among them PubLayNet, PRImA-LAD, HJDataset, IndicDLP, canonical-DocLayNet, DocLayNet-v2, GloSAT and historical sets). [s4]
