---
id: metric/class-wise-pixel-accuracy
type: metric
title: Class-wise (one-vs-rest) pixel accuracy
aliases: ["per-class pixel accuracy", "DIVA-HisDB 2016 benchmark accuracy"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s1
    where: "Simistira et al., ICFHR 2016 (paper/doi-10-1109-icfhr-2016-0093), Table III caption and the paragraph below Table III, PDF p. 5; Sec. V on down-scaling and multi-class GT, PDF p. 4"
links: [paper/doi-10-1109-icfhr-2016-0093, dataset/diva-hisdb, method/n-light-n-cae]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- For one class c: accuracy_c = (TP_c + TN_c) / N, where N is the total number of pixels; it is "the fraction of pixels correctly classified as belonging or not to that class". [s1]
- The DIVA-HisDB paper also reports an "average" row next to the four classes (background, main text body, comments, decorations); the paper does not say how it is computed. [s1]

## Reference implementation
- None linked. In the DIVA-HisDB paper it is computed on the full-size ground-truth image, while prediction ran on images down-scaled by a factor of 4. [s1]

## Known pitfalls
- Because true negatives count, a rare class (e.g. decorations) gets a high accuracy even with poor detection; the paper reports 99.93 % for decorations in CSG863. [s1]
- Ground truth may give a pixel several classes while the prediction gives one; the paper scores single-class predictions against this multi-class ground truth. [s1]

## Datasets that use it
- `dataset/diva-hisdb` (paper benchmark, Table III). [s1]

## Open questions
- How the "average" row of Table III is computed. The mean of the four class values matches the printed average for CSG18 (95.36) and CB55 (94.31), but gives 96.90 for CSG863 against a printed 96.98 (curator arithmetic, L-000206). The card said "mean over the four classes"; the paper does not say so.
- Result rows: r-1419 to r-1433 in `results/results.csv` (merged by L-000206).
