---
id: concept/docstrum
type: concept
title: Docstrum (document spectrum)
aliases: ["Docstrum", "document spectrum"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 3.1 p. 109:7, Sec. 4.2.1 p. 109:13, Sec. 4.2.4 p. 109:16, ref [111] p. 109:34. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/voronoi-page-segmentation]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). The originating paper is lead L-000004 (blocked: no full text); it should append the primary definition when the owner provides the file [s1]

## Definition

- A bottom-up, connected-component method that groups components in a polar structure (distance and angle) to derive the segmentation (Sec. 4.2.1, p. 109:13) [s1]
- Ref [111] as printed: L. O'Gorman, 1993, "The document spectrum for page layout analysis", IEEE TPAMI 15(11), 1162-1173 (refs, p. 109:34) [s1]

## Why it matters for layout

- Described as one of the earliest successful bottom-up algorithms; covers a wide range of layouts but was tested on printed documents (Sec. 4.2.1, p. 109:13) [s1]
- Its nearest-neighbour angle histogram is also cited for skew estimation, with the remark that the estimate may lack precision (Sec. 3.1, p. 109:7) [s1]

## Related methods / metrics

- Voronoi++ (Agrawal & Doermann 2009 [1]) combines Docstrum and Voronoi features (Sec. 4.2.4, p. 109:16) [s1]

## Canonical sources

- O'Gorman 1993, IEEE TPAMI (ref [111], p. 109:34) [s1]
