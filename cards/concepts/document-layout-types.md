---
id: concept/document-layout-types
type: concept
title: Document layout types (rectangular, Manhattan, non-Manhattan, overlapping)
aliases: ["Manhattan layout", "non-Manhattan layout", "layout taxonomy", "Kise layout categories"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 2.1 pp. 109:2-109:3, Fig. 1 p. 109:3, Sec. 4.6 p. 109:20, Fig. 12(d) p. 109:23, ref [82] p. 109:32. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/xy-cut, concept/whitespace-analysis]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey that cites Kise 2014 (ref [82]); Kise's chapter is proposed as lead L-000002-2 and should append the original list [s1]

## Definition

- According to Kise [82], printed documents fall into six types: rectangular, Manhattan, non-Manhattan, multi-column Manhattan, horizontal overlapping, diagonal overlapping (Sec. 2.1, p. 109:2) [s1]
- The survey's own six categories in Fig. 1: regular, Manhattan-based, non-Manhattan, multi-column Manhattan, arbitrary complex, overlapping horizontally and diagonally (Fig. 1 caption, p. 109:3) [s1]
- Regular: large rectangular text in one or more columns, one paragraph per column (Sec. 2.1, p. 109:3) [s1]
- Manhattan: similar sources with several paragraphs, e.g. technical articles, magazines, memos (Sec. 2.1, p. 109:3) [s1]
- Non-Manhattan: zones of non-rectangular shape (Sec. 2.1, p. 109:3) [s1]
- Overlapping: elements such as text overlap other elements, e.g. through show-through (Sec. 2.1, p. 109:3) [s1]
- Arbitrary (complex): hand- or typewritten pages with several styles, fonts or font sizes (Sec. 2.1, p. 109:3) [s1]

## Why it matters for layout

- The survey says top-down methods work well on regular layouts but need clean, skew-corrected images (Sec. 4.6, p. 109:20) [s1]
- In the survey's sample of 79 studies, 37% handled Manhattan, 35% multi-column and 28% complex layouts (Fig. 12(d), p. 109:23) [s1]

## Related methods / metrics

- `concept/xy-cut` and `concept/whitespace-analysis` are described as suited to structured layouts (Sec. 4.3.3-4.3.4, p. 109:18) [s1]
- `concept/voronoi-page-segmentation` is described as making no assumption about layout shape (Sec. 4.2.4, p. 109:16) [s1]

## Canonical sources

- Kise 2014, "Page segmentation techniques in document analysis", Handbook of Document Image Processing and Recognition, pp. 135-175 (ref [82], p. 109:32) [s1]
