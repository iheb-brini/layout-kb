---
id: metric/match-table-f-measure
type: metric
title: Match-score-table F-measure (detection rate / recognition rate, one2one / one2many / many2one)
aliases: ["DR/RR F-measure", "pixel-level evaluation framework", "PLEF", "MatchScore F-measure", "ICDAR 2003 page segmentation F-measure"]
blocks: [B0, B3]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 5.2 p. 109:24, Sec. 5.2.1 p. 109:25, Eq. (4)-(7), Sec. 5.2.3 p. 109:27. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, metric/line-f-measure, metric/prima-measure]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey that restates the formulas from refs [9], [69], [93]; the ICDAR 2003 page segmentation competition (ref [9], lead L-000040) should append the primary definition [s1]

## Definition

- Pixel-level evaluation: counts pixel matches between segmentation results and ground truth, possibly using foreground pixels of image I only (Sec. 5.2.1, p. 109:25) [s1]
- Match score table, Eq. (4): MS(i, j) = α · T(G_j ∩ R_i ∩ I) / T((G_j ∪ R_i) ∩ I), where T counts pixels and α = 1 if the entity labels agree, else 0 (Sec. 5.2.1, p. 109:25) [s1]
- From the table, one2one, one2many and many2one match counts are derived (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (5): DR = w1·one2one/N + w2·one2many/N + w3·many2one/N, with N the number of ground-truth elements (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (6): RR = w4·one2one/M + w5·one2many/M + w6·many2one/M, with M the number of segmented elements (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (7): F = 2·DR·RR / (DR + RR); weights w1-w6 are predefined per analysis objective (Sec. 5.2.1, p. 109:25) [s1]

## Reference implementation

- None named in the survey (Sec. 5.2.1, p. 109:25) [s1]

## Known pitfalls

- The survey writes DR ≈ precision and RR ≈ recall, but by Eq. (5)-(6) DR is normalised by ground-truth count and RR by result count, the opposite of the usual mapping; check the primary source (Sec. 5.2.1, p. 109:25) [s1]
- The survey's summary calls pixel-based evaluation rigid, without in-depth error analysis (Sec. 5.2.3 summary, p. 109:27) [s1]
- Weights w1-w6 change the score; reported values are not comparable unless the weights match (Sec. 5.2.1, p. 109:25) [s1]

## Datasets that use it

- The survey says the metric is used in several studies and competitions [9, 47, 67, 117, 118], without naming datasets (Sec. 5.2.1, p. 109:25) [s1]
