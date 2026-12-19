---
id: method/rlsa
type: method
title: "RLSA block segmentation (Wong, Casey & Wahl 1982)"
aliases: ["RLSA", "run-length smoothing algorithm", "run length smearing algorithm", "smearing", "CRLA", "constrained run length algorithm", "Wong et al. 1982 smearing"]
blocks: [B0, B3]
status: found
scope: in
sources:
  - url: http://bitsavers.informatik.uni-stuttgart.de/pdf/ibm/IBM_Journal_of_Research_and_Development/266/ibmrd2606B.pdf   # s1
    where: "paper/doi-10-1147-rd-266-0647 (Wong, Casey & Wahl, IBM J. Res. Dev. 26(6) 647-656, 1982), bitsavers scan, sha256 2423d7547737da651f2855a5fd6e4d59a9a180570ca71a966fd9b60d9ee53f7a, read in full 2026-12-19. Printed page numbers (PDF p. N = printed p. 646+N): Abstract p. 647; p. 648 (240 ppi); p. 649 (RLSA rules, example, C_h, C_v, C_s); p. 650 (measurements, features); p. 651 (classes, C_21-C_23, limitations, Table 1); p. 655 (conclusion); refs p. 656"
  - url: results/results.csv   # s2
    where: "rows with method = method/rlsa on 2026-12-19: reproduced r-0582, r-0583, r-0592, r-0593 (PRImA, E-B0-02), r-0781, r-0784, r-0787 (cBAD 2017, E-B3-01); reported r-1280 to r-1286 (UW-III, from paper/doi-10-1109-icpr-2006-934, method field 'method/rlsa (smearing algorithm, ref. [17]; see concept/rlsa)')"
  - url: experiments/E-B0-01/rlsa.py   # s3
    where: "repository file at commit e2b0875: docstring L1-14 (steps, thresholds, edge runs not filled, no classification); H_REF and PARAMS L23-24; smear_rows L27-41 (fill = same row & gap > 0 & gap <= c, L35); segment L44-63"
  - url: experiments/E-B3-01/README.md   # s4
    where: "repository file at commit e2b0875: reuse of rlsa.py smear_rows L33-35; 'rlsa' line-finder description L61-63; parameter choice L65-67; method sources note L77"
links: [paper/doi-10-1147-rd-266-0647, concept/rlsa, paper/doi-10-1016-0146-664x-82-90059-4, paper/doi-10-1109-icpr-2006-934, dataset/prima-lad, dataset/read-bad, dataset/uw-iii, metric/region-f1-iou50, metric/pixel-f1, metric/cbad-f-value, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

The general technique is described in `concept/rlsa`; this card is the 1982 algorithm as specified in its source and the runs in this repo that use it (Sec. 'Block segmentation and text discrimination', p. 649) [s1]

## What it is (≤5 lines)

- Block segmentation of a binary page by run-length smoothing, followed by rule-based classification of the blocks, from the IBM Document Analysis System (Abstract, p. 647; pp. 649-651) [s1]
- The paper calls it the run-length smoothing algorithm (RLSA) and cites an efficient two-pass implementation named Constrained Run Length Algorithm (CRLA), ref [8] (p. 649; refs, p. 656) [s1]
- The paper does not claim to invent RLSA: one of the authors had used it earlier [6, 7] to detect long white lines, and it is "extended" here to find blocks (p. 649) [s1]

## Paradigm

- Rule-based; classification parameters C_21, C_22, C_23 "assigned ... based on several training documents"; the decision boundaries adapt to each page through the text-cluster means H_m and R_m (p. 651) [s1]

## Inputs / outputs

- Input: binary page image, white = 0, black = 1; the system scans at 240 pixels per inch (p. 648; p. 649) [s1]
- Output: labelled blocks (connected areas of the smoothed bit-map) with measurements and one of four classes: text, horizontal solid black lines, graphic and halftone images, vertical solid black lines (pp. 649-651) [s1]

## Key idea (≤5 lines)

- Basic RLSA on a sequence: 0s become 1s if the number of adjacent 0s is ≤ a limit C; 1s stay 1s. Example with C = 4: x = 00010000010100001000000011000 gives y = 11110000011111111000000011111, so runs of 0s at the sequence ends are filled too (p. 649) [s1]
- Applied row by row with C_h = 300 and column by column with C_v = 500, the two bit-maps ANDed, then a further horizontal RLSA with C_s = 30; values in pixels at 240 ppi (p. 649) [s1]
- Blocks are labelled; per block: black pixels BC, x_min, Δx, y_min, Δy, original black pixels DC, horizontal white-black transitions TC (p. 649-650) [s1]
- Features: H = Δy, E = Δx/Δy, S = BC/(ΔxΔy), and the mean horizontal black run length, printed as R_m = DC/TC (p. 650); the class rules and the R-H plane call the block value R and use H_m and R_m for the means of the text cluster, estimated from blocks in a tightly defined text region of the R-H plane (p. 650-651) [s1]
- Classes: text R < C_21 R_m and H < C_22 H_m; horizontal line R > C_21 R_m and H < C_22 H_m; graphic/halftone E > 1/C_23 and H > C_22 H_m; vertical line E < 1/C_23 and H > C_22 H_m; C_21 = 3, C_22 = 3, C_23 = 5 (p. 651) [s1]

## Reported results

- The 1982 paper reports no quantitative score, only one worked example (Fig. 2, Table 1) and "satisfactory performance" (p. 651; p. 655) [s1]
- Reported by others: UW-III, all 1600 pages, text-line level (from `paper/doi-10-1109-icpr-2006-934`): r-1280 number of segmented zones (count, no metric card) and r-1281 to r-1286 `metric/pixel-correspondence-errors` [s2]

## Reproduced results (our runs)

- PRImA Layout Analysis Dataset, all 478 pages, text view, E-B0-02: r-0582 region F1 @ IoU 0.5 = 0.109 and r-0583 pixel F1 = 0.494 (setting raw); r-0592 = 0.106 and r-0593 = 0.477 (setting noframe) [s2]
- cBAD 2017 (READ-BAD) test, E-B3-01, `metric/cbad-f-value`: r-0781 Track A with GT regions = 0.5608; r-0784 Track A whole page = 0.4640; r-0787 Track B whole page = 0.4206 [s2]
- These rows measure our implementation, not a claim of the paper; "reproduced" here means our own run, as no number in the paper can be compared (p. 651) [s1] [s2]

## How our implementation differs from the paper

- E-B0-01 `rlsa.py` follows the four smoothing steps with C_h = 300, C_v = 500 and a third limit 30 at 240 dpi, matching the paper's C_h, C_v and C_s; its docstring still marks them UNVERIFIED (L1-14, L23-24) [s3] [s1]
- It scales the limits to the page's character height h (300/17.5 h, 500/17.5 h, 30/17.5 h) instead of fixed pixels at 240 ppi (L7-10, L23-24) [s3]
- It does not fill white runs that touch the page edge (L11-12, L35); the paper's own example fills end runs (p. 649) [s3] [s1]
- It returns every block without the 1982 four-class classification (L13-14) [s3]
- E-B3-01 uses a line-finder variant: horizontal smoothing only with C = c_h·h (c_h = 3 chosen on train pages), then a 1 x h opening and component grouping (README L61-67) [s4]

## Code / weights

- No code released with the paper (p. 655) [s1]
- In this repo: `experiments/E-B0-01/rlsa.py` (block segmentation, L1-14); E-B3-01 reuses its `smear_rows` for the line finder (README L33-35) [s3] [s4]

## Compute

- Not stated for the segmentation step; the system ran on an IBM 3033 host with an IBM Series/1 for scanning (p. 648) [s1]

## Open questions

- Curator L-000458 (2026-12-19): every claim line checked against s1 (bitsavers scan, printed pp. 649-651 read from 150 dpi renders), s2 (results.csv rows), s3 and s4 (files at commit e2b0875). Three lines failed and were fixed: (1) "set by hand" is not in s1, which says the values were "assigned ... based on several training documents" (p. 651); (2) s1 prints the per-block run-length feature as R_m = DC/TC (p. 650), not R = DC/TC; (3) r-1280 is a segmented-zone count, not `metric/pixel-correspondence-errors`. Left `found` for a re-check.
- `method/rlsa` and `concept/rlsa` are kept as a deliberate method/concept pair (the method card points to the concept card), like `method/xy-cut` / `concept/xy-cut`. Not a duplicate.
