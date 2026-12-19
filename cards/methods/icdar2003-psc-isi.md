---
id: method/icdar2003-psc-isi
type: method
title: ISI method (ICDAR2003 PSC entry, Indian Statistical Institute)
aliases: ["ISI method", "ISI morphological page segmentation"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2003-1227750, authors' copy: Sec. 5.2 pp. 690-691, Sec. 6 p. 691, Fig. 3 p. 691, Fig. 4 p. 692, Sec. 7 p. 692. Read 2026-12-19. Description written by the competition organisers."
links: [paper/doi-10-1109-icdar-2003-1227750, dataset/icdar2003-page-segmentation-competition, metric/match-table-f-measure]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Page segmentation system submitted to the ICDAR2003 PSC by S.P. Chowdhury, A.K. Das, S. Mandal and B. Chanda, Indian Statistical Institute, Calcutta (Sec. 5.2, p. 690) [s1]
- Built from selected tools of a larger morphology-based system, ref. [10]: Das, Chowdhuri, Chanda, "A Complete System for Document Image Segmentation", WVGIP2002, pp. 9-16 (Sec. 5.2, p. 690; References, p. 692) [s1]

## Paradigm

- Rule-based: mathematical morphology and connected-component analysis (Sec. 5.2, pp. 690-691) [s1]

## Inputs / outputs

- Input: bilevel page image; blurred to grey levels because its half-tone step works on greyscale (Sec. 5.2, pp. 690-691) [s1]
- Output: regions of the competition types text, graphics, line-art, separator, noise (Sec. 5.2, p. 691) [s1]

## Key idea (≤5 lines)

- Blur with a 3x3 mean filter, then extract half-tone regions with opening and closing (Sec. 5.2, p. 691) [s1]
- On the binary image minus half-tones: remove large noise areas near the edges with connected components, then detect and correct skew (Sec. 5.2, p. 691) [s1]
- Detect separators; detect text as math zones, headings and general text regions (Sec. 5.2, p. 691) [s1]
- Split the remainder into line-art and noise with connected-component analysis and morphological operations (Sec. 5.2, p. 691) [s1]

## Reported results

- ICDAR2003 PSC test set (32 pages): averaged SM 28.02; averaged EDM text 41.39, graphics 38.46, line-art 75, separator 23.37, noise 6.74; rows in `results/inbox/L-000040.csv` (Fig. 3, p. 691; Fig. 4, p. 692) [s1]
- Highest averaged EDM of the three entries for graphics, line-art, separator and noise (Sec. 6, p. 691; Sec. 7, p. 692) [s1]

## Code / weights

- None mentioned (Sec. 5.2, pp. 690-691) [s1]

## Compute

- Not stated (Sec. 5.2, pp. 690-691) [s1]
