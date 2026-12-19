---
id: method/icdar2003-psc-dan
type: method
title: DAN (ICDAR2003 PSC entry, University of Rome "La Sapienza")
aliases: ["DAN method", "DAN system", "DAN segmentation and classification engine"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2003-1227750, authors' copy: Sec. 5.1 p. 690, Sec. 6 p. 691, Fig. 3 p. 691, Fig. 4 p. 692. Read 2026-12-19. Description written by the competition organisers."
links: [paper/doi-10-1109-icdar-2003-1227750, dataset/icdar2003-page-segmentation-competition, metric/match-table-f-measure]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Page segmentation and classification system submitted to the ICDAR2003 PSC by L. Cinque, S. Levialdi and A. Malizia, University of Rome "La Sapienza" (Sec. 5.1, p. 690) [s1]
- Fuller description in ref. [9]: Cinque, Levialdi, Malizia, De Rosa, "DAN: an automatic segmentation and classification engine for paper documents", DAS 2002, LNCS 2423, pp. 491-502 (Sec. 5.1, p. 690; References, p. 692) [s1]

## Paradigm

- Rule-based: split-and-merge with local and global operators (Sec. 5.1, p. 690) [s1]

## Inputs / outputs

- Input: binarised page image as given by the competition (Sec. 3, p. 689) [s1]
- Output: segmented regions with attributes such as type and size, in an XML file (Sec. 5.1, p. 690) [s1]

## Key idea (≤5 lines)

- Four modules: preprocessor (removes portions considered noise), split, merge, classification (Sec. 5.1, p. 690) [s1]
- Split module applies a quad-tree technique to cut the page into small blocks (Sec. 5.1, p. 690) [s1]
- Merge module applies a pre-classification criterion with local operators and variable thresholds, merging similar regions (Sec. 5.1, p. 690) [s1]
- Classification module uses global operators and is called the "brain" of the system (Sec. 5.1, p. 690) [s1]

## Reported results

- ICDAR2003 PSC test set (32 pages): averaged SM 24.68; averaged EDM text 41.29, graphics 6.29, line-art 0, separator 0, noise 0; rows in `results/inbox/L-000040.csv` (Fig. 3, p. 691; Fig. 4, p. 692) [s1]

## Code / weights

- None mentioned (Sec. 5.1, p. 690) [s1]

## Compute

- Not stated (Sec. 5.1, p. 690) [s1]
