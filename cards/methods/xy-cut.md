---
id: method/xy-cut
type: method
title: "X-Y cut (recursive X-Y tree page decomposition)"
aliases: ["XY-cut", "X-Y cut", "recursive X-Y cut", "RXYC", "X-Y tree", "xycut"]
blocks: [B0, B4]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20261202141609id_/https://digitalcommons.unl.edu/cgi/viewcontent.cgi?context=cseconfwork&article=1292   # s1
    where: "paper/s2-59683040 (Nagy & Seth, 7th ICPR 1984, Proc. Vol. 1, pp. 347-349), Wayback copy of the UNL Digital Commons scan, sha256 3cdbbed1...8d294c210; PDF pp. 3-5 = printed pp. 347-349. Re-read in full from page images (150 dpi) 2026-12-19 by L-000154. Locations use printed pages and section headings."
  - url: https://www.haralick.org/conferences/71280952.pdf   # s2
    where: "paper/doi-10-1109-icdar-1995-602059 (Ha, Haralick & Phillips, ICDAR '95, pp. 952-955). Not re-read by L-000154: lines carried from the paper card and concept/xy-cut written by L-000036; locations as given there."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/5012_Shafait-xycut-PAMI.pdf   # s3
    where: "paper/doi-10-1109-tpami-2010-194 (Shafait & Breuel, IEEE TPAMI 33(4) 2011), author manuscript pp. 1-7. Not re-read by L-000154: lines carried from concept/xy-cut as written by L-000095; locations as given there."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s4
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256). Not re-read by L-000154: lines carried from concept/xy-cut as written by L-000091; locations as given there."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s5
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006). Not re-read by L-000154: lines carried from concept/xy-cut as written by L-000097; locations as given there."
  - url: results/results.csv   # s6
    where: "rows with method = method/xy-cut, read 2026-12-19 by L-000154: 46 rows; reproduced r-0217, r-0218, r-0225, r-0226, r-0233, r-0234 (runs/20261201-experimenter-reading-order-historical-layoutreader), r-0556, r-0557, r-0558 (runs/20261217-experimenter-rule-reading-order-omnidocbench); reported r-1162, r-1163, r-1168 (Mao & Kanungo 2001), r-1185..r-1204 (Shafait & Breuel 2011), r-1245..r-1251 and r-1287..r-1293 (Shafait, Keysers & Breuel 2006)"
  - url: experiments/E-B4-03/ro_rules.py   # s7
    where: "our own reading-order rule implementation, docstring lines 2-8, mirror() lines 36-38, _gaps() line 46, xycut() lines 60-70; last commit 8e12418. Read 2026-12-19."
  - url: runs/20261217-experimenter-rule-reading-order-omnidocbench/notes.md   # s8
    where: "notes.md lines 7, 36 and 52-57, read 2026-12-19"
links: [paper/s2-59683040, concept/xy-cut, paper/doi-10-1109-icdar-1995-602059, paper/doi-10-1109-tpami-2010-194, paper/doi-10-1109-34-910877, paper/doi-10-1109-icpr-2006-934, method/syntactic-xy-tree-segmentation, method/bbox-projection-layout-extraction, dataset/uw-iii, dataset/textbite, dataset/ocr-d-layout-gt-dta, dataset/arams-28k, dataset/omnidocbench-v1-5, metric/kendall-tau, metric/reading-order-edit-distance, metric/textline-accuracy, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Primary source: Nagy & Seth 1984, "Hierarchical representation of optically scanned documents" (title block, p. 347) [s1]
Background, attribution history and later variants are on `concept/xy-cut`; this card is the method entry that result rows point to [s6]

## What it is (≤5 lines)

- A top-down page decomposition: a page rectangle is cut recursively into nested rectangles, giving an "X-Y tree" (Definition and properties of X-Y trees, p. 347) [s1]
- Each node is a rectangle; its children come from horizontal partitions (X-cuts) or vertical partitions (Y-cuts) of the parent, alternating strictly level by level (pp. 347-348) [s1]
- The root is the whole page and the leaves tile it completely (p. 348) [s1]
- Later papers apply the name "recursive X-Y cut" to the version that places cuts at wide valleys of projection profiles (Sec. 3, p. 953) [s2]

## Paradigm

- rule-based (top-down, recursive; in the 1984 paper cuts are directed by a page grammar) (Automatic extraction of X-Y trees using page grammars, p. 348) [s1]

## Inputs / outputs

- Input in the 1984 paper: a binary raster image of a single page, one-bits = ink (Properties of digitized documents, p. 347) [s1]
- Output: a tree of nested rectangles; each node stores an 'extent' (min and max x and y) and leaves may carry designations such as 'character' or 'photograph' (p. 348) [s1]
- Stated purposes of the tree: labelling of components (text, figures, subtitles, captions) and relations such as reading order (Introduction, p. 347) [s1]
- Our reading-order use (E-B4-03) takes a set of given boxes and returns an order of the boxes, not a segmentation [s7]

## Key idea (≤5 lines)

- Rests on the observation that blocks can almost always be grouped so that adjacent blocks share one dimension, so most pages are "modular" nested rectangles (p. 347) [s1]
- Where to cut is decided by examining "pixel vectors" across the rectangle, with possible backtracking, like token scanning in a compiler (p. 348) [s1]
- Cutting rules depend on context (paragraph gaps wider than line gaps) and are selected by a block index of H/V cut counts within a page grammar (p. 348) [s1]
- The 1984 paper uses neither the term "projection profile" nor a numeric threshold (pp. 347-349) [s1]
- Common later variant: threshold both projection profiles, split at the centre of the wider zero-valley if it exceeds thresholds, recurse, no grammar (Sec. II-A, p. 2) [s3]

## Variants named in the knowledge base

- Bounding-box projection (Ha, Haralick & Phillips 1995): profiles count connected-component boxes instead of pixels (Sec. 2.2, p. 953) [s2]
- Grammar-driven profile parsing (Krishnamoorthy et al. 1993): see `method/syntactic-xy-tree-segmentation` [s6]
- Box-projection extraction with tuned parameters (Liang, Phillips & Haralick 2001): see `method/bbox-projection-layout-extraction` [s6]
- Our reading-order rule: split the boxes at every horizontal gap of the y-projection into bands, top to bottom; if none, at every vertical gap of the x-projection into columns, left to right; if neither, sort by (top y, left x) (ro_rules.py lines 6-8, 60-70) [s7]
- In that rule touching intervals count as a gap, and an `-rtl` variant mirrors x before ordering (ro_rules.py lines 4, 36-38, 46) [s7]

## Reported results

- The 1984 paper reports no experiment and no number (pp. 347-349) [s1]
- Mao & Kanungo 2001, UW-III: r-1162 (textline accuracy, test), r-1163 (seconds per page), r-1168 (train error) [s6]
- Shafait & Breuel 2011, UW-III, textline error under seven border-noise cleanups and no cleanup: r-1185..r-1204 [s6]
- Shafait, Keysers & Breuel 2006, UW-III 1600 pages, pixel-correspondence error counts: r-1245..r-1251 (original zone GT), r-1287..r-1293 (modified zone GT) [s6]
- These reported rows use page-segmentation implementations (PSET toolkit and the authors' own), not the 1984 grammar version (conditions columns) [s6]

## Reproduced results

- Reading order on ground-truth boxes, our rule (E-B4-03), so only ordering is measured, not segmentation (conditions columns) [s6]
- TextBite test: r-0217 (Kendall tau 0.8015), r-0218 (edit distance 0.1075) [s6]
- OCR-D layout GT (DTA), all: r-0225 (Kendall tau 0.8826), r-0226 (edit distance 0.1437) [s6]
- AraMS 28k, all: r-0233 (Kendall tau 0.973), r-0234 (edit distance 0.0012) [s6]
- OmniDocBench v1.5, all: r-0556 (Kendall tau 0.926), r-0557 (edit distance 0.13), r-0558 (edit distance 0.119, toolkit text-only convention) [s6]
- These numbers measure our rule; no reproduced row compares against a number in the 1984 paper, which has none (pp. 347-349) [s1]
- Run note: on double-column OmniDocBench pages the rule scores worse than column grouping (official Edit 0.339 vs 0.049); the cause offered is inferred, not measured (notes.md lines 55-56) [s8]

## Code / weights

- The 1984 paper gives no code (pp. 347-349) [s1]
- The reported 2001-2011 rows use the PSET toolkit implementation, per their conditions (conditions columns, r-1185..r-1204) [s6]
- Our reading-order implementation: `experiments/E-B4-03/ro_rules.py`, standard library only (docstring, line 2) [s7]
- No `code/` card exists for any X-Y cut implementation yet [s6]

## Compute

- No compute stated in the 1984 paper (pp. 347-349) [s1]
- 2.09 s per page in the Mao & Kanungo 2001 benchmark (r-1163) [s6]
- Under 200 ms per page on an AMD Phenom 3.4 GHz (Sec. V-B, p. 5) [s3]
- About 2 s per 300 dpi letter-size page on Sparc-10 for the bounding-box variant (Sec. 4, p. 955) [s2]

## Known limits (from the sources)

- Works only on layouts decomposable into nested rectangles ("modular" pages) (p. 347) [s1]
- Manhattan layouts only, needs deskewing, sensitive to border noise (Sec. I, p. 2) [s3]
- Four sensitive free parameters; most split and merged lines of five algorithms on UW-III (Sec. 8.2.1, p. 250; Sec. 9.4, p. 254) [s4]
- Tends to take the whole page as one segment in the presence of noise (Sec. 4, p. 3) [s5]

## Open questions

- The widely used projection-profile variant is attributed to Nagy, Seth & Viswanathan 1992 (Computer 25(7)) by later papers; Mao & Kanungo implemented X-Y cut after Nagy et al. 1992 (Sec. 7.1, p. 248); that paper is lead L-000111, still open, so its content is not carded here [s4]
