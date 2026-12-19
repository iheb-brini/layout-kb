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
  - url: https://hal.science/hal-04442992v1/file/seg.pdf   # s2
    where: "paper/doi-10-1109-icfhr2020-2020-00064 (Kiessling, ICFHR 2020), HAL copy: Sec. III.A 'Metrics' (formulas for mean accuracy, mean IU, frequency weighted IU, cited to in-text ref [42]) and Table II, PDF p. 6; reference list PDF p. 7 (list entry [41] Long, Shelhamer, Darrell, 'Fully convolutional networks for semantic segmentation', CVPR 2015; list numbering is one lower than in-text numbering in this copy). Added by scout, lead L-000149, 2026-12-19"
  - url: https://arxiv.org/abs/1712.01656v1   # s3
    where: "paper/arxiv-1712.01656 (Alberti et al., ICDAR 2017), arXiv v1 PDF: Eq. (1)-(3) and (9) p.3, Sec. V p.4. Added by scout, lead L-000161, 2026-12-19"
links: [metric/diva-layout-mean-iu, paper/arxiv-1712.01656, paper/doi-10-1145-3355610, metric/line-iou, dataset/diva-hisdb, paper/doi-10-1109-icfhr2020-2020-00064, method/kraken-blla, dataset/ohg, dataset/bozen]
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

## Appended 2026-12-19 (scout, lead L-000149): definitions as printed in Kiessling, ICFHR 2020

- n_ij = number of pixels of class i predicted as class j; n_cl = number of region classes; t_i = Σ_j n_ij = total pixels of class i [s2]
- Mean accuracy = (1/n_cl) Σ_i n_ii / t_i [s2]
- Mean IU = (1/n_cl) Σ_i n_ii / (t_i + Σ_j n_ji − n_ii) [s2]
- Frequency weighted IU = (Σ_k t_k)^-1 Σ_i t_i n_ii / (t_i + Σ_j n_ji − n_ii) [s2]
- Here the denominator t_i + Σ_j n_ji − n_ii is the usual union (GT pixels of i plus predicted pixels of i minus their overlap); this matches neither of the survey's printed Eq. (8)-(9) symbols directly, which supports the pitfall noted above [s2] [s1]
- The paper cites these formulas to its ref. [42], which under the shifted list numbering of the HAL copy is Long et al., FCN (CVPR 2015) [s2]
- Used on OHG and Bozen region detection (Table II): mean IU and fw IU can diverge widely, e.g. the paper's OHG row has mean IU 0.486 with fw IU 0.912 [s2]

## Appended 2026-12-19 (scout, lead L-000161): DIVA evaluator variant

- The DIVA evaluation tool used on DIVA-HisDB computes IU per class from a binary 2×2 table per class (multi-label pixels), IU_c = TP_c/(TP_c+FP_c+FN_c), then a macro mean and a frequency-weighted mean with f_c = pixels whose GT contains c over all GT labels; it is carded separately as metric/diva-layout-mean-iu [s3]
