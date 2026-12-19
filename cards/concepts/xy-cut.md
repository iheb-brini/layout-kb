---
id: concept/xy-cut
type: concept
title: X-Y cut (recursive projection-profile page segmentation)
aliases: ["XY-cut", "X-Y cut", "recursive X-Y cut", "RXYC"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.3.3 p. 109:18, Sec. 4.3.4 p. 109:18, refs [40] [74] [85] [105] [142] [157] pp. 109:31-109:36. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/whitespace-analysis]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). The originating paper, Nagy & Seth 1984, is lead L-000003 and should append the primary definition [s1]

## Definition

- A top-down method that uses projection profiles to decide where to cut a page into blocks; attributed by the survey to Nagy et al. [105] (Sec. 4.3.3, p. 109:18) [s1]
- Ref [105] as printed: George Nagy and Sharad Seth, 1984, "Hierarchical representation of optically scanned documents", International Conference on Pattern Recognition, pp. 347-349 (refs, p. 109:33) [s1]

## Why it matters for layout

- Suited to structured layouts with fixed text regions and line spacing (Sec. 4.3.3, p. 109:18) [s1]
- Depends heavily on clean images without border noise, citing Shafait & Breuel 2011 [142] (Sec. 4.3.3, p. 109:18) [s1]

## Related methods / metrics

- Variants named: heuristic-based [40]; cuts from projections of bounding boxes (Ha, Haralick & Phillips 1995 [74]); edit-cost-guided segmentation [157] (Sec. 4.3.3, p. 109:18) [s1]
- Combined with whitespace analysis in [85] (Sec. 4.3.4, p. 109:18) [s1]

## Canonical sources

- Nagy & Seth 1984, ICPR (ref [105], p. 109:33) [s1]
