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
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s2
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 4.5 pp. 37-38. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://web.archive.org/web/20160408210141id_/http://haralick.org/conferences/geometric_logical.pdf   # s3
    where: "paper/doi-10-1109-cvpr-1994-323855 (Haralick, CVPR 1994, pp. 385-390), Wayback copy of the author scan, image only, sha256 7ff84c31...b0a5; locations are PDF pages 1-6 (no printed page numbers). Read 2026-12-19 (added by L-000101)."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/xy-cut, concept/whitespace-analysis, paper/s2-10885035, paper/doi-10-1109-cvpr-1994-323855]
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

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 quote three differing definitions of Manhattan layout: Baird [38] (isolated convex blocks partitioned by horizontal and vertical line segments through white space), O'Gorman [29] (blocks separable by vertical and horizontal cuts), Haralick [2] (all regions rectangular, same orientation, each pair disjoint or nested) (Sec. 4.5, p. 38) [s2]
- They therefore avoid the term and use four groups: decomposable by horizontal and vertical cuts (xy-cut); partitionable into rectangular blocks; regions enclosable by right polygons (orthogonal polygons without holes); freely shaped (Sec. 4.5, p. 38; footnote 3) [s2]
- Tables 3-7 tag each reviewed algorithm with one of these layout groups (Tables 3-7, pp. 40-44) [s2]

## Note from paper/doi-10-1109-cvpr-1994-323855 (scout, L-000101, 2026-12-19)

- Primary text of the Haralick definition quoted by Cattoni et al.: a Manhattan page layout has all regions rectangular and in the same orientation, so after rotation every side is horizontal or vertical (Sec. 2, PDF p. 2) [s3]
- In addition, each pair of rectangles is either mutually exclusive or one contains the other (Sec. 2, PDF p. 2) [s3]
- The definition is stated inside a formalism where regions may also be circles, ellipses, squares or polygons (Table 1, PDF p. 2) [s3]
