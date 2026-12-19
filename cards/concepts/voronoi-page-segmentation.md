---
id: concept/voronoi-page-segmentation
type: concept
title: Voronoi-diagram page segmentation
aliases: ["area Voronoi diagram segmentation", "Voronoi-based layout analysis", "Kise Voronoi"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.2.4 p. 109:16, Sec. 4.2.5 pp. 109:16-109:17, refs [1] [2] p. 109:29, refs [81] [83] p. 109:33. Read 2026-12-19."
  - url: https://www.ipol.im/pub/art/2026/591/article.pdf   # s2
    where: "paper/doi-10-5201-ipol-2026-591 (Gardella & Ramirez, IPOL 16 (2026) pp. 113-137), full PDF read 2026-12-19: Sec. 2.1-2.3 pp. 115-116, Sec. 3 p. 116, Sec. 3.6 p. 119, Sec. 6.2 p. 133, Sec. 7 p. 135. Article page numbers."
  - url: https://hal.science/hal-01388088/document   # s3
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript, printed manuscript pages (PDF page = printed + 1) and manuscript line numbers: Sec. 3 p. 7 l. 151-153, Sec. 5.1.1 p. 13 l. 317-322, ref [120] p. 40. Read 2026-12-19. Secondary source (survey)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s4
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/docstrum, paper/doi-10-5201-ipol-2026-591, method/area-voronoi-segmentation, paper/doi-10-1016-j-patcog-2016-10-023, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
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

- Kise, Sato & Iwata 1998, "Segmentation of page images using the area Voronoi diagram", CVIU 70(3), 370-382 (ref [81], p. 109:33) [s1]
- Kise, Sato & Matsumoto 1997, "Document image segmentation as selection of Voronoi edges", DIA workshop, DOI 10.1109/DIA.1997.627089 (ref [83], p. 109:33) [s1]

## Note added 2026-12-19 (scout, L-000062)

Definition from an open re-description of Kise, Sato & Iwata 1998 (`paper/doi-10-5201-ipol-2026-591`); the 1998 original is still unread (L-000033 blocked) [s2]

- Point Voronoi diagram: the region of generator pi is the set of points no farther from pi than from any other generator; each region is a convex polygon bounded by "ridges" (the original calls them Voronoi edges) (Sec. 2.1, p. 115; footnote 2) [s2]
- Area Voronoi diagram: the same with components as generators, using distance from a point to the nearest point of a component (Sec. 2.2, p. 115, Eq. 3-4) [s2]
- Approximation used in practice: sample component border points, build the point Voronoi diagram, delete ridges between points of the same component (Sec. 2.3, pp. 115-116) [s2]
- In Kise's method, connected components are the generators and ridges are candidate boundaries of document parts; segmentation keeps the ridges that are real boundaries (Sec. 3, p. 116) [s2]
- Full algorithm, parameters and implementation choices: see `method/area-voronoi-segmentation` (Sec. 3, pp. 116-120) [s2]
- Handling non-Manhattan layouts with irregular boundaries is named by the IPOL authors as a main strength of the method (Sec. 6.2, p. 133) [s2]
- The IPOL authors found strong sensitivity to parameters and no single default set that works in all cases (Sec. 7, p. 135) [s2]

## Note from paper/doi-10-1016-j-patcog-2016-10-023 (scout, L-000094, 2026-12-19)

- Eskenazi et al. 2017 class Voronoi as group two ('parameter constrained'): versatile, but parameters depend on document style (font size, noise, connected-component size distribution) (Sec. 3, p. 7, l. 151-153) [s3]
- Original Voronoi cited as Kise, Sato & Iwata, CVIU 70(3), 1998 (ref [120], p. 40) [s3]
- Voronoi++ (Agrawal & Doermann [55]) adapts the Voronoi parameters to the local spatial context (Sec. 5.1.1, p. 13, l. 317-318) [s3]
- CVS [56], a fuzzy version with hypothesis and validation by distance and texture-similarity contexts, evaluated on 350 documents with 5 evaluation schemes, reported to outperform Voronoi and Voronoi++ (Sec. 5.1.1, p. 13, l. 318-322) [s3]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Kise et al.'s area-Voronoi method (ref. [10]) evaluated on all 1600 UW-III pages with `metric/pixel-correspondence-errors`; numbers on `method/area-voronoi-segmentation` (Sec. 4, p. 2; Table 3, p. 4) [s4]
