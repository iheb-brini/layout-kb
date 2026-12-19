---
id: concept/rlsa
type: concept
title: Run Length Smearing Algorithm (RLSA)
aliases: ["RLSA", "run-length smoothing", "run length smearing", "smearing"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.3.2 p. 109:18, ref [162] p. 109:36. Read 2026-12-19."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s2
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 4.2.1 pp. 22-23, Sec. 4.4.1 pp. 32-33, ref [53] p. 61. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://hal.science/hal-01388088/document   # s3
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript, printed manuscript pages (PDF page = printed + 1) and manuscript line numbers: Sec. 1 p. 2 l. 16-17, ref [2] p. 32, Sec. 4.2.1 p. 11 l. 265-268, Sec. 6.1 p. 21 l. 528. Read 2026-12-19. Secondary source (survey)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s4
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
  - url: https://web.archive.org/web/20160408210141id_/http://haralick.org/conferences/geometric_logical.pdf   # s5
    where: "paper/doi-10-1109-cvpr-1994-323855 (Haralick, CVPR 1994, pp. 385-390), Wayback copy of the author scan, image only, sha256 7ff84c31...b0a5; locations are PDF pages 1-6 (no printed page numbers). Read 2026-12-19 (added by L-000101)."
  - url: http://bitsavers.informatik.uni-stuttgart.de/pdf/ibm/IBM_Journal_of_Research_and_Development/266/ibmrd2606B.pdf   # s6
    where: "paper/doi-10-1147-rd-266-0647 (Wong, Casey & Wahl, IBM J. Res. Dev. 26(6) 647-656, 1982), bitsavers scan, sha256 2423d754...3f7a; printed page numbers (PDF p. N = printed p. 646+N): p. 649, p. 651, refs p. 656. Read in full 2026-12-19 (added by L-000190). Primary source."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, paper/s2-10885035, paper/doi-10-1016-j-patcog-2016-10-023, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors, paper/doi-10-1109-cvpr-1994-323855, paper/doi-10-1147-rd-266-0647, method/rlsa]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). Seed lead L-000005 ("Document analysis system", Wong, Casey & Wahl 1982) and proposed lead L-000002-3 (Wahl, Wong & Casey 1982) should append the primary definition [s1]

## Definition

- Turns background pixels into foreground when the number of background pixels between two consecutive foreground pixels is below a threshold, i.e. it smears foreground pixels (Sec. 4.3.2, p. 109:18) [s1]
- The survey says RLSA was first introduced by Wahl et al. [162] for text-line analysis of simple layouts (Sec. 4.3.2, p. 109:18) [s1]
- Ref [162] as printed: Wahl, Wong, Casey, 1982, "Block segmentation and text extraction in mixed text/image documents", Computer Graphics and Image Processing 20(4), 375-390 (refs, p. 109:36) [s1]

## Why it matters for layout

- Called robust and simple, but thresholds need careful estimation (Sec. 4.3.2, p. 109:18) [s1]
- Sensitive to multi-sized or curvy text and to handwriting-style variation (Sec. 4.3.2, p. 109:18) [s1]

## Related methods / metrics

- Variants named: horizontal and vertical smearing in two directions (Shi & Govindaraju [147]); adaptive RLSA with two runs on connected components [109]; adaptive local connectivity map (ALCM) [156] (Sec. 4.3.2, p. 109:18) [s1]
- Used inside a hybrid pipeline with neural text/non-text detection and whitespace analysis [25] (Sec. 4.4, p. 109:19) [s1]

## Canonical sources

- Wahl, Wong & Casey 1982 (ref [162], p. 109:36) [s1]

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 attribute RLSA to Wong, Casey & Wahl [53], 'Document Analysis System', IBM J. Res. Dev. 26(6):647-656, 1982 (Sec. 4.2.1, p. 22; ref [53], p. 61) [s2]
- Rule as given: on a row or column, 0s become 1s if their run length is ≤ a threshold C; 1s stay unchanged; neighbouring black areas closer than C pixels are linked (Sec. 4.2.1, pp. 22-23) [s2]
- Applied by rows and by columns, giving two bitmaps combined with a logical AND, then an extra horizontal smoothing; for 240 dpi images the thresholds quoted are Ch = 300, Cv = 500, and Ch = 30 for the final pass (Sec. 4.2.1, p. 23) [s2]
- Input must be a clean, deskewed bitmap; thresholds are set a priori; only rectangularly structured layouts; a post-processing step is needed to get rectangular blocks; text output is small blocks, usually text lines (Sec. 4.2.1, pp. 22-23) [s2]
- The same paper classifies the smeared blocks with features H, E = Δx/Δy, S = BC/(ΔxΔy), R = DC/TC and rules with C21 = 3, C22 = 3, C23 = 5 into text, horizontal line, graphics/halftone, vertical line (Sec. 4.4.1, pp. 32-33) [s2]
- The review lists RLSA as used, with modifications, in several systems [18, 82, 83, 79, 77] (Sec. 4.2.1, p. 23) [s2]
- Attribution differs from the 2019 survey above, which names Wahl et al. 1982 (CGIP) [s1]; both are 1982 papers by the same three authors; the seed lead L-000005 should settle which first defines RLSA (Sec. 4.2.1, p. 22) [s2]

## Note from paper/doi-10-1016-j-patcog-2016-10-023 (scout, L-000094, 2026-12-19)

- Eskenazi et al. 2017 date RLSA to 1982 and cite Wong, Casey & Wahl, 'Document analysis system', IBM J. Res. Dev. 26(6) (ref [2]) (Sec. 1, p. 2, l. 16-17; ref [2], p. 32) [s3]
- Variant: Ferilli et al. [47] replace RLSA's logical AND with an OR, so only one run-length pass is performed; assumes horizontal text; extended to born-digital documents via their basic blocks (Sec. 4.2.1, p. 11, l. 265-268) [s3]
- Used with white space analysis to form regions in Barlas et al.'s hybrid system [112] (Sec. 6.1, p. 21, l. 528) [s3]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- The 'smearing algorithm' of Wong, Casey & Wahl 1982 (ref. [17]) evaluated at text-line level on all 1600 UW-III pages with `metric/pixel-correspondence-errors` (Sec. 4, pp. 2-3; refs, p. 4) [s4]
- Text-line ground truth (105379 lines): 103838 segmented lines, To = 3248, Tu = 1312, Cm = 4121, Cf = 40390 (Table 2, p. 3) [s4]
- Authors' reading: text lines merged with noise blocks are classified as non-text, giving many missed errors (Sec. 4, p. 3) [s4]

## Note from paper/doi-10-1109-cvpr-1994-323855 (scout, L-000101, 2026-12-19)

- Haralick 1994 restates Wahl et al. 1982 constrained run length smoothing in morphological terms: a horizontal closing (structuring element length 300) intersected with a vertical closing (length 500), then a horizontal closing (length 30) (Sec. 2, PDF p. 2) [s5]
- Bounding rectangles of the connected components of the result are the block segments; block features include component area, black pixel count, mean horizontal black run length, bounding-rectangle height and width (Sec. 2, PDF p. 2) [s5]
- Classes named: text, horizontal solid black lines, graphic and halftone images, vertical solid black lines; the survey notes no performance measure was given (Sec. 2, PDF p. 2) [s5]
- Units of the lengths 300, 500 and 30 are not stated in the survey (Sec. 2, PDF p. 2) [s5]

## Note from paper/doi-10-1147-rd-266-0647 (scout, L-000190, 2026-12-19)

- Primary text of Wong, Casey & Wahl 1982 now read: rule as printed, 0s become 1s if the number of adjacent 0s is ≤ C; 1s unchanged (p. 649) [s6]
- Thresholds as printed: row C_h = 300, column C_v = 500, AND of the two bit-maps, then horizontal C_s = 30, at 240 pixels per inch; the third threshold is C_s, not C_h as in [s2] (p. 649) [s6]
- The paper's example with C = 4 also fills the runs of 0s at both ends of the sequence (p. 649) [s6]
- On origin: the paper says one of the authors had used an RLSA earlier [6, 7] (Wahl, Abele, Scherl 1981) to detect long white lines, extended here to block segmentation; by its own account this paper is not the first use of RLSA (p. 649; refs, p. 656) [s6]
- Block classification constants C_21 = 3, C_22 = 3, C_23 = 5 confirmed, matching [s2] (p. 651) [s6]
- The 1982 algorithm, its classes and the repo's runs are carded as `method/rlsa` (p. 649-651) [s6]
