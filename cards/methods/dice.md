---
id: method/dice
type: method
title: DICE (Document Image Content Extraction), ICDAR2009 PSC entry
aliases: ["Document Image Content Extraction", "DICE system"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-275, authors' copy: Sec. 5.1 p. 1372, Fig. 3-6 pp. 1373-1374, refs [7]-[8] p. 1374. Read 2026-12-19. Description written by the competition organisers from the method authors' account."
links: [paper/doi-10-1109-icdar-2009-275, metric/prima-measure, dataset/icdar2009-page-segmentation-competition]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Submitted to the ICDAR2009 Page Segmentation Competition by Chang An, Sui-yu Wang and Henry Baird, Lehigh University, USA (Sec. 5.1, p. 1372) [s1]
- Classifies individual pixels by content type instead of segmenting regions, "to avoid the arbitrariness and restrictiveness of limited families of region shapes" (Sec. 5.1, p. 1372) [s1]
- Designed as a first step before "classical" layout analysis, which would then split text into blocks and columns (Sec. 5.1, p. 1372) [s1]

## Paradigm

- Other: per-pixel content classification with iterated post-classification (Sec. 5.1, p. 1372) [s1]

## Inputs / outputs

- Input: page image (Sec. 5.1, p. 1372) [s1]
- Output: per-pixel class labels, primarily machine-print text, handwriting text and photograph; for the competition turned into polygons (Sec. 5.1, p. 1372) [s1]

## Key idea (≤5 lines)

- Step 1: pixel classification (ref. [7], Baird, Moll, An, DRR XIV 2007) (Sec. 5.1, p. 1372) [s1]
- Step 2: post-classification that enforces local uniformity without restricting region shape (ref. [8], An, Baird, Xiu, ICDAR2007) (Sec. 5.1, p. 1372) [s1]
- Competition adapter, in MATLAB: per-class masks, removal of isolated pixels, iterated open/close to drop small regions, contour extraction to polygons (Sec. 5.1, p. 1372) [s1]

## Reported results

- ICDAR2009 set: F-measure Overall 90.09%; PRImA measure Overall 35.31% (Fig. 3 p. 1373; Fig. 5 p. 1374; rows in `results/inbox/L-000037.csv`) [s1]
- The organisers note precision/recall-type metrics suit this method better than region- and reading-order-aware metrics (Sec. 5.1, p. 1372) [s1]

## Code / weights

- None found in the source (Sec. 2, p. 1371) [s1]

## Compute

- Not stated (Sec. 5.1, p. 1372) [s1]
