---
id: metric/frequency-weighted-iou
type: metric
title: Mean IoU and frequency-weighted IoU (pixel-level, per class)
aliases: ["f.w.IoU", "fwIoU", "frequency weighted IU", "mean IU", "mIoU (page segmentation)"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 5.2.2 pp. 109:25-109:26, Eq. (8)-(9); Table 4 p. 109:28. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, metric/line-iou, dataset/diva-hisdb]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey that restates the formulas; the survey's Eq. (8)-(9) look garbled in print (see pitfalls). The reference definitions should be appended from the papers it cites, Chen et al. 2017 [43] and Wick & Puppe 2018 [167] [s1]

## Definition

- The survey calls IoU and frequency-weighted IoU "region-based" evaluation borrowed from object detection, citing [43] and [167] (Sec. 5.2.2, p. 109:25) [s1]
- Eq. (8) as printed: IoU = α1 · Σ (G_i ∩ R_i) / (t_i + (G_i ∪ R_i) − (G_i ∩ R_i)), with α1 = 1/N, N the number of classes, t_i the total pixels of class i, G_i and R_i the ground-truth and segmented regions (Sec. 5.2.2, p. 109:26) [s1]
- Eq. (9) as printed: f.w.IoU = α2 · Σ t_i (G_i ∩ R_i) / (t_i + (G_i ∪ R_i) − (G_i ∩ R_i)), with α2 = 1/t_ik, t_ik the number of elements in class i (Sec. 5.2.2, p. 109:26) [s1]

## Reference implementation

- None named in the survey (Sec. 5.2.2, pp. 109:25-109:26) [s1]

## Known pitfalls

- The printed denominators add t_i to the union minus the intersection, which is not the usual IoU; check the cited originals before implementing (Eq. (8)-(9), p. 109:26) [s1]
- IoU over all pixels can score two equally correct segmentations differently; Wick & Puppe [167] proposed computing IoU on foreground pixels only (Sec. 5.2.2, p. 109:26) [s1]
- Called more tolerant to minor segmentation errors (Sec. 5.2.2, p. 109:26) [s1]

## Datasets that use it

- DIVA-HisDB in the IoU rows of Table 4 (dhSegment [113] 83.39, Alberti et al. [5] 93.39) (Table 4, p. 109:28) [s1]
