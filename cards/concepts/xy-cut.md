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
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.3.3 p. 109:18, Sec. 4.3.4 p. 109:18, refs [40] [74] [85] [105] [142] [157] pp. 109:31-109:36 ([40] p. 109:31, [74] p. 109:32, [85] p. 109:33, [105] p. 109:34, [142] p. 109:35, [157] p. 109:36). Read 2026-12-19."
  - url: https://web.archive.org/web/20261202141609id_/https://digitalcommons.unl.edu/cgi/viewcontent.cgi?context=cseconfwork&article=1292   # s2
    where: "paper/s2-59683040 (Nagy & Seth, ICPR 1984, Proceedings Vol. 1), scanned PDF via Wayback snapshot of UNL Digital Commons; printed pp. 347-349 = PDF pp. 3-5. Read from page images 2026-12-19 (added by L-000003)."
  - url: https://api.crossref.org/works?query.bibliographic=Recursive+X-Y+cut+using+bounding+boxes+of+connected+components+Ha+Haralick+Phillips   # s3
    where: "Crossref top hit, fetched 2026-12-19: DOI 10.1109/icdar.1995.602059, title 'Recursive X-Y cut using bounding boxes of connected components', authors Jaekyu Ha, R.M. Haralick, I.T. Phillips, container 'Proceedings of 3rd International Conference on Document Analysis and Recognition', page 952-955, issued date empty. Metadata only; full text not read (added by L-000003)."
  - url: https://www.haralick.org/conferences/71280952.pdf   # s4
    where: "paper/doi-10-1109-icdar-1995-602059 (Ha, Haralick & Phillips, ICDAR '95), copy of the publisher PDF on Haralick's site, printed pp. 952-955. Read in full 2026-12-19 (added by L-000036)."
  - url: https://web.archive.org/web/20251128074043id_/https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1036&context=csearticles   # s5
    where: "paper/doi-10-1109-34-221173 (Krishnamoorthy, Nagy, Seth & Viswanathan, IEEE TPAMI 15(7) 1993), Wayback copy of the UNL Digital Commons PDF, printed pp. 737-747 = PDF pp. 2-12. Read in full 2026-12-19 (added by L-000065)."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s6
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 4.2.2 pp. 23-24, Table 5 p. 42, refs [54] p. 61, [84] p. 64. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s7
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
  - url: https://hal.science/hal-01388088/document   # s8
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript, printed manuscript pages (PDF page = printed + 1) and manuscript line numbers: Sec. 1 p. 2 l. 16-17, ref [3] p. 32, Sec. 3 p. 7 l. 148-151. Read 2026-12-19. Secondary source (survey)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/5012_Shafait-xycut-PAMI.pdf   # s9
    where: "paper/doi-10-1109-tpami-2010-194 (Shafait & Breuel, IEEE TPAMI 33(4) 2011, pp. 846-851), author manuscript on the DFKI site, sha256 b4244b44...dd17; manuscript pages 1-7. Read 2026-12-19 (added by L-000095)."
  - url: https://www.haralick.org/journals/Liang_2001_Computer-Vision-and-Image-Understanding.pdf   # s10
    where: "paper/doi-10-1006-cviu-2001-0933 (Liang, Phillips & Haralick, CVIU 84, 2001, pp. 144-159), publisher-typeset PDF on Haralick's site, sha256 95b0db7b...c5f1; printed page numbers. Read 2026-12-19 (added by L-000096)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s11
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/whitespace-analysis, paper/s2-59683040, paper/doi-10-1109-icdar-1995-602059, paper/doi-10-1109-34-221173, method/syntactic-xy-tree-segmentation, paper/s2-10885035, paper/doi-10-1109-34-910877, paper/doi-10-1016-j-patcog-2016-10-023, paper/doi-10-1109-tpami-2010-194, paper/doi-10-1006-cviu-2001-0933, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors, method/xy-cut]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). The originating paper, Nagy & Seth 1984, is lead L-000003 and should append the primary definition [s1]

## Definition

- A top-down method that uses projection profiles to decide where to cut a page into blocks; attributed by the survey to Nagy et al. [105] (Sec. 4.3.3, p. 109:18) [s1]
- Ref [105] as printed: George Nagy and Sharad Seth, 1984, "Hierarchical representation of optically scanned documents", International Conference on Pattern Recognition, pp. 347-349 (refs, p. 109:34) [s1]

## Why it matters for layout

- Suited to structured layouts with fixed text regions and line spacing (Sec. 4.3.3, p. 109:18) [s1]
- Depends heavily on clean images without border noise, citing Shafait & Breuel 2011 [142] (Sec. 4.3.3, p. 109:18) [s1]

## Related methods / metrics

- Variants named: heuristic-based [40]; cuts from projections of bounding boxes (Ha, Haralick & Phillips 1995 [74]); edit-cost-guided segmentation [157] (Sec. 4.3.3, p. 109:18) [s1]
- Ref [74] as printed: Ha, Haralick & Phillips 1995, "Document page decomposition by the bounding-box project", 3rd ICDAR, pp. 1119-1122; not the pp. 952-955 "Recursive X-Y cut" paper (refs, p. 109:32) [s1]
- Combined with whitespace analysis in [85] (Sec. 4.3.4, p. 109:18) [s1]

## Canonical sources

- Nagy & Seth 1984, ICPR (ref [105], p. 109:34) [s1]

## Primary definition (appended 2026-12-19 by scout, L-000003)

- Nagy & Seth 1984 define the "X-Y tree": each node is a rectangle, its successors are rectangles from horizontal partitions ("X-cuts") or from vertical partitions ("Y-cuts") of the parent (p. 347) [s2]
- X-cut-sets and Y-cut-sets alternate strictly level by level; the first subdivision may be either direction; the root is the whole page and the leaves tile it (pp. 347-348) [s2]
- Naming as printed: an X-cut is a horizontal partition, a Y-cut a vertical one; the paper uses "X-cuts", "Y-cuts" and "X-Y tree", not the phrase "X-Y cut" (pp. 347-348) [s2]
- Cut decision: a rectangle is cut along a predetermined direction after examining a number of "pixel vectors" running across its width or height, with possible backtracking, likened to token scanning in a compiler (p. 348) [s2]
- The paper does not use the term "projection profile" (pp. 347-349) [s2]
- Cutting rules are context dependent (e.g. paragraph gaps wider than line gaps) and are organised by a page grammar whose terminal symbols are the final blocks; a block index of H/V cut counts selects the rule for the next cut (p. 348) [s2]
- Stated properties: complete tiling of the page; only rectangles produced; one linear (horizontal or vertical) subdivision per level; unlike quadtrees, independent of the choice of origin; shallower than K-D trees; extendable to three or more dimensions for multi-page documents (p. 348) [s2]
- Stated assumption: most pages are "modular", i.e. can be partitioned into nested rectangles (p. 347) [s2]
- The 1984 paper reports no experiment or numeric result (pp. 347-349) [s2]

## Attribution note (appended 2026-12-19 by scout, L-000003)

- The recursive alternating horizontal/vertical decomposition into an X-Y tree is described in Nagy & Seth, ICPR 1984 (pp. 347-348) [s2]
- "Recursive X-Y cut using bounding boxes of connected components" by Jaekyu Ha, R.M. Haralick and I.T. Phillips is a 3rd ICDAR paper, pp. 952-955, DOI 10.1109/icdar.1995.602059 [s3]
- The survey credits the method to Nagy et al. [105] and lists a bounding-box-projection variant as [74], but its [74] is a different Ha, Haralick & Phillips ICDAR 1995 paper (pp. 1119-1122), not this one (Sec. 4.3.3, p. 109:18; refs, p. 109:32) [s1]
- What the 1995 paper itself claims was not read here (metadata only) [s3]

## Bounding-box variant, Ha, Haralick & Phillips 1995 (appended 2026-12-19 by scout, L-000036)

- The 1995 paper calls the recursive X-Y cut a top-down technique that decomposes a page image recursively into rectangular blocks (Abstract, p. 952) [s4]
- Its description of the "conventional" version: pixel-projection profiles in both directions, a cut at the most prominent valley in either profile, repeated until no sufficiently wide valleys remain (Sec. 3, p. 953) [s4]
- It states Nagy and Seth did not use projection profiles to place cuts and did not detail how to define cuts (Sec. 1, p. 952) [s4]
- Change proposed: project bounding boxes of connected components instead of pixels; a profile value is the number of boxes covering that row or column (Sec. 2.2, Eqs. 2-5, Fig. 1, p. 953) [s4]
- Cut rule: divide at every gap in the profile wider than V_thr ≈ S_dom, the em size of the dominant font; horizontal and vertical divisions alternate at each level; stop when no division is possible (Sec. 3, steps 5-7, pp. 954-955) [s4]
- Its X-Y tree "in a strict sense" excludes background regions, unlike the complete tiling of the 1984 X-Y tree (Sec. 3, p. 954) [s4]
- Pages that are not X-Y cuttable leave complex leaves holding two or more regions, to be split by other methods (Sec. 4, p. 955) [s4]
- Stated speed: about 2 s on average per letter-size 300 dpi page on Sparc-10 workstations (Sec. 4), "within an order of a second" once boxes are obtained (Abstract) (pp. 952, 955) [s4]
- Stated accuracy: "perfect" on over 150 pages of the UW English Document Image Database I under the authors' own X-Y tree definition; no numeric metric (Sec. 4, p. 955) [s4]
- The paper does not state a reading-order rule or a tree-traversal order (pp. 952-955) [s4]

## Syntactic (grammar-driven) X-Y tree, Krishnamoorthy, Nagy, Seth & Viswanathan 1993 (appended 2026-12-19 by scout, L-000065)

- Cuts are placed by parsing the thresholded projection profile of a block (1 if the row sum exceeds a threshold, 0 otherwise) with a context-free "block grammar" (Sec. II, p. 739) [s5]
- Cut direction alternates level by level, and the grammar for each sub-block depends on the label its parent parse assigned (Sec. II, p. 738) [s5]
- An X-Y tree node may have any number of children; X-Y decompositions are a vanishing fraction of all rectangle tilings but cover almost all technical page structures, per the authors (Sec. I, p. 737) [s5]
- The paper names two kinds of X-Y tree: a "logical" one whose blocks are meaningful entities, and a "transition-cut" one with a cut at every 0-1 and 1-0 profile transition (Sec. III, p. 745) [s5]
- It states the X-Y tree approach is extremely sensitive to skew (Sec. II-A, p. 739) [s5]
- Method card: `method/syntactic-xy-tree-segmentation` [s5]

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 call it Recursive X-Y Cuts (RXYC) and cite Nagy & Seth 1984 [54] and Nagy, Seth & Stoddard 1985 [84] (Sec. 4.2.2, p. 23) [s6]
- As described: clean, deskewed binary input; recursive split into rectangular blocks forming a tree; horizontal and vertical projection profiles computed alternately; cuts at profile valleys wider than a threshold, which may vary by recursion level and document class (Sec. 4.2.2, p. 23) [s6]
- A priori information is needed especially for the stop criterion; suitable only for layouts decomposable by a sequence of horizontal and vertical subdivisions (Sec. 4.2.2, p. 23) [s6]
- Uses named: Wang & Srihari [55] chose RXYC over RLSA for newspapers; Nagy et al. [56, 57] combine it with functional labelling; Sylwester & Seth [58] give a trainable variant (Sec. 4.2.2, pp. 23-24) [s6]

## Note from paper/doi-10-1109-34-910877 (scout, L-000091, 2026-12-19)

- Mao & Kanungo 2001 implemented X-Y cut after Nagy et al. 1992 as a tree-based top-down method; it only works on deskewed Manhattan pages with rectangular zones (Sec. 7.1, p. 248; Sec. 8.3, p. 250) [s7]
- Four free parameters, all called sensitive: noise removal thresholds T_X^n {20-250}, T_Y^n {20-200} and widest zero-valley thresholds T_X^C, T_Y^C {20-100} pixels (Sec. 8.2.1, p. 250) [s7]
- Trained optimum (78, 32, 35, 54) pixels; 82.92 ± 1.62% mean textline accuracy on 878 UW-III test pages, lowest of five algorithms; 2.09 s per page (Table 1, p. 251; Table 3, p. 252) [s7]
- Error analysis: most split and horizontally merged lines among the research algorithms, attributed to global fixed thresholds and to L-shaped noise blocks that cannot be cut (Sec. 9.4, p. 254) [s7]
- Recommendation: remove large noise blocks via connected components before X-Y cut; a bad choice for large skew or thick L- or U-shaped noise bars; a good choice when easy implementation and speed matter (Sec. 9.5, p. 255) [s7]

## Note from paper/doi-10-1016-j-patcog-2016-10-023 (scout, L-000094, 2026-12-19)

- Eskenazi et al. 2017 say X-Y cut followed RLSA 'in 1992' and cite Nagy, Seth & Viswanathan, 'A prototype document image analysis system for technical journals', Computer 25(7), 1992 (ref [3]), not Nagy & Seth 1984 (Sec. 1, p. 2, l. 16-17; ref [3], p. 32) [s8]
- In their typology X-Y cut is a group-one ('algorithm constrained') method: written for Manhattan layouts with only horizontal and vertical regions (Sec. 3, p. 7, l. 148-151) [s8]

## Note from paper/doi-10-1109-tpami-2010-194 (scout, L-000095, 2026-12-19)

- Shafait & Breuel 2011 describe the commonly used variant: threshold both profiles with noise thresholds Txn, Tyn, split at the centre of the larger zero-valley if vx ≥ Txc and vy ≥ Tyc, recurse; no block grammar (Sec. II-A, p. 2) [s9]
- Noise thresholds are relative to page size and scaled per zone; parameters tuned by Nelder-Mead with PSET (Sec. II, p. 2; Sec. V-B, p. 5) [s9]
- Stated strengths: easy to implement and tune, several pages per second, a grammar of splits can be specified; stated limits: Manhattan only, needs deskewing, sensitive to border noise (Sec. I, p. 2) [s9]
- On 878 UW-III test pages mean textline error falls from 16.6% (no cleanup) to 11.0% (Resolution Reduction cleanup) and 7.5% (ground-truth-zone cleanup) (Table III, p. 6) [s9]
- Under 200 ms per page on an AMD Phenom 3.4 GHz (Sec. V-B, p. 5) [s9]
- This is the work the 2019 survey cites as [142] for X-Y cut needing clean images (title and venue match ref [142]) [s1] [s9]

## Note from paper/doi-10-1006-cviu-2001-0933 (scout, L-000096, 2026-12-19)

- Liang, Phillips & Haralick 2001 use a recursive X-Y cut on projection profiles of connected-component bounding boxes, cutting at the most prominent valley of either profile until no sufficiently wide valley is left; they cite Nagy & Seth [17] (Sec. 4.2, p. 154) [s10]
- Free parameters: component size limits, component aspect ratio, minimum valley widths w3 and w4, maximum region aspect ratio r2 (Sec. 4.2, p. 155) [s10]
- Stated limits: restricted to bi-directional X-Y cuttable layouts; sensitive to severe skew, so deskewing must come first (Sec. 4.4, p. 157) [s10]
- On 1600 UW-III pages after parameter tuning: 86.80% of ground-truth zones correct, 9.03% merged; see `method/bbox-projection-layout-extraction` (Table 7, p. 158) [s10]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Evaluated on all 1600 UW-III pages with `metric/pixel-correspondence-errors`, citing Nagy, Seth & Viswanathan 1992 (ref. [14]) (Sec. 4, p. 2; refs, p. 4) [s11]
- Modified zone ground truth (19960 zones): 14908 segmented zones, Tu = 10031, To = 4239, Cm = 358, Cf = 6570 (Table 3, p. 4) [s11]
- Authors' reading: fails in the presence of noise and tends to take the whole page as one segment, giving many undersegmentation errors (Sec. 4, p. 3) [s11]

## Note (appended 2026-12-19 by scout, L-000154)

- A method card `method/xy-cut` now exists, with Nagy & Seth 1984 as its primary source and pointers to the 46 result rows that use it (pp. 347-348) [s2]

## Open questions

- Curator L-000458 (2026-12-19): verification of all 11 sources. Three lines failed and were fixed: ref [105] of s1 is on p. 109:34, not 109:33 (two lines); the attribution note said the survey lists the pp. 952-955 "Recursive X-Y cut" paper as a variant, but the survey's [74] is "Document page decomposition by the bounding-box project", 3rd ICDAR 1995, pp. 1119-1122 (refs, p. 109:32). All other claim lines hold. Left `found` for a re-check of the fixed lines.
- Whether the survey's [74] (pp. 1119-1122) describes the same bounding-box X-Y cut as `paper/doi-10-1109-icdar-1995-602059` (pp. 952-955) is not checked: the pp. 1119-1122 paper has no card yet; open lead L-000081 (read_paper, DOI 10.1109/icdar.1995.602115) targets it.
