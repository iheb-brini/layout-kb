---
id: method/bbox-projection-layout-extraction
type: method
title: "Bounding-box projection layout extraction (UW rule-based pipeline: X-Y cut zones, text lines, text blocks)"
aliases: ["Liang et al. layout structure extraction", "document layout structure extraction using bounding boxes of different entities"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.haralick.org/journals/Liang_2001_Computer-Vision-and-Image-Understanding.pdf   # s1
    where: "paper/doi-10-1006-cviu-2001-0933 (Liang, Phillips & Haralick, CVIU 84, 2001), publisher-typeset PDF on Haralick's site, sha256 95b0db7b...c5f1; printed pp. 144-159. Read 2026-12-19. This paper evaluates the method; the method's own paper is its ref. [15] (WACV '96), not read."
links: [paper/doi-10-1006-cviu-2001-0933, concept/xy-cut, metric/area-overlap-match-cost, dataset/uw-iii, paper/doi-10-1109-icdar-1995-602059]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from an evaluation paper; the method's own source is Liang, Ha, Haralick, Phillips, WACV '96, pp. 278-283 (ref. [15], p. 159), proposed as lead L-000096-1 [s1]

## What it is (≤5 lines)

- A rule-based algorithm that extracts document layout structure from bounding boxes of connected components on a binary page image (Sec. 4, p. 153; Sec. 4.2, p. 154) [s1]
- Three modules: page segmentation into zones, text line extraction inside zones, text block extraction from lines (Sec. 4.2, pp. 154-156) [s1]

## Paradigm

- rule-based (Sec. 4, p. 153) [s1]

## Inputs / outputs

- Input: bounding boxes of connected components of black pixels (Sec. 4.2, p. 154) [s1]
- Output: zones, text lines and text blocks as entities evaluated by bounding-box area overlap (Sec. 4.4-4.6, p. 157) [s1]

## Key idea (≤5 lines)

- Zones: recursive X-Y cut on horizontal and vertical projection profiles of the boxes, cutting at the most prominent valley until no wide enough valley is left (Sec. 4.2, p. 154) [s1]
- Zone parameters: min/max component size w1, h1, w2, h2; max component aspect ratio r1; min valley widths w3, w4; max region aspect ratio r2 (Sec. 4.2, p. 155) [s1]
- Text lines: distinct peaks and valleys in the horizontal projection profile inside each zone; parameters h3, h4 (line height range), r3 (rule detection), w5, h5, w6, h6, r4 (components accepted for projection) (Sec. 4.2, pp. 155-156) [s1]
- Text blocks: a new block starts at a significant change in justification or interline spacing; thresholds t1 (justification) and t2 (interline spacing) (Sec. 4.2, p. 156) [s1]
- Parameters tuned by gradient descent on the weighted match cost over UW-III (Sec. 4.3, p. 156; Tables 6, 8, 10, pp. 157-158) [s1]

## Reported results

- Rows in `results/inbox/L-000096.csv`: costs before/after tuning (Table 5, p. 156) and match-type rates for zones, lines and blocks (Tables 7, 9, 11, p. 158) [s1]
- Default → optimized zone parameters, e.g. w3 30 → 39.1, w4 30 → 34.4, r2 5 → 3.1 (Table 6, p. 157) [s1]
- Default → optimized line parameters, e.g. h3 10 → 8.4, h4 500 → 1000 (Table 8, p. 158) [s1]
- Default → optimized block parameters t1 20 → 17.8, t2 30 → 26.2 (Table 10, p. 158) [s1]
- Units of these parameters are not stated in the paper (Tables 6, 8, 10, pp. 157-158) [s1]

## Code / weights

- None found (pp. 144-159) [s1]

## Compute

- Not stated; the text line algorithm is described only as "very simple and fast" (Sec. 4.5, p. 157) [s1]
