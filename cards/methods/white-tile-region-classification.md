---
id: method/white-tile-region-classification
type: method
title: Region classification by white tiles (Antonacopoulos & Ritchings 1995)
aliases: ["white tiles classification", "classification by white tiles"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR1995_Antonacopoulos_WhiteTiles.pdf   # s1
    where: "paper/doi-10-1109-icdar-1995-602119, authors' copy on the PRImA site (sha256 7b48b87f...3920), printed pp. 1132-1135; formulas and thresholds read from rendered page images of pp. 1134-1135. Read 2026-12-19 (scout, L-000098)."
links: [paper/doi-10-1109-icdar-1995-602119, concept/interval-region-representation, concept/whitespace-analysis]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Classifies already segmented regions of any shape into text, graphics or line art (Sec. 4, p. 1134) [s1]
- Features come only from the white tiles inside each region, a by-product of the authors' background-based page segmentation (ICPR 1994, ref. [1]) (Sec. 1, p. 1132; Sec. 2, p. 1133) [s1]
- No second access to image pixels and no skew detection or correction (Abstract, p. 1132; Sec. 5, p. 1135) [s1]

## Paradigm

- rule-based (hand-set thresholds on four features) (Sec. 4, pp. 1134-1135) [s1]

## Inputs / outputs

- Input: region contours from segmentation, held as `concept/interval-region-representation`, and the white tiles of the page, with 'narrow' tiles tagged (Sec. 2-3, pp. 1133-1134) [s1]
- A tile belongs to a region if the array entry at the y-coordinate of the tile centroid places it inside (Sec. 3, p. 1134) [s1]
- Output: one label per region: text, graphics or line art (Sec. 4, p. 1134) [s1]

## Key idea (≤5 lines)

- Observations: text has many narrow, evenly spread tiles covering a large share of the region; graphics has less white space, more wide tiles than text, tile sizes vary and are unevenly spread; line art has much white space in wide tiles of varying size (Sec. 4, p. 1134) [s1]
- F1 = total area of region / total white tile area (white tile number > 0) (Sec. 4, p. 1134) [s1]
- F2 = area from wide tiles / area from narrow tiles (number of narrow > 0) (Sec. 4, p. 1134) [s1]
- F3 = mean area from wide tiles / mean area from narrow tiles; F4 = (number of narrow / number of wide) × F1 (number of wide > 0) (Sec. 4, p. 1134) [s1]
- Decision list: no white area → graphics; else F1 > TF1 → graphics; else no or insignificant wide tiles → text; else (F2 < TF2) AND (F3 > TF3) → text; else F4 < TF4 → line art; else graphics (Sec. 4, p. 1134) [s1]

## Parameters as printed

- TF1 = 10, chosen to keep small-font text regions when most text regions have larger fonts (Sec. 4, p. 1135) [s1]
- TF2: "If F2 is less than 1 then it is set to 1. If F2 is between 1 and 2 then TF2 takes the form of a straight line equation increasing slightly as the area of the candidate region increases. For F2 values greater than 2, TF2 remains 1." The line's coefficients are not given (Sec. 4, p. 1135) [s1]
- Printed: "F3 is set to 1 and F4 to 3"; from the decision list these are read as TF3 = 1 and TF4 = 3 (Sec. 4, p. 1135) [s1]
- Regions smaller than an average word are handled separately: wide and very short ones (horizontal lines), or ones not shaped like a character string, become graphics (Sec. 4, pp. 1134-1135) [s1]

## Reported results

- Qualitative only, no numbers: no text region was classified as non-text in the tests; see the paper card for the stated errors (Sec. 5, p. 1135) [s1]

## Code / weights

- None given in the paper (pp. 1132-1135) [s1]

## Compute

- Not stated; speed is argued only qualitatively (no pixel access, no deskewing) (Sec. 5, p. 1135) [s1]
