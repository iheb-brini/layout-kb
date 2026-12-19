---
id: method/fraunhofer-newspaper-segmenter
type: method
title: Fraunhofer Newspaper Segmenter (ICDAR2009 PSC entry)
aliases: ["Fraunhofer", "Fraunhofer IAIS page segmenter"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-275, authors' copy: Sec. 5.2 pp. 1372-1373, Sec. 6-7 pp. 1373-1374, Fig. 3-6. Read 2026-12-19. Description written by the competition organisers from the method authors' account."
links: [paper/doi-10-1109-icdar-2009-275, metric/prima-measure, dataset/icdar2009-page-segmentation-competition, concept/whitespace-analysis, paper/doi-10-1007-3-540-45869-7-23]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Page segmentation system submitted to the ICDAR2009 Page Segmentation Competition by Iuliu Konya, Stefan Eickeler and Christoph Seibert, Fraunhofer IAIS, Sankt Augustin, Germany (Sec. 5.2, pp. 1372-1373) [s1]
- Only known from the organisers' summary in the competition report; no own paper is cited for the system as a whole (Sec. 5.2, p. 1373) [s1]

## Paradigm

- Rule-based, hybrid: bottom-up grouping guided by top-down column layout (Sec. 5.2, step 4, p. 1373) [s1]

## Inputs / outputs

- Input: greyscale page image (Sec. 5.2, step 1, p. 1373) [s1]
- Output: text and non-text regions, with text lines and text regions grouped by font properties; submitted as region polygons in the competition format (Sec. 2 p. 1371; Sec. 5.2 step 5 p. 1373) [s1]

## Key idea (≤5 lines)

- 1 Pre-processing: global optimal binarisation (Sec. 5.2, p. 1373) [s1]
- 2 Black separators: improved (ref. [9]), extracted (ref. [10]), then filtered using the dominant character size (Sec. 5.2, p. 1373) [s1]
- 3 White separators: maximal empty rectangles (ref. [11], Breuel DAS2002) kept if, e.g., tall enough relative to the dominant character size (Sec. 5.2, p. 1373) [s1]
- 4 Logical column layout found by dynamic programming over the separator lists; bottom-up grouping (ref. [12], Jain & Yu) guided by it; text vs non-text by statistical text properties such as baseline alignment (Sec. 5.2, p. 1373) [s1]
- 5 Text lines re-detected inside text regions; stroke width, x-height, italics per line used to form regions of similar font (Sec. 5.2, p. 1373) [s1]

## Reported results

- ICDAR2009 set: PRImA measure Overall 77.55%, text-weighted 73.74%; F-measure Overall 93.14% (Fig. 5 and Fig. 3, pp. 1373-1374; rows in `results/inbox/L-000037.csv`) [s1]
- ICDAR2007 set: PRImA measure Overall 76.45% (Fig. 6, p. 1374) [s1]

## Code / weights

- None found in the source (Sec. 2, p. 1371) [s1]

## Compute

- Not stated (Sec. 5.2, pp. 1372-1373) [s1]
