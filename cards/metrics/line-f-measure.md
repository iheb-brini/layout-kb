---
id: metric/line-f-measure
type: metric
title: Line F-measure from MatchScore (DR, RA, FM)
aliases: ["FM", "F-Measure", "DR", "Detection Rate", "RA", "Recognition Accuracy", "MatchScore", "metric/detection-rate", "metric/recognition-accuracy"]
blocks: [B3]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2509.12965v1            # s1
    where: "Sec. 4 Evaluation Protocol, pp. 12-13, Eqs. (2) and (3) and surrounding text (FEST competition report)"
  - url: https://sites.google.com/view/avml-lab-fest-icdar2025/rules   # s2
    where: "FEST competition website, page 'Rules', section 'Evalutation', read 2026-11-28"
  - url: https://arxiv.org/abs/2509.12965v1            # s3
    where: "Table 1 p. 12, Table 2 and caption p. 14, Sec. 5 pp. 13-14"
  - url: https://arxiv.org/abs/2509.12965v1            # s4
    where: "References, pp. 16-17, entries [4] (Gatos, Stamatopoulos, Louloudis, 'ICFHR 2010 handwriting segmentation contest', DOI 10.1109/ICFHR.2010.120) and [18] (DIVA-HisDB)"
  - url: https://arxiv.org/html/2509.12965v1           # s5
    where: "whole text searched 2026-11-28 for 'per page', 'per image', 'evaluation tool', 'github': no statement on page aggregation, no link to an implementation"
  - url: results/results.csv                         # s6
    where: "This repository, results/results.csv on 2026-12-19: metric column values metric/line-f-measure (10 rows), metric/detection-rate (1), metric/recognition-accuracy (1)"
links: [paper/arxiv-2509.12965, dataset/u-diads-tl, metric/line-iou, metric/pixel-iou, metric/detection-rate, metric/recognition-accuracy, paper/doi-10-1109-icfhr-2010-120]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- This card records Detection Rate (DR), Recognition Accuracy (RA) and F-Measure (FM) as the ICDAR 2025 FEST competition defines them; the report takes them from earlier benchmarks (refs. [18], [4]), which were not read for this card. [s1] [s4]
- For one image, R_i is the set of points inside the i-th detected line segment, G_j the set of points inside the j-th ground-truth line segment, and T(p) counts the points of a set p. [s1]
- Formula as text: MatchScore(i, j) = T(G_j ∩ R_i) / T(G_j ∪ R_i). [s1]
- "A region pair (i, j) is considered a one-to-one match if the MatchScore(i, j) is equal to or above the threshold T. In this competition, T = 75%". [s1]
- With N1 the number of ground-truth lines, N2 the number of detected lines and M the number of one-to-one matches: DR = M / N1, RA = M / N2, FM = 2 * DR * RA / (DR + RA). [s1]
- Range 0 to 1 each, higher is better; FEST prints fractions. [s3]
- The competition website gives the same formulas and calls the threshold T_a. [s2]
- Slugs: result rows use `metric/line-f-measure` for FM; DR and RA have no card of their own and are written `metric/detection-rate` and `metric/recognition-accuracy` (listed as aliases here). [s6]

## Reference implementation
- None is linked; the report says only "The tool calculates DR, RA, and FM as follows" without naming the tool. [s1] [s5]
- The competition rules mention a Python evaluation script provided by the organisers; the Rules page holds no link to it. [s2]

## How FEST uses it
- Computed "individually for each manuscript" on 15 private test images per manuscript of U-DIADS-TL; not used for the ranking, which is by Line IU (`metric/line-iou`). [s1]
- Averages over the three manuscripts for the top three: PERO DR 0.815, RA 0.849, FM 0.830; SRCB 0.839, 0.797, 0.817; CV-Group 0.818, 0.167, 0.277. [s3]

## Known pitfalls
- The threshold T is a competition choice (75% in FEST, justified as "in our experience"); values at another threshold are not comparable. [s1]
- DR divides the matches by the number of ground-truth lines N1 and RA by the number of detected lines N2 (Eq. 3), so a system that outputs many more line segments than the ground truth holds gets a low RA at unchanged DR. [s1]
- Example of such a gap in FEST: the CV-Group system has DR 0.87 and RA 0.18 on Latin 2; the report does not say what caused it. [s3]
- The definition is per image ("For a given image"); how M, N1 and N2 are combined over the pages of a manuscript (pooled counts or mean of per-page scores) is not stated. [s1] [s5]
- FM in Table 2 is not always recoverable from the printed DR and RA averages: for CV-Lab the table prints DR 0.720, RA 0.470 and FM 0.601, while the mean of its three per-manuscript FM values in Table 1 (0.56, 0.49, 0.64) is 0.563 (scout arithmetic). [s3]
- The MatchScore here is an intersection over union of point sets; the Line IU of the same report matches lines by pixel precision and recall instead, so the two "matched line" counts differ. [s1]

## Which datasets use it
- U-DIADS-TL in the ICDAR 2025 FEST competition (reported, not the ranking metric). [s1] [s3]
- The report cites the ICFHR 2010 handwriting segmentation contest (ref. [4]) as one origin of its metrics; usage and threshold there are not verified by this card. [s1] [s4]
