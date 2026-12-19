---
id: method/icdar2007-psc-tsinghua2
type: method
title: "Tsinghua method TH2 (ICDAR2007 PSC entry, Tsinghua University)"
aliases: ["TH2", "TH2 method", "Tsinghua2", "2007-TH2", "second Tsinghua method"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2007-4377121, authors' copy (PDF p. 1 = p. 1279): Sec. 5.1 pp. 1281-1282; Sec. 6 p. 1282; Sec. 7 pp. 1282-1283; Figs. 3-4 p. 1283; refs [2], [9], [10] p. 1283. Local file data/papers/page-segmentation-competition-2007.pdf, sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604. Read 2026-12-19. Description written by the competition organisers from the participants' submission."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s2
    where: "paper/doi-10-1109-icdar-2009-275, Fig. 6 (table under the chart), p. 1374: row label 'Tsinghua2'; checked on a 200 dpi render of local copy data/papers/icdar-2009-page-segmentation-competition-2009.pdf, PDF p. 5, on 2026-12-19"
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, ICDAR 2009), Table 1 'Results on the ICDAR 2007 set', PDF p. 5: row label '2007-TH2'; checked in local copy data/papers/hybrid-page-layout-analysis-via-tab-stop-detection-2009.pdf on 2026-12-19"
  - url: https://api.crossref.org/works/10.1006/cviu.1998.0691   # s4
    where: "Crossref record fetched 2026-12-19 by bibliographic query: title 'Page Segmentation Using the Description of the Background', author Antonacopoulos, Computer Vision and Image Understanding 70(3), pp. 350-369; matches ref. [10] of s1"
links: [paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2009-257, dataset/icdar2007-page-segmentation-competition, metric/match-table-f-measure, metric/prima-measure, metric/f-measure, metric/recall, metric/precision, method/icdar2007-psc-tsinghua1, method/icdar2007-psc-besus]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Second of two page segmentation methods submitted to the ICDAR2007 Page Segmentation Competition by D. Wen and X. Ding, Tsinghua University (State Key Laboratory of Intelligent Technology and Systems), Beijing (Sec. 5.1, p. 1281) [s1]
- Developed as part of an effort to build a multi-language page segmentation method; an improved version of the method the same group submitted to the ICDAR2005 competition (ref. [2]) (Sec. 5.1, p. 1281) [s1]
- Called "TH2" in the 2007 report (Sec. 5.1, p. 1282) [s1], "Tsinghua2" in the ICDAR2009 PSC report (Fig. 6, p. 1374) [s2] and "2007-TH2" in Smith 2009 (Table 1, PDF p. 5) [s3]
- No paper by the method's own authors is cited for TH2 in the 2007 report; the competition report is the only description found (Sec. 5.1, pp. 1281-1282; refs p. 1283) [s1]

## Paradigm

- Rule-based, bottom-up: aggregates connected components incrementally into hierarchical layout structures, then adds a background analysis step for text region contours (Sec. 5.1, pp. 1281-1282) [s1]

## Inputs / outputs

- Input: page image; the competition images were bi-level (Sec. 3, p. 1280) [s1]
- Output: text regions as isothetic polygons; graphics and image regions as bounding boxes, a step inherited from TH1 (Sec. 5.1, p. 1282) [s1]
- Scored on text, graphics, line-art and separator entities (Fig. 3, p. 1283) [s1]

## Key idea (≤5 lines)

- Shared kernel with TH1: a Text Line Extraction (TLE) module, meant for magazines or newspapers, regular or irregular layouts, English or Chinese or other languages; step 1 merges connected components by 4-direction Nearest Neighbour Connecting Strength (ref. [9]), step 2 fits text lines using background separators, single-line consistency and neighbouring-line consistency (Sec. 5.1, pp. 1281-1282) [s1]
- TH2 takes TH1's results as foreground information and traces the contours of textual regions with a background analysis method (ref. [10]) (Sec. 5.1, p. 1282) [s1]
- Ref. [10] is A. Antonacopoulos, "Page Segmentation Using the Description of the Background", CVIU 70(3), 1998, pp. 350-369 (refs, p. 1283) [s1]; Crossref resolves it to DOI 10.1006/cviu.1998.0691 [s4]
- Neighbouring textual regions are glued and output as isothetic polygonal regions (Sec. 5.1, p. 1282) [s1]

## Reported results

ICDAR2007 PSC report, 32-image evaluation set, `metric/match-table-f-measure` (rows in `results/inbox/L-000147.csv`, not yet merged into results.csv):
- Averaged SM 55.46%, second of three entries (BESUS 55.75%, TH1 51.75%) (Fig. 4, p. 1283; Sec. 6, p. 1282) [s1]
- Averaged EDM_i: text 58.56%, graphics 14.90%, line-art 0.00%, separator 64.38% (Fig. 3, p. 1283; Sec. 6, p. 1282) [s1]
- Tied with TH1 for the highest averaged separator EDM_i of the three entries (Sec. 6, p. 1282) [s1]

Rows already in `results/results.csv` (23 rows, all `reported`, none reproduced):
- r-1007 to r-1009: PRImA measure (2009 version) on the ICDAR2007 evaluation set, Non-text / Text / Overall = 36.58 / 72.93 / 65.70 (pct) (Fig. 6, p. 1374) [s2]
- r-1030 to r-1034: PRImA metric, Noise / Sep / Text / Image / Overall = 67.6 / 79.6 / 72.9 / 48.4 / 65.7 (pct) (Table 1, PDF p. 5) [s3]
- r-1050 to r-1054: F-measure, same columns = 79.2 / 80.6 / 92.3 / 72.4 / 88.6 (pct) (Table 1, PDF p. 5) [s3]
- r-1070 to r-1074: recall, same columns = 65.6 / 79.5 / 97.2 / 66.9 / 90.2 (pct) (Table 1, PDF p. 5) [s3]
- r-1090 to r-1094: precision, same columns = 100.0 / 81.7 / 87.9 / 79.0 / 87.0 (pct) (Table 1, PDF p. 5) [s3]
- The three sources use different metrics on the same set; values are not comparable across metrics (Sec. 4, p. 1281) [s1] (Fig. 6, p. 1374) [s2] (Table 1, PDF p. 5) [s3]

## Code / weights

- None mentioned; the competition report links no participant code (Sec. 5.1, pp. 1281-1282; whole paper) [s1]

## Compute

- Not stated (Sec. 5.1, pp. 1281-1282) [s1]

## Open questions

- No method paper by Wen and Ding for TH2 is cited in the 2007 report; the ICDAR2005 PSC report (lead L-000051) may describe the earlier version.
- Ref. [10] (Antonacopoulos 1998, background description) was not read; proposed as `leads/inbox/L-000167-1.json`.
- Ref. [9] (Chen, Ding et al., ICIP 2000) is already proposed in `leads/inbox/L-000166-1.json`.
- Whether the ICDAR2009 PSC and Smith 2009 scored the same TH2 output files as the 2007 report is not stated in the sources as checked.
