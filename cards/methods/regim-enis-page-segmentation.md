---
id: method/regim-enis-page-segmentation
type: method
title: "REGIM-ENIS steerable-pyramid page segmentation (Benjelil et al.)"
aliases: ["REGIM-ENIS", "REGIM-ENIS method", "Steerable pyramid based complex documents images segmentation", "Benjelil steerable pyramid segmentation"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20211025204748/http://www.cvc.uab.es/icdar2009/papers/3725a833.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-288 (Benjelil, Kanoun, Mullot, Alimi, ICDAR 2009, pp. 833-837), proceedings file via Wayback, sha256 7f04281b44ef5f3721d87dbc8c64da130f673a73dcb2f71ae51a498430d8583b. Read in full 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s2
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC), authors' copy: Sec. 5.3 p. 1373; Fig. 3 p. 1373; Fig. 4-6 p. 1374. Read 2026-12-19."
links: [paper/doi-10-1109-icdar-2009-288, paper/doi-10-1109-icdar-2009-275, dataset/regim-official-complex-documents, dataset/icdar2009-page-segmentation-competition, dataset/icdar2007-page-segmentation-competition, metric/correct-segmentation-rate, metric/prima-measure, metric/f-measure]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Name: "REGIM-ENIS" is the name the ICDAR2009 PSC organisers gave to the entry submitted by Mohamed Benjelil of REGIM at ENIS, Sfax, Tunisia (Sec. 5.3, p. 1373) [s2]
The PSC report cites no paper for it; the defining paper used here is Benjelil et al., ICDAR 2009, same author and lab, which describes the steerable-pyramid text/non-text stage (Sec. 5.3 p. 1373; refs p. 1374) [s2] [s1]
The PSC report names a second stage, script identification of printed and handwritten regions, that this paper does not describe (Sec. 5.3, p. 1373) [s2] [s1]

## What it is (≤5 lines)

- Page segmentation and text / non-text region classification based on the steerable pyramid transform (Abstract, p. 833) [s1]
- Designed for noisy, deformed, multilingual, multi-script complex official documents with tables, logos, stamps, handwriting and photos (Abstract, p. 833) [s1]
- PSC description: "designed primarily for degraded multi-script multi-lingual complex official documents"; two stages, steerable-pyramid segmentation into text / non-text, then script identification (Sec. 5.3, p. 1373) [s2]

## Paradigm

- Other: texture-based classical method (morphological region extraction + steerable-pyramid statistics + k-means or KNN classifier); the authors place texture and Gabor methods among hybrid techniques (Sec. 2 p. 833; Sec. 4 pp. 835-836) [s1]

## Inputs / outputs

- Input: scanned document image (Fig. 4, p. 835) [s1]
- Output: region bounding boxes labelled text or non-text; the example result also marks noise (Fig. 5d, 5f, p. 835) [s1]
- For the PSC, outputs were scored as regions against PAGE ground truth by the organisers; the submission format is not described for this entry (Sec. 2 p. 1371; Sec. 5.3 p. 1373) [s2]

## Key idea (≤5 lines)

- Text and non-text are treated as different textures; text has regular frequency, orientation, size, stroke thickness and spacing (Sec. 4, p. 835) [s1]
- Morphological filtering, then dilation with horizontal and vertical structuring elements gives a region mask (Sec. 4, p. 835) [s1]
- Per region: mean, variance, homogeneity and energy of each steerable-pyramid sub-band (best setting sp3filter, 4 orientations, 2 levels) (Sec. 4 p. 836; Sec. 5 p. 836) [s1]
- Classification by 2-class k-means per document (larger cluster = text) or KNN (K = 5 best) (Sec. 4-5, p. 836) [s1]

## Reported results

From the defining paper, 42 rows in `results/inbox/L-000184.csv` (not yet merged into `results/results.csv`) [s1]
- Own 1000-document set, k-means: R 94.83%, P 92.33%, CSR 93.44%; KNN: R 89.26%, P 86.79%, CSR 88.56% (Table 1, p. 836) [s1]
- Per document type and vs Gabor filter bank: Tables 2-4 (pp. 836-837); details on `paper/doi-10-1109-icdar-2009-288` [s1]

From the ICDAR2009 PSC report, scored by the organisers; rows already in `results/results.csv` (12 rows, all `reported`, none reproduced) [s2]
- r-0943, r-0944, r-0945: F-measure Non-text 67.13, Text 91.73, Overall 87.82 (%), ICDAR2009 set (Fig. 3, p. 1373) [s2]
- r-0963 to r-0966: PRImA measure per region type, Image 54.42, Noise 82.77, Separator 74.53, Text 15.44 (%), ICDAR2009 set, all types equally weighted (Fig. 4, p. 1374) [s2]
- r-0975, r-0976: PRImA measure Overall 20.81 and Overall text-weighted 13.94 (%), ICDAR2009 set (Fig. 5, p. 1374) [s2]
- r-0989, r-0990, r-0991: PRImA measure Non-text 44.70, Text 9.14, Overall 16.08 (%), 32-image ICDAR2007 set (Fig. 6, p. 1374) [s2]
- No reproduced result exists [s2]

## Code / weights

- None found: neither the paper nor the PSC report gives a code link (pp. 833-837; Sec. 2 p. 1371) [s1] [s2]

## Compute

- Not stated in the paper (pp. 833-837) [s1]
