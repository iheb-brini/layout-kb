---
id: concept/whitespace-analysis
type: concept
title: Whitespace (background structure) analysis
aliases: ["background structure analysis", "whitespace cover", "white streams", "maximal empty rectangles"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23, author preprint: Sec. 1 p. 1, Sec. 2 pp. 2-4, Sec. 4 pp. 10-11, refs p. 12. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s2
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 4.3.4 p. 109:18, Sec. 4.4 p. 109:19. Read 2026-12-19. Secondary source."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/1998_2003-breuel-icdar.pdf   # s3
    where: "paper/doi-10-1109-icdar-2003-1227629 (Breuel ICDAR 2003), author copy on DFKI site: Abstract p. 1, Sec. 1 p. 1, Sec. 2.4 p. 3. Read 2026-12-19."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s4
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, ICDAR 2009), author's copy: Sec. 1 PDF p. 1, Sec. 2 PDF pp. 1-2, Sec. 10 PDF p. 5. Read 2026-12-19."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s5
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 4.1.4 pp. 21-22, Sec. 4.2.4 p. 26, Tables 4-5 pp. 41-42. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://hal.science/hal-01388088/document   # s6
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript, printed manuscript pages (PDF page = printed + 1) and manuscript line numbers: Sec. 3.1 pp. 7-8 l. 172-174, Sec. 4.3 p. 12 l. 292-296, Sec. 6.1 pp. 20-21 l. 520-528. Read 2026-12-19. Secondary source (survey)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s7
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR1995_Antonacopoulos_WhiteTiles.pdf   # s8
    where: "paper/doi-10-1109-icdar-1995-602119 (Antonacopoulos & Ritchings, ICDAR 1995), authors' copy on the PRImA site, printed pp. 1132-1135: Sec. 2 p. 1133, Sec. 4 p. 1134. Read 2026-12-19 (added by L-000098)."
links: [paper/doi-10-1007-3-540-45869-7-23, method/whitespace-cover-branch-and-bound, method/constrained-line-finding, paper/doi-10-1145-3355610, paper/doi-10-1109-icdar-2003-1227629, method/oriented-whitespace-rectangles, paper/doi-10-1109-icdar-2009-257, method/tesseract-tab-stop-layout, paper/s2-10885035, paper/doi-10-1016-j-patcog-2016-10-023, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors, paper/doi-10-1109-icdar-1995-602119, method/white-tile-region-classification]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from one paper (scout, L-000034); other whitespace papers should append their own definitions and sources [s1]

## Definition

- Layout analysis by analysing the background (whitespace) of a page rather than its foreground content; listed by Breuel as one family of geometric layout analysis next to smearing, projection profiles (recursive X-Y cuts) and texture-based analysis (Sec. 1, p. 1) [s1]
- A common representation is a rectangular cover of the background, which Breuel, citing Baird et al. [2], calls computationally convenient and compact (Sec. 1, p. 1); in his formulation the cover is made of maximal empty rectangles among obstacle rectangles that are usually connected-component boxes (Abstract, p. 1; Sec. 2.1, p. 2) [s1]
- Earlier work named there: Trincklin 1984, Baird et al. 1990 (shape-directed covers), Pavlidis & Zhou 1991 (white streams), Ittner & Baird 1993, Baird 1994, Kise et al. 1998 (area Voronoi diagram) (Sec. 1, p. 1; refs [1], [2], [8], [9], [12], [13], p. 12) [s1]

## Why it matters for layout

- Column separators (gutters) can be found as tall whitespace rectangles, and may be enough to drive text line finding without a full region segmentation (Sec. 1, p. 2; Sec. 4, p. 11) [s1]
- Pitfall stated by Breuel: wide whitespace rectangles between paragraphs are unreliable; shape-only evaluation functions fail on heterogeneous collections (Sec. 4, p. 10) [s1]

## Related methods / metrics

- `method/whitespace-cover-branch-and-bound` (Sec. 2, pp. 2-4) [s1]
- `method/constrained-line-finding` uses whitespace rectangles as obstacles (Sec. 3.1, p. 5) [s1]

## Canonical sources

- Breuel, Two Geometric Algorithms for Layout Analysis (title, p. 1); venue and year are on `paper/doi-10-1007-3-540-45869-7-23`, not on this preprint [s1]

## Note from paper/doi-10-1145-3355610 (scout, L-000002, 2026-12-19)

- A 2019 survey classes whitespace analysis as top-down: it finds regions isolated by background on all sides, assuming all foreground regions are separated by whitespace (Sec. 4.3.4, p. 109:18) [s2]
- It can be formulated as maximising white rectangles in each direction, citing [10], [126], [144] (Sec. 4.3.4, p. 109:18) [s2]
- Suited to regular, structured layouts with clear whitespace separation, citing [28] (Breuel 2003, "High performance document layout analysis", SDIUT; not the ICDAR 2003 rectangles paper); combined with X-Y cut in [85] (Krishnamoorthy, Nagy, Seth, Viswanathan 1993) (Sec. 4.3.4, p. 109:18; refs p. 109:30, 109:33) [s2]
- Trade-off: faster region segmentation than connected-component analysis because it works on the background, but less precise on irregular layouts (Sec. 4.4, p. 109:19) [s2]

## Note from paper/doi-10-1109-icdar-2003-1227629 (scout, L-000038, 2026-12-19)

- Breuel 2003 names three families of background analysis: morphological smearing, Voronoi/distance-transform approaches, and maximal rectangular whitespace regions (Sec. 1, p. 1) [s3]
- Rectangles suit background description because text regions are usually near-rectangular, so the background is the union of a small number of whitespace rectangles (Sec. 1, p. 1) [s3]
- Pitfall: axis-aligned whitespace rectangles fail on pages rotated even slightly, since long gutters can be very narrow; `method/oriented-whitespace-rectangles` searches over orientation instead of deskewing first (Sec. 1, p. 1) [s3]
- Many locally maximal whitespace rectangles are not meaningful; meaningful ones have foreground components close to their sides (Sec. 2.4, p. 3) [s3]

## Note from paper/doi-10-1109-icdar-2009-257 (scout, L-000039, 2026-12-19)

- Smith 2009 counts whitespace analysis [5-7] (Baird et al. 1990, Pavlidis & Zhou 1992, Breuel 2002) as a third family next to bottom-up and top-down methods; it finds column gaps bottom-up by looking for white rectangles, and "mostly" still fails on non-rectangular regions (Sec. 1, PDF p. 1) [s4]
- Stated weaknesses of white rectangles: background noise or background images break them, and their ends run on into perpendicular whitespace, so they do not match the region ends (Sec. 2, PDF p. 1) [s4]
- `method/tesseract-tab-stop-layout` replaces the search for the space between columns with a search for the tab-stops marking column edges (Sec. 2, PDF p. 2; Sec. 10, PDF p. 5) [s4]

## Open questions

- Curator check (L-000061, 2026-12-19): the line naming the canonical source said "DAS 2002", which the preprint [s1] does not state; the venue now points to the paper card. The rectangular-cover line was re-located (the connected-component detail is in Sec. 2.1, p. 2, not Sec. 1). Card left `found`; re-check after these fixes.
- Curator re-check (L-000410, 2026-12-19): every claim line checked against s1-s8; all hold. Three locations made exact: Cattoni's Baird refs [44, 45] are named in Sec. 4.1.4 (p. 21) as well as next to Fig. 1; Eskenazi l. 172 is on printed p. 7, l. 173-174 on p. 8; the ICPR 2006 '1600 pages' sentence is on PDF p. 3. s6 was read from the Wayback copy of the same HAL URL (snapshot 20240413162250), because HAL served a bot check. Set `verified`.

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 group 'analysis of the background structure' as its own technique, for text segmentation (Baird [44, 45]) and page segmentation (Normand & Viard-Gaudin [62]; Kise et al. [63]) (Fig. 1 and text, p. 16; Sec. 4.1.4, p. 21) [s5]
- Baird: filter components too small or large to be text, deskew, enumerate all maximal white rectangles, rank them by area and aspect ratio; the top N cover the background and the uncovered regions are the blocks; larger N gives finer approximations; needs only a rough text-size range (Sec. 4.1.4, pp. 21-22) [s5]
- Normand & Viard-Gaudin: a 2D extension of RLSA; each background pixel gets the size of the largest octagonal structuring element that fits; thresholding at decreasing values builds a tree whose selected nodes are the blocks; automatic node selection remains open (Sec. 4.2.4, p. 26) [s5]
- Kise et al.: thin the background and keep chains forming loops around blocks, filtering chains by distance to foreground and a 'difference of average line widths'; thresholds depend on document spacing, and wide word gaps (titles) cause errors (Sec. 4.2.4, p. 26) [s5]

## Note from paper/doi-10-1016-j-patcog-2016-10-023 (scout, L-000094, 2026-12-19)

- Eskenazi et al. 2017 put white space analysis under straight-line identification (group one), where the 'lines' may be invisible white-space alignments (Sec. 3.1, pp. 7-8, l. 172-174; Fig. 3) [s6]
- Chen, Yin & Liu [49] group connected components into horizontal chains, then group the white spaces between chains vertically into column separators; good for text, not graphics; won the two ICDAR 2013 segmentation competitions [12, 13] (Sec. 4.3, p. 12, l. 292-296) [s6]
- Also used inside hybrids: MHS (Tran et al., ICDAR 2015 complex-layout competition winner) and Barlas et al. [112] (Sec. 6.1, pp. 20-21, l. 520-528) [s6]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Baird's whitespace analysis (ref. [2], 'Background structure in document images', 1994) evaluated on all 1600 UW-III pages with `metric/pixel-correspondence-errors` (Sec. 4, pp. 2-3; refs, p. 4) [s7]
- Modified zone ground truth (19960 zones): 19501 segmented zones, To = 6341, Tu = 7716, Cm = 114, Cf = 8658 (Table 3, p. 4) [s7]
- Authors' reading: sensitive to the stopping rule; early stopping gives undersegmentation, late stopping oversegmentation (Sec. 4, p. 3) [s7]

## Note from paper/doi-10-1109-icdar-1995-602119 (scout, L-000098, 2026-12-19)

- Antonacopoulos & Ritchings view the page background as an irregular net around the printed regions; rebuilding the net identifies the regions as its holes, with no assumption on region shape (Sec. 2, p. 1133) [s8]
- The net is described by white tiles, each "the widest area of white space that can be represented by a rectangle"; segmentation itself is in their ICPR 1994 paper (ref. [1]) (Sec. 2, p. 1133) [s8]
- Tiles inside regions, not used for segmentation, are reused for region classification; see `method/white-tile-region-classification` (Sec. 2, p. 1133; Sec. 4, p. 1134) [s8]
