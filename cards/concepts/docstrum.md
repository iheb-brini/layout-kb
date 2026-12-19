---
id: concept/docstrum
type: concept
title: Docstrum (document spectrum)
aliases: ["Docstrum", "document spectrum"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 3.1 p. 109:7, Sec. 4.2.1 p. 109:13, Sec. 4.2.4 p. 109:16, ref [1] p. 109:29, ref [111] p. 109:34. Read 2026-12-19."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s2
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 3.3 p. 9, Sec. 4.1.1 pp. 17-18, Table 2 p. 15, Table 3 p. 40. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s3
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s4
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/voronoi-page-segmentation, paper/s2-10885035, paper/doi-10-1109-34-910877, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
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

- Voronoi++ (Agrawal & Doermann 2009 [1]) combines Docstrum and Voronoi features (Sec. 4.2.4, p. 109:16; authors and title from ref [1], p. 109:29) [s1]

## Canonical sources

- O'Gorman 1993, IEEE TPAMI (ref [111], p. 109:34) [s1]

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 describe the docstrum (O'Gorman [29]) as: for each connected component, take its k nearest neighbours; each pair becomes (d, φ), distance and angle between centroids; skew is the mode of the smoothed φ histogram (Sec. 3.3, p. 9) [s2]
- The choice of k is said to be not critical, though a good choice needs some geometric information on the document (Sec. 3.3, p. 9) [s2]
- Layout steps as described: remove noise, cluster components by area; estimate between-character spacing from d where φ is near the skew and between-line spacing from d where φ is near perpendicular; text lines by transitive closure of within-line pairs with a least-squares fit; blocks by merging close parallel or collinear lines (Sec. 4.1.1, pp. 17-18) [s2]
- Stated scope: a single formatted page with one orientation; O'Gorman suggests an extension to regions with different formats and orientations (Sec. 4.1.1, p. 18) [s2]
- Table 3 entry: binary 300 dpi, rectangular blocks, text-only clean documents with detached characters; multiple skews dealt with (Table 3, p. 40) [s2]

## Note from paper/doi-10-1109-34-910877 (scout, L-000091, 2026-12-19)

- Mao & Kanungo 2001 implemented Docstrum without orientation estimation (deskewed pages), with 1 pixel/bin histograms and no smoothing, and added two parameters to O'Gorman's eight (Sec. 7.2, p. 248; Sec. 8.2.2, p. 250) [s3]
- They state it does not handle nontext regions or text with irregular font sizes and spacings, which it tends to fragment, nor sparse characters (Sec. 7.2, p. 248) [s3]
- Trained optimum (f_t, f_pa, f_pe, f_d) = (2.577, 2.341, 0.597, 9.928); 94.09 ± 1.00% mean textline accuracy on 878 UW-III test pages; 4.17 s per page, slowest of five (Table 1, p. 251; Table 3, p. 252) [s3]
- Not significantly different from the Voronoi method or Caere at α = 0.05 (Table 4a, p. 254) [s3]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Evaluated on all 1600 UW-III pages with `metric/pixel-correspondence-errors`, citing O'Gorman 1993 (ref. [15]) (Sec. 4, p. 2; refs, p. 4) [s4]
- Modified zone ground truth (19960 zones): 41376 segmented zones, To = 13953, Tu = 4741, Cm = 249, Cf = 18223 (Table 3, p. 4) [s4]
- Authors' reading: spacing estimated from the page, so varying font sizes and styles cause oversegmentation, often splitting zones into single text lines (Sec. 4, p. 3) [s4]
