---
id: method/icdar2003-psc-oce
type: method
title: Océ method (ICDAR2003 PSC entry, Océ Technologies)
aliases: ["Océ method (2003)", "Oce method"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2003-1227750, authors' copy: Sec. 5.3 p. 691, Sec. 6 p. 691, Fig. 3 p. 691, Fig. 4 p. 692, Sec. 7 p. 692. Read 2026-12-19. Description written by the competition organisers."
links: [paper/doi-10-1109-icdar-2003-1227750, dataset/icdar2003-page-segmentation-competition, metric/match-table-f-measure, concept/rlsa, concept/whitespace-analysis]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

This report describes the 2003 submission only and does not relate it to any later Océ system; the curator may link it to later Océ entries (Sec. 5.3, p. 691) [s1]

## What it is (≤5 lines)

- Page segmentation and classification method submitted to the ICDAR2003 PSC by Zoé Goey, Océ Technologies B.V., The Netherlands (Sec. 5.3, p. 691) [s1]
- No own publication is cited for it (Sec. 5.3, p. 691) [s1]

## Paradigm

- Rule-based with decision-tree classification: connected-component analysis, run-length smearing, decision trees (Sec. 5.3, p. 691) [s1]

## Inputs / outputs

- Input: binarised page image as given by the competition (Sec. 3, p. 689) [s1]
- Output: polygonal regions labelled with the competition types (Sec. 5.3, p. 691) [s1]

## Key idea (≤5 lines)

- Classify connected components (small/normal/large character, photograph, graphic, vertical/horizontal line, noise) with a manually built decision tree on width, height, pixel count etc. (Sec. 5.3, p. 691) [s1]
- Split into three images: (a) graphics, photos, noise; (b) lines; (c) text, with blocks dominated by large characters split off as headers (c2) from normal/small text (c1) (Sec. 5.3, p. 691) [s1]
- Join components of (c1) and (a) into blocks with run-length smearing (`concept/rlsa`); classify blocks with a trained decision tree on component class statistics; each line in (b) is a separator; headers (c2) grouped by connected-component grouping with a text check (Sec. 5.3, p. 691) [s1]
- Blocks are bounding boxes; polygons come from a whitespace covering of the smeared text image intersected with the boxes (`concept/whitespace-analysis`) (Sec. 5.3, p. 691) [s1]

## Reported results

- ICDAR2003 PSC test set (32 pages): averaged SM 29.1; averaged EDM text 58.96, graphics 12.49, line-art 55.88, separator 14.28, noise 2.78; rows in `results/inbox/L-000040.csv` (Fig. 3, p. 691; Fig. 4, p. 692) [s1]
- Highest averaged SM and highest averaged text EDM of the three entries (Sec. 6, p. 691; Fig. 4, p. 692) [s1]

## Code / weights

- None mentioned (Sec. 5.3, p. 691) [s1]

## Compute

- Not stated (Sec. 5.3, p. 691) [s1]
