---
id: method/icdar2007-psc-besus
type: method
title: "BESUS method (ICDAR2007 PSC entry, Bengal Engineering and Science University, Shibpur)"
aliases: ["BESUS", "BESUS method", "2007-Besus"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2007-4377121, authors' copy (PDF p. 1 = p. 1279): Sec. 5.2 p. 1282; Sec. 6 p. 1282; Sec. 7 pp. 1282-1283; Figs. 3-4 p. 1283; refs [1]-[2], [11]-[14] p. 1283. Local file data/papers/page-segmentation-competition-2007.pdf, sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604. Read 2026-12-19. Description written by the competition organisers from the participants' submission."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s2
    where: "paper/doi-10-1109-icdar-2009-275, Fig. 6, p. 1374: PRImA measure on the ICDAR2007 evaluation set, ICDAR2007 entrants included"
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, ICDAR 2009), Table 1, PDF p. 5: row label '2007-Besus'; checked in local copy data/papers/hybrid-page-layout-analysis-via-tab-stop-detection-2009.pdf on 2026-12-19"
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s4
    where: "paper/doi-10-1109-icdar-2003-1227750, Sec. 5.2 'The ISI method', p. 690: submitted by S.P. Chowdhury, A.K. Das, S. Mandal and B. Chanda (ISI Calcutta); checked in local copy data/papers/icdar-2003-page-segmentation-competition-2003.pdf on 2026-12-19"
links: [paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2003-1227750, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2009-257, paper/doi-10-1109-icdar-2007-4376989, dataset/icdar2007-page-segmentation-competition, metric/match-table-f-measure, metric/prima-measure, metric/f-measure, metric/recall, metric/precision, method/icdar2003-psc-isi, method/icdar2007-psc-tsinghua1, method/icdar2007-psc-tsinghua2]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- Page segmentation and region classification system submitted to the ICDAR2007 Page Segmentation Competition (Sec. 5.2, p. 1282) [s1]
- Submitted by S.P. Chowdhury, S. Mandal and A.K. Das (Bengal Engineering and Science University, Shibpur, India) with B. Chanda (Indian Statistical Institute, Calcutta); "BESUS" stands for the university's name (Sec. 5.2, p. 1282) [s1]
- The organisers describe it as a later version of the methods the same authors submitted to the ICDAR2003 and ICDAR2005 competitions (refs [1]-[2]) (Sec. 5.2, p. 1282) [s1]
- The ICDAR2003 report lists an "ISI method" by the same four authors, carded as `method/icdar2003-psc-isi` (Sec. 5.2, p. 690) [s4]
- Called "2007-Besus" in Smith's ICDAR 2009 comparison (Table 1, PDF p. 5) [s3]

## Paradigm

- Rule-based: a system of mathematical-morphology modules (ref. [11]) (Sec. 5.2, p. 1282) [s1]

## Inputs / outputs

- Input: page image; the method works on greyscale, so the bi-level competition images are first turned into a pseudo-greyscale image (Sec. 5.2, step 2, p. 1282) [s1]
- Output: regions of the competition entity types; the report scores it on text, graphics, line-art and separator (Fig. 3, p. 1283) [s1]
- Stated scope: Manhattan and non-Manhattan layouts, text in any orientation (Sec. 5.2, p. 1282) [s1]

## Key idea (≤5 lines)

- 1 Pre-processing: skew correction (not needed on the competition set) and finding the information zone by omitting boundary noise (Sec. 5.2, step 1, p. 1282) [s1]
- 2 Graphics: pseudo-greyscale via a low-pass adaptive filter based on object size and frequency; morphological open and close give an "OCF matrix" (ref. [12]) used to find and remove graphics regions (Sec. 5.2, step 2, p. 1282) [s1]
- 3 Line art: an extended mask region groups components; line art is found because it lacks the regular band structure of text lines, and removed (ref. [13]) (Sec. 5.2, step 3, p. 1282) [s1]
- 4 Text: a vertical window of size 2(Textht+Gapht), set from statistical estimates of text-band height and line gap, gives rough text lines; refined with features such as pen width (ref. [14]) (Sec. 5.2, step 4, p. 1282) [s1]

## Reported results

ICDAR2007 PSC report, 32-image evaluation set, `metric/match-table-f-measure` (rows in `results/inbox/L-000147.csv`, not yet merged into results.csv):
- Averaged SM 55.75% vs TH2 55.46% and TH1 51.75% (Fig. 4, p. 1283; Sec. 6, p. 1282) [s1]
- Averaged EDM_i: text 68.29%, graphics 0.73%, line-art 14.52%, separator 0.00% (Fig. 3, p. 1283) [s1]
- Highest averaged EDM_i of the three entries for text and line-art (Sec. 6, p. 1282; Sec. 7, p. 1283) [s1]

Rows already in `results/results.csv` (all `reported`, none reproduced):
- r-1001 to r-1003: PRImA measure (2009 version) on the ICDAR2007 evaluation set, Non-text 35.63, Text 37.68, Overall 35.85 (pct) (Fig. 6, p. 1374) [s2]
- r-1020 to r-1024: PRImA metric, Noise / Sep / Text / Image / Overall = 86.8 / 76.9 / 37.4 / 42.5 / 35.9 (pct) (Table 1, PDF p. 5) [s3]
- r-1040 to r-1044: F-measure, same columns = 62.9 / 76.2 / 95.8 / 57.2 / 90.2 (pct) (Table 1, PDF p. 5) [s3]
- r-1060 to r-1064: recall, same columns = 65.7 / 71.7 / 94.9 / 67.0 / 88.2 (pct) (Table 1, PDF p. 5) [s3]
- r-1080 to r-1084: precision, same columns = 60.4 / 81.3 / 96.7 / 50.0 / 92.2 (pct) (Table 1, PDF p. 5) [s3]
- The three sources use different metrics on the same set; values are not comparable across metrics (Sec. 4 p. 1281) [s1] (Fig. 6 p. 1374) [s2] (Table 1 PDF p. 5) [s3]

## Code / weights

- None mentioned; the competition report links no participant code (Sec. 5.2, p. 1282; whole paper) [s1]

## Compute

- Not stated (Sec. 5.2, p. 1282) [s1]

## Open questions

- The full method papers (refs [11]-[14] of the 2007 report) were not read here; Chowdhury et al., ICDAR 2007 is lead L-000126. Details such as the OCF matrix, filter sizes and thresholds are not in the competition report.
- Whether the 2009 PSC and Smith 2009 scored the same BESUS output files as the 2007 report is not stated in this card's sources as checked.
