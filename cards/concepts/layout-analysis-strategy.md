---
id: concept/layout-analysis-strategy
type: concept
title: Layout analysis strategies (bottom-up, top-down, hybrid)
aliases: ["bottom-up layout analysis", "top-down layout analysis", "hybrid layout analysis", "page segmentation strategy"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 2.2 p. 109:4, Sec. 4 p. 109:12 (Fig. 8), Sec. 4.2-4.4 pp. 109:13-109:19, Sec. 4.6 pp. 109:20-109:21, Fig. 12(a) p. 109:23, Sec. 6 p. 109:29. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/xy-cut, concept/rlsa, concept/docstrum, concept/voronoi-page-segmentation, concept/whitespace-analysis, concept/document-layout-types]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from one survey (scout, L-000002) [s1]

## Definition

- Bottom-up: starts from small elements (pixels, connected components), merges homogeneous elements into larger zones until stopping conditions are met; usually computes its parameters from the data (Sec. 2.2, p. 109:4) [s1]
- Top-down: starts from large regions (e.g. the whole page) and splits them into smaller zones (e.g. text columns) by homogeneity rules until no further split or a stopping condition (Sec. 2.2, p. 109:4) [s1]
- Hybrid: integrates bottom-up and top-down strategies (Sec. 2.2, p. 109:4; Sec. 4.4, p. 109:18) [s1]
- Bottom-up families in the survey's taxonomy: connected components, texture, machine learning, Voronoi, Delaunay triangulation (Sec. 4.2, p. 109:13; Fig. 8, p. 109:12) [s1]
- Top-down families: texture-based, RLSA, projection profile (incl. X-Y cut), whitespace analysis (Sec. 4.3, p. 109:17) [s1]
- The survey classes all machine-learning DLA as bottom-up because it works from pixel intensities or pixel features (Sec. 4.2.3, p. 109:14) [s1]
- Deep-learning pipelines with added clustering or cleaning are counted as post-processing, not hybrid (Sec. 4.6, p. 109:20) [s1]

## Why it matters for layout

- In the survey's non-exhaustive sample of 79 studies: bottom-up 61%, top-down 29%, hybrid 6%, other 4% (Sec. 4.6, pp. 109:20-109:21; Fig. 12(a), p. 109:23) [s1]
- Trade-offs stated: whitespace analysis (top-down) can segment regions faster than connected-component analysis (bottom-up) but may lose precision on irregular layouts; connected components handle element extraction better but struggle with touching text (Sec. 4.4, p. 109:19) [s1]
- The survey states bottom-up analysis takes longer than top-down (Sec. 6, p. 109:29) [s1]

## Related methods / metrics

- `concept/docstrum`, `concept/voronoi-page-segmentation` (bottom-up); `concept/rlsa`, `concept/xy-cut`, `concept/whitespace-analysis` (top-down) (Sec. 4.2-4.3, pp. 109:13-109:18) [s1]

## Canonical sources

- BinMakhashen & Mahmoud 2019, Sec. 2.2 and Sec. 4 (pp. 109:4, 109:12-109:21) [s1]
