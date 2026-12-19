---
id: concept/voronoi-page-segmentation
type: concept
title: Voronoi-diagram page segmentation
aliases: ["area Voronoi diagram segmentation", "Voronoi-based layout analysis", "Kise Voronoi"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.2.4 p. 109:16, Sec. 4.2.5 pp. 109:16-109:17, refs [1] [2] [81] [83] pp. 109:29, 109:32. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/docstrum]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). Kise, Sato & Iwata 1998 is lead L-000033 (blocked: no full text) and should append the primary definition [s1]

## Definition

- Bottom-up: a Voronoi diagram is built from connected components, and segmentation selects Voronoi edges by two features, distance and area ratio (Kise's method [81], [83]) (Sec. 4.2.4, p. 109:16) [s1]
- Makes no assumption about layout shape and can describe borders of arbitrary regions (Sec. 4.2.4, p. 109:16) [s1]
- Delaunay triangulation, the dual of the Voronoi diagram, is listed as a separate bottom-up family (Sec. 4.2.5, pp. 109:16-109:17) [s1]

## Why it matters for layout

- Drawback named: using component centroids as Voronoi points, though components are in general non-convex; two-point representations proposed in [2], [35], [96] (Sec. 4.2.4, p. 109:16) [s1]
- Multiple Voronoi neighbours make region extraction imprecise with multi-sized text (Sec. 4.2.4, p. 109:16) [s1]
- Building the diagram is computationally expensive, especially on high-resolution images [174] (Sec. 4.2.4, p. 109:16) [s1]

## Related methods / metrics

- Voronoi++ combines Docstrum and Voronoi (Agrawal & Doermann 2009 [1]) (Sec. 4.2.4, p. 109:16; ref [1], p. 109:29) [s1]

## Canonical sources

- Kise, Sato & Iwata 1998, "Segmentation of page images using the area Voronoi diagram", CVIU 70(3), 370-382 (ref [81], p. 109:32) [s1]
- Kise, Sato & Matsumoto 1997, "Document image segmentation as selection of Voronoi edges", DIA workshop, DOI 10.1109/DIA.1997.627089 (ref [83], p. 109:32) [s1]
