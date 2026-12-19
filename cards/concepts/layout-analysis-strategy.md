---
id: concept/layout-analysis-strategy
type: concept
title: Layout analysis strategies (bottom-up, top-down, hybrid)
aliases: ["bottom-up layout analysis", "top-down layout analysis", "hybrid layout analysis", "page segmentation strategy"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 2.2 p. 109:4, Sec. 4 p. 109:12 (Fig. 8), Sec. 4.2-4.4 pp. 109:13-109:19, Sec. 4.6 pp. 109:20-109:21, Fig. 12(a) p. 109:23, Sec. 6 p. 109:29. Read 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2003015.pdf   # s2
    where: "paper/doi-10-1117-12-476326 (Mao, Rosenfeld & Kanungo 2003, Proc. SPIE 5010), author PDF hosted by NLM LHNCBC, 11 PDF pages, locations are PDF pages: Sec. 2 p. 2 (Sec. 2 starts on PDF p. 2; page corrected by curator L-000089). Read 2026-12-19."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s3
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 4 p. 17, footnote 2 p. 17, Fig. 1 p. 16. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
links: [paper/doi-10-1145-3355610, concept/xy-cut, concept/rlsa, concept/docstrum, concept/voronoi-page-segmentation, concept/whitespace-analysis, concept/document-layout-types, paper/doi-10-1117-12-476326, paper/s2-10885035]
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

## Note added 2026-12-19 (scout, L-000041): Mao, Rosenfeld & Kanungo 2003

- The same three-way split (top-down, bottom-up, hybrid) for physical layout analysis algorithms (Sec. 2, p. 2) [s2]
- Top-down: start from the whole image and split it iteratively until a criterion is met (Sec. 2, p. 2) [s2]
- Bottom-up: start from pixels, cluster them into connected components such as characters, then into words, lines or zones (Sec. 2, p. 2) [s2]
- Hybrid: a mix of the two (Sec. 2, p. 2) [s2]
- Bottom-up examples given: Docstrum (O'Gorman), Voronoi diagram (Kise et al.), run-length smearing (Wahl et al.), Jain and Yu, Fletcher and Kasturi (Sec. 2, p. 2) [s2]
- Top-down examples: X-Y cut (Nagy et al.), shape-directed covers (Baird et al.); hybrid: split-and-merge (Pavlidis and Zhou) (Sec. 2, p. 2) [s2]
- RLSA is classed as bottom-up here, while BinMakhashen & Mahmoud 2019 list RLSA under top-down (Mao et al. Sec. 2, p. 2; BinMakhashen & Mahmoud Sec. 4.3, p. 109:17) [s2] [s1]
- Most of these algorithms, per the survey, create no hierarchical description and give no way to estimate parameters from ground truth (Sec. 2, p. 2) [s2]

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 define bottom-up (group pixels into words, lines, paragraphs), top-down (split the page recursively, usually with high-level structural knowledge) and hybrid (both) (footnote 2, p. 17) [s3]
- They call this split 'somewhat forced', noting the same algorithm is sometimes assigned to different classes by different authors, and replace it with a taxonomy by objective and technique (Sec. 4, p. 17; Fig. 1, p. 16) [s3]
