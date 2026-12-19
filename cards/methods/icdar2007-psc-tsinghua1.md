---
id: method/icdar2007-psc-tsinghua1
type: method
title: "Tsinghua method TH1 (ICDAR2007 PSC entry, Tsinghua University)"
aliases: ["TH1", "TH1 method", "Tsinghua1", "2007-TH1", "first Tsinghua method"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2007-4377121, authors' copy (PDF p. 1 = p. 1279): Sec. 5.1 pp. 1281-1282; Sec. 6 p. 1282; Sec. 7 pp. 1282-1283; Figs. 3-4 p. 1283; refs [2], [9], [10] p. 1283. Local file data/papers/page-segmentation-competition-2007.pdf, sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604. Read 2026-12-19. Description written by the competition organisers from the participants' submission."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s2
    where: "paper/doi-10-1109-icdar-2009-275, Fig. 6 (table under the chart), p. 1374: row label 'Tsinghua1'; Sec. 6 text, p. 1373 (PDF p. 4), says Fig. 6 is on the 32-image ICDAR2007 evaluation set. Checked on a 200 dpi render of local copy data/papers/icdar-2009-page-segmentation-competition-2009.pdf, PDF p. 5, on 2026-12-19"
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, ICDAR 2009), Table 1 'Results on the ICDAR 2007 set', PDF p. 5: row label '2007-TH1'; checked in local copy data/papers/hybrid-page-layout-analysis-via-tab-stop-detection-2009.pdf on 2026-12-19"
links: [paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2009-257, dataset/icdar2007-page-segmentation-competition, metric/match-table-f-measure, metric/prima-measure, metric/f-measure, metric/recall, metric/precision, method/icdar2007-psc-tsinghua2, method/icdar2007-psc-besus]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- First of two page segmentation methods submitted to the ICDAR2007 Page Segmentation Competition by D. Wen and X. Ding, Tsinghua University (State Key Laboratory of Intelligent Technology and Systems), Beijing (Sec. 5.1, p. 1281) [s1]
- Developed as part of an effort to build a multi-language page segmentation method; an improved version of the method the same group submitted to the ICDAR2005 competition (ref. [2]) (Sec. 5.1, p. 1281) [s1]
- Called "TH1" in the 2007 report (Sec. 5.1, p. 1282) [s1], "Tsinghua1" in the ICDAR2009 PSC report (Fig. 6, p. 1374) [s2] and "2007-TH1" in Smith 2009 (Table 1, PDF p. 5) [s3]
- No paper by the method's own authors is cited for TH1 in the 2007 report; the competition report is the only description found (Sec. 5.1, pp. 1281-1282; refs p. 1283) [s1]

## Paradigm

- Rule-based, bottom-up: aggregates connected components incrementally into hierarchical layout structures (Sec. 5.1, p. 1281) [s1]

## Inputs / outputs

- Input: page image; the competition images were bi-level (Sec. 3, p. 1280) [s1]
- Output: rectangular regions only, each region represented by its bounding rectangle (Sec. 5.1, p. 1282) [s1]
- Non-rectangular (isothetic) text regions are split into several rectangular sub-regions; irregular graphics and image regions are output as bounding boxes, which may overlap other regions (Sec. 5.1, p. 1282) [s1]
- Scored on text, graphics, line-art and separator entities (Fig. 3, p. 1283) [s1]

## Key idea (≤5 lines)

- Shared kernel with TH2: a Text Line Extraction (TLE) module, meant for magazines or newspapers, regular or irregular layouts, English or Chinese or other languages (Sec. 5.1, p. 1281) [s1]
- TLE step 1, Candidate Line Merging: connected components are merged by their 4-direction Nearest Neighbour Connecting Strength (ref. [9], Chen, Ding et al., ICIP 2000) (Sec. 5.1, p. 1281) [s1]
- TLE step 2, Text Line Fitting: two neighbouring candidate lines merge when there is no background column separator between them, the merged line is consistent in character size, alignment and spacing, and at least one common vertical neighbour line suggests the merge (Sec. 5.1, pp. 1281-1282) [s1]
- Regions are then formed from the TLE results; TH1 differs from TH2 only in region shape: rectangles for TH1, isothetic polygons for TH2 text (Sec. 5.1, p. 1282) [s1]

## Reported results

ICDAR2007 PSC report, 32-image evaluation set, `metric/match-table-f-measure` (rows in `results/inbox/L-000147.csv`, not yet merged into results.csv):
- Averaged SM 51.75%, lowest of the three entries (BESUS 55.75%, TH2 55.46%) (Fig. 4, p. 1283; Sec. 6, p. 1282) [s1]
- Averaged EDM_i: text 53.82%, graphics 17.32%, line-art 0.00%, separator 64.38% (Fig. 3, p. 1283; Sec. 6, p. 1282) [s1]
- Highest averaged EDM_i of the three entries for graphics; tied with TH2 for separators (Sec. 6, p. 1282) [s1]

Rows already in `results/results.csv` (23 rows, all `reported`, none reproduced):
- r-1004 to r-1006: PRImA measure (2009 version) on the ICDAR2007 evaluation set, Non-text / Text / Overall = 34.91 / 76.12 / 67.59 (pct) (Fig. 6, p. 1374) [s2]
- r-1025 to r-1029: PRImA metric, Noise / Sep / Text / Image / Overall = 68.0 / 79.7 / 76.1 / 46.2 / 67.6 (pct) (Table 1, PDF p. 5) [s3]
- r-1045 to r-1049: F-measure, same columns = 79.2 / 80.7 / 91.9 / 72.1 / 88.2 (pct) (Table 1, PDF p. 5) [s3]
- r-1065 to r-1069: recall, same columns = 65.6 / 79.5 / 96.9 / 66.4 / 89.8 (pct) (Table 1, PDF p. 5) [s3]
- r-1085 to r-1089: precision, same columns = 100.0 / 81.9 / 87.4 / 79.0 / 86.7 (pct) (Table 1, PDF p. 5) [s3]
- The three sources use different metrics on the same set; values are not comparable across metrics (Sec. 4, p. 1281) [s1] (Fig. 6, p. 1374) [s2] (Table 1, PDF p. 5) [s3]

## Code / weights

- None mentioned; the competition report links no participant code (Sec. 5.1, pp. 1281-1282; whole paper) [s1]

## Compute

- Not stated (Sec. 5.1, pp. 1281-1282) [s1]

## Open questions

- No method paper by Wen and Ding for TH1 is cited in the 2007 report; the ICDAR2005 PSC report (lead L-000051) may describe the earlier version.
- Ref. [9] (Chen, Ding et al., ICIP 2000, Chinese newspaper layout) defines the Nearest Neighbour Connecting Strength; not read here, proposed as `leads/inbox/L-000166-1.json`.
- Whether the ICDAR2009 PSC and Smith 2009 scored the same TH1 output files as the 2007 report is not stated in the sources as checked.
