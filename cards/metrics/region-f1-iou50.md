---
id: metric/region-f1-iou50
type: metric
title: "Region F1 at IoU 0.5 (object-level, one-to-one greedy matching)"
aliases: ["region F1@IoU0.5", "object F1 @0.5", "obj_F1_fg", "obj_region_f1@0.5", "Obj. F1 @0.5"]
blocks: [B0, B3]
status: found
scope: in
sources:
  - url: https://ora.ox.ac.uk/objects/uuid:8e9c1a89-e97d-4ca5-8581-a97a8cbb9f0a/files/r5138jg47z
    where: "s1: Everingham et al., 'The PASCAL Visual Object Classes (VOC) Challenge', IJCV 88(2) 303-338, ORA accepted version read in full 2026-12-19 (PDF pages): Sec. 4.2 Eq. 3 and the 50% rule p. 11; assignment order and duplicates p. 12; Sec. 6.2.3 p. 25-26, Fig. 19 p. 24"
  - url: experiments/E-B0-02/README.md
    where: "s2: repository file at commit fcd1a887 (2026-12-17): 'Ground truth classes' L17-24 (text view L19, foreground L21), 'Measures' L24-29 (object view L29), PRImA tool not used L39"
  - url: experiments/E-B0-02/regionscore.py
    where: "s3: repository file at commit fcd1a887: docstring L13-19, IOU_MATCH = 0.5 L37, foreground IoU L125, area IoU L126, greedy calls L130-131, _greedy L158-171, aggregate (pooled P, R, F1) L183-196"
  - url: experiments/E-B3-04/README.md
    where: "s4: repository file at commit 02954f1f (2026-12-17): 'Object — obj_region_f1@0.5' L36-40, merge/split diagnostics L41-42; code experiments/E-B3-04/diva_regions.py (MIN_AREA = 400 L40, 8-connected components L49-64, greedy L67-78, IoU and tp50 L81-94) and experiments/E-B3-04/compare.py (per-class pooled P, R, F1 and macro mean L70-86)"
  - url: runs/20261217-experimenter-classical-segmentation-prima
    where: "s5: our run (experiment E-B0-02), table.md 'Text view' tables, columns 'Obj. P', 'Obj. R', 'Obj. F1 @0.5', 'Obj. F1 (area IoU)', 'Split', 'Merged'"
  - url: runs/20261217-experimenter-pixel-vs-object-metrics
    where: "s6: our run (experiment E-B3-04), notes.md 'Primary comparison' table and Finding 4 (L74-80); config.yaml 'metrics.regions'"
  - url: results/results.csv
    where: "s7: rows with metric = metric/region-f1-iou50 (13 rows on 2026-12-19, all reproduced): r-0572, r-0573, r-0574, r-0580, r-0582, r-0584, r-0586, r-0588, r-0590, r-0592, r-0594, r-0596, r-0598"
links:
  - paper/doi-10-1007-s11263-009-0275-4
  - metric/coco-ap50
  - metric/prima-measure
  - metric/diva-layout-mean-iu
  - dataset/prima-lad
  - dataset/diva-hisdb
  - method/xy-cut-segmentation
  - method/rlsa
  - method/docstrum
  - method/voronoi-segmentation
  - method/whitespace-analysis-breuel
  - method/unet-resnet34-smp
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Origin

- No external paper defines this exact measure. It is this repository's own object-level score, written for experiments E-B0-02 and E-B3-04. [s2] [s4]
- Its matching rule follows PASCAL VOC: overlap a_o = area(B_p ∩ B_gt) / area(B_p ∪ B_gt), and a match needs a_o above 0.5 (Sec. 4.2, Eq. 3, p. 11). [s1]
- Like VOC, each reference matches at most one prediction: VOC counts "5 detections of a single object" as 1 correct and 4 false detections (Sec. 4.2 p. 12). [s1]
- Differences from VOC: no confidence ranking, so there is no precision/recall curve and no AP; one precision, one recall and their F1 instead. [s1] [s3]
- Regions are polygons or connected components, not axis-aligned boxes. [s3] [s4]

## Definition

- For one set of predicted regions P and reference regions G: compute IoU for every pair (j, i). [s3] [s4]
- Match pairs one-to-one, greedily: take the pairs with IoU ≥ 0.5 in decreasing IoU order (stable sort), keep a pair only if neither region is already used. TP = number of kept pairs. [s3] [s4]
- Precision = TP / N_pred, recall = TP / N_ref, F1 = 2PR / (P + R), with F1 = 0 when P + R = 0. [s3] [s4]
- An IoU of exactly 0.5 matches (E-B0-02 README: "an IoU of exactly 0.5 matches"). [s2]
- Counts are pooled over pages: sum TP, N_pred and N_ref over all pages, then compute P, R and F1 (micro average). [s3] [s4]
- Value is a fraction from 0 to 1 in every row of results.csv. [s7]

## Variant A: PRImA, classical methods (E-B0-02, key `obj_F1_fg`)

- Class-agnostic: references are every PRImA `TextRegion`; other region types form a don't-care zone (text view). [s2]
- A prediction with half or more of its ink in the don't-care zone and no significant overlap with any text region is ignored: not a match, not a false detection. [s2] [s3]
- IoU is counted in foreground (ink) pixels of a shared Sauvola binarisation, not in polygon area: |P_j ∩ G_i| / (|P_j| + |G_i| − |P_j ∩ G_i|) over ink pixels (regionscore.py L125). [s2] [s3]
- N_pred counts kept (not ignored) predictions; N_ref counts references with at least one ink pixel. [s3]
- The same score with plain-area IoU is kept as `obj_F1_area`; results.csv stores only the ink version. [s3] [s5]
- Rows: r-0580, r-0582, r-0584, r-0586, r-0588 (setting `raw`) and r-0590, r-0592, r-0594, r-0596, r-0598 (setting `noframe`), all 478 PRImA pages. [s7]

## Variant B: DIVA-HisDB regions (E-B3-04, key `obj_region_f1@0.5`)

- Per class (comment, decoration, main text): a region is an 8-connected component of that class bit in the pixel label image, with area ≥ 400 px. [s4]
- IoU is counted on all pixels of the two components (area IoU). [s4]
- TP, N_pred and N_ref are pooled over the 10 test pages per class; F1 per class; the reported value is the macro mean over the three classes. [s4]
- Rows: r-0572 (CB55), r-0573 (CSG18), r-0574 (CSG863), U-Net ResNet-34 trained on all 20 pages, seed 0. [s7]

## Reference implementation

- Variant A: `score_page` and `aggregate` in experiments/E-B0-02/regionscore.py; matching in `_greedy` (L158-171) with `IOU_MATCH = 0.5` (L37). [s3]
- Variant B: `components`, `greedy` and `object_counts` in experiments/E-B3-04/diva_regions.py; per-class F1 and macro mean in experiments/E-B3-04/compare.py. [s4]
- Neither file is an official scorer of PRImA or DIVA-HisDB; the E-B0-02 README says its numbers are "not comparable" with the PRImA tool's success rates. [s2]

## Known pitfalls

- The two variants are not the same number: A is class-agnostic, micro-pooled, on ink pixels; B is per-class, macro-averaged, on all pixels. Do not compare A rows with B rows. [s2] [s4]
- VOC says the overlap "must exceed 0.5"; both scorers accept IoU = 0.5. [s1] [s2] [s3]
- Ink IoU and area IoU differ. On PRImA, text view, setting `raw`, Voronoi scores 0.437 with ink IoU and 0.400 with area IoU; XY-cut 0.295 and 0.263. [s5]
- One region per reference: a prediction that merges several references can match at most one, and every extra piece of a split reference is an unmatched prediction that lowers precision. On PRImA `raw`, RLSA splits 57.0 % of text regions and scores 0.109, whitespace analysis merges 91.6 % and scores 0.252. [s5]
- On DIVA-HisDB, a pixel model that fragments regions loses object F1 but few pixels. E-B3-04 reports more splits for the run that mean IU prefers in most discordant pairs (CSG863 7/7 run pairs). [s6]
- Rankings by this score and by official DIVA mean IU agree on DIVA-HisDB configurations (Kendall tau 1.00 / 0.87 / 0.87 for CB55 / CSG18 / CSG863). [s6]
- The 0.5 threshold is permissive: in VOC2007, AP "drops steeply" above 50% overlap (car class). [s1]
- In E-B3-04 no kraken region matched at IoU 0.75. [s6]
- Variant B drops components under 400 px, in references and predictions alike; small regions never count. [s4]
- Variant A ignores predictions on non-text content, so the score depends on the don't-care rule; the README records that rule was changed after a 10-page check and before the full scoring. [s2]

## Which datasets use it

- PRImA Layout Analysis Dataset (`dataset/prima-lad`), variant A, 10 reproduced rows: r-0580, r-0582, r-0584, r-0586, r-0588, r-0590, r-0592, r-0594, r-0596, r-0598. [s7]
- DIVA-HisDB (`dataset/diva-hisdb`), variant B, 3 reproduced rows: r-0572, r-0573, r-0574. [s7]
- No reported (paper) rows use it. [s7]

## Open questions

- Is there a document-analysis paper that defines object F1 at IoU 0.5 with one-to-one greedy matching for page regions? None was identified for this card; the measure is cited here as the repository's own.
- Should the curator split this id into two (class-agnostic ink IoU vs per-class macro area IoU)? The two variants share one slug in results.csv.
- Greedy matching by IoU can in rare cases find fewer pairs than an optimal (Hungarian) assignment at the same threshold; whether that ever happens in these rows was not checked.
