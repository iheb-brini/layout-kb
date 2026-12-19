---
id: method/tesseract-tab-stop-layout
type: method
title: Tab-stop detection page layout analysis (Tesseract)
aliases: ["Hybrid Page Layout Analysis via Tab-Stop Detection", "tab-stop detection", "Tesseract page layout analysis", "Tesseract layout analysis"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-257, author's copy, 5 pages without publisher page numbers. Read in full 2026-12-19. Locations are section + PDF page."
  - url: https://hal.science/hal-01388088/document   # s2
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript, printed manuscript pages (PDF page = printed + 1) and manuscript line numbers: Sec. 6.1 p. 20 l. 520, ref [111] p. 39. Read 2026-12-19. Secondary source (survey)."
links: [paper/doi-10-1109-icdar-2009-257, paper/doi-10-1109-icdar-2009-275, dataset/icdar2007-page-segmentation-competition, dataset/icdar2009-page-segmentation-competition, metric/prima-measure, metric/f-measure, concept/whitespace-analysis, concept/physical-and-logical-layout, paper/doi-10-1016-j-patcog-2016-10-023]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

The method slug was already used for result rows from `paper/doi-10-1109-icdar-2009-275` (r-0946 onward); this card is the first description of the method from its own paper [s1]

## What it is (≤5 lines)

- Hybrid physical page layout analysis by R. Smith (Google), described at ICDAR 2009 and implemented in the Tesseract OCR engine (header and Abstract, PDF p. 1) [s1]
- Finds the tab-stops (aligned left/right edges of text) used when the page was formatted, deduces the column layout from them, then applies it top-down to type and order regions (Abstract, PDF p. 1) [s1]
- Aimed at complex non-rectangular layouts such as magazine pages (Sec. 1, PDF p. 1; Sec. 10, PDF p. 5) [s1]

## Paradigm

- rule-based; hybrid bottom-up / top-down (Abstract, PDF p. 1; Sec. 10, PDF p. 5) [s1]

## Inputs / outputs

- Input: page image; CC size thresholds are given at 300 ppi (Sec. 3, PDF p. 2) [s1]
- Output: ordered set of typed regions (text or image; flowing, pull-out or heading) with isothetic polygon boundaries whose edges alternate between horizontal and parallel to the mean tab line (Sec. 2, PDF p. 2; Sec. 6, 6.3, PDF p. 4) [s1]
- No logical labels (headers, footers, lists, articles) and no table detection (Sec. 1, PDF p. 1; Sec. 10, PDF p. 5) [s1]

## Key idea (≤5 lines)

- Page regions are bounded by tab-stops: margins, column edges, indentation and table columns sit at fixed x-positions where line edges or centres align (Sec. 2, PDF p. 1) [s1]
- Tab-stops replace white rectangles as evidence of column structure, since white rectangles break on background noise and run on into perpendicular whitespace (Sec. 2, PDF p. 1) [s1]
- Column layout = the set of Column Partition sets that best "explains" all horizontal scans of the page (Sec. 5, PDF p. 3) [s1]

## Algorithm steps

- Preprocessing: Leptonica morphology detects vertical lines and an image mask, which are subtracted before CC analysis (Sec. 3, PDF p. 2) [s1]
- CC filtering: h < 7 px at 300 ppi is small; with h75 the 75th percentile of remaining heights, h < h75/2 is small, h > 2·h75 or w > 8·h75 is large, the rest medium (Sec. 3, PDF p. 2) [s1]
- Large CCs count as text if a left or right neighbour has similar stroke width, computed separately horizontally and vertically from local maxima of the distance function (Sec. 3, PDF p. 2) [s1]
- Candidate tab CCs: radial search from each filtered CC for aligned neighbours and an empty gutter; each CC marked left tab, right tab or neither (Sec. 4.1, PDF p. 2) [s1]
- Grouping: candidates grouped into lines, kept if the group is large enough; least-median-of-squares line fit to the left or right CC edges, then refit to the page-mean direction with all members on one side (Sec. 4.2, PDF pp. 2-3) [s1]
- Text-line tracking connects tab-stops that are likely opposite sides of a column; unconnected tab lines are discarded; frequent connecting widths are recorded (Sec. 4.3, PDF p. 3) [s1]
- Tab line ends are adjusted so connected lines end at the same y; CCs are then re-classified "Text" or "Unknown" by the same line tracing (Sec. 4.4, PDF p. 3) [s1]
- Column Partitions (CPs): left-to-right, top-to-bottom runs of same-type CCs that may not cross a tab line; one horizontal scan gives a CPset (Sec. 5, PDF p. 3) [s1]
- Column candidates: CPsets ranked by coverage (total width of good CPs), then number of good CPs, then total CPs; duplicates removed with four "explains" rules; image CPs ignored (Sec. 5, PDF p. 3) [s1]
- An iterative process labels the longest run of page y-coordinates explained by one column candidate (Sec. 5, PDF p. 4) [s1]
- CP types by column span: flowing (one column), pull-out (touches several columns but not their outer edges), heading (spans several columns completely) (Sec. 6, PDF p. 4) [s1]
- Flows: each CP links to its nearest upper and lower overlapping partner; four rules reduce partners to at most one; text chains split by uniform line spacing into blocks (Sec. 6.1, PDF p. 4) [s1]
- Reading order: five rules over flowing, pull-out and heading blocks and changes of column layout; between headings, columns are read left to right (Sec. 6.2, PDF p. 4) [s1]
- Region polygons: isothetic, minimum number of vertices, containing all own CPs and no CP of another region (Sec. 6.3, PDF p. 4) [s1]

## Reported results

- Table 1 of the paper, ICDAR2007 test set, PRImA metric / F-measure / recall / precision for Noise, Sep, Text, Image, Overall: rows in `results/inbox/L-000039.csv` (Table 1, PDF p. 5) [s1]
- ICDAR2009 competition results of this method: already in `results/results.csv` (r-0946 onward) from `paper/doi-10-1109-icdar-2009-275`; the paper itself only cites them (Sec. 7, PDF p. 5) [s1]

## Code / weights

- C++ source in the Tesseract open-source OCR engine, http://code.google.com/p/tesseract-ocr as given in the paper; repository check queued as L-000042 (`code/tesseract-ocr-tesseract`) (Abstract, PDF p. 1; ref. [10], PDF p. 5) [s1]
- Rule-based, no trained weights mentioned (Sec. 3-6, PDF pp. 2-4) [s1]

## Compute

- About 1 second per typical 8 MPixel image on a 3.4 GHz Pentium 4 (Sec. 7, PDF p. 4) [s1]

## Note from paper/doi-10-1016-j-patcog-2016-10-023 (scout, L-000094, 2026-12-19)

- Eskenazi et al. 2017 list Smith 2009 (ref [111]) among the group-three hybrid segmentation algorithms (Sec. 6.1, p. 20, l. 520; ref [111], p. 39) [s2]
