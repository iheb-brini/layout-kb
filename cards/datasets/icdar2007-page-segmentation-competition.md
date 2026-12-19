---
id: dataset/icdar2007-page-segmentation-competition
type: dataset
title: ICDAR2007 Page Segmentation Competition dataset
aliases: ["ICDAR2007 PSC dataset", "ICDAR2007 evaluation set", "32-image ICDAR2007 evaluation set", "ICDAR2007 test set"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2007-4377121 (Antonacopoulos, Gatos, Bridson, ICDAR 2007, pp. 1279-1283), authors' copy: Sec. 2 p. 1280, Sec. 3 pp. 1280-1281, Sec. 4 p. 1281, Sec. 6 p. 1282, Figs. 1-4, Acknowledgement p. 1283. Read in full 2026-12-19 (scout, L-000147)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf                     # s2
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC report), authors' copy: Sec. 1 p. 1370, Sec. 6 p. 1373, Fig. 6 p. 1374. Re-read 2026-12-19 from data/papers/icdar-2009-page-segmentation-competition-2009.pdf (scout, L-000147)."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf                   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, Hybrid Page Layout Analysis via Tab-Stop Detection, ICDAR 2009), Sec. 7 'Testing and results' and Table 1, PDF p. 5. First taken from that paper card (scout, L-000039); re-read by the curator 2026-12-19 (L-000456) from data/papers/hybrid-page-layout-analysis-via-tab-stop-detection-2009.pdf."
links: [paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2009-257, dataset/prima-lad, dataset/icdar2003-page-segmentation-competition, dataset/icdar2009-page-segmentation-competition, metric/match-table-f-measure, metric/prima-measure, metric/f-measure, method/icdar2007-psc-besus, method/icdar2007-psc-tsinghua1, method/icdar2007-psc-tsinghua2, method/tesseract-tab-stop-layout, method/fraunhofer-newspaper-segmenter, method/dice]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from the competition report, which is the only primary description found (scout, L-000147). The curator may decide to fold it into `dataset/prima-lad` as a subset [s1]

## What it is (≤5 lines)

- Training and evaluation data of the ICDAR2007 Page Segmentation Competition, for page segmentation and region classification (Sec. 2, p. 1279; Sec. 3, p. 1280) [s1]
- A subset of a "significantly updated dataset" to be released by the PRImA lab, with richer XML ground truth (Sec. 3, p. 1280) [s1]
- Evaluation set: 32 bi-level, deskewed page images of technical articles and magazine pages (Sec. 3, p. 1280) [s1]
- Later reused as a benchmark: the ICDAR2009 PSC re-scored its own and the 2007 methods on "the 32-image ICDAR2007 evaluation set" (Sec. 6 p. 1373; Fig. 6 p. 1374) [s2]
- Smith 2009 compared Tesseract with the three 2007 entrants on the "ICDAR2007 test set" (Sec. 7 and Table 1, PDF p. 5) [s3]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Scanned pages from "commonly-occurring publications"; evaluation set 47% technical articles (not necessarily Manhattan) and 53% magazine pages (Sec. 2 p. 1279; Sec. 3 p. 1280) | [s1] |
| Pages (train/val/test) | Evaluation: 32 page images (Sec. 3 p. 1280; Sec. 6 p. 1282). Training set: size not stated. No validation split (Sec. 2-3, p. 1280) | [s1] |
| Classes (exact list) | text, graphics, line art, separator (graphical line segments between regions), noise; simplified from the general dataset's types (Sec. 3, p. 1281) | [s1] |
| Annotation format | One XML file per page (format of the general dataset), regions as isothetic polygons; produced with a semi-automated tool; an XML viewer was given to participants (Sec. 3, pp. 1280-1281) | [s1] |
| Image format | Bi-level (originals in colour); deskewed and cleaned of artefacts (Sec. 3, p. 1280) | [s1] |
| Licence | Not stated in the source (whole paper) | [s1] |
| Access | Registered competition participants downloaded training data and, one week before closing, the evaluation images; no public release stated (Sec. 2, p. 1280) | [s1] |
| Download URL(s) and size | Not stated in the source (whole paper) | [s1] |
| Official metric + eval script | 2007: pixel-based MatchScore, EDM per entity and SM (`metric/match-table-f-measure`), weights 1/0.75/0.75/1/0.75/0.75; evaluation system not released (Sec. 2 p. 1280; Sec. 4 p. 1281; Sec. 6 p. 1282) | [s1] |
| Later metrics on this set | PRImA measure (`metric/prima-measure`) in the ICDAR2009 PSC (Sec. 6 p. 1373; Fig. 6 p. 1374) | [s2] |
| Later metrics on this set (cont.) | PRImA metric, F-measure, recall, precision in Smith 2009, "computed on only the 2007 test set"; the author thanks "Apostolos Antonocopoulos [sic] for providing these results" (Sec. 7 and Table 1, PDF p. 5) | [s3] |
| Funding / creation | Google supported creation of the dataset (Acknowledgement, p. 1283) | [s1] |

## Known issues (label noise, overlaps, leakage)

- Noise regions were too few to report: "noise" omitted from the per-entity results (Sec. 6, p. 1282) [s1]
- The same methods get very different numbers on this set depending on the metric: BESUS SM 55.75% under the 2007 metric (Fig. 4, p. 1283) [s1]
- Smith 2009 prints for 2007-Besus a PRImA Overall of 35.9 and an F-measure Overall of 90.2 on the same test set (Table 1, PDF p. 5) [s3]
- The ICDAR2009 organisers note that on their evaluation "the F-measure results are close" while the PRImA measure is "clearer and more informative"; rows on this set are comparable only within one metric (see `metric/f-measure`, `metric/prima-measure`) (Sec. 7, p. 1374) [s2]
- The evaluation set is small (32 images) and bi-level only (Sec. 3, p. 1280) [s1]

## Reported results

Rows in `results/results.csv` that use this dataset (122 rows, all `reported`, 0 reproduced, recounted by the curator on 2026-12-19, L-000456):
- r-0983 to r-1009: ICDAR2009 PSC Fig. 6, PRImA measure Non-text / Text / Overall for 9 methods (DICE, Fraunhofer, REGIM-ENIS, Tesseract, FineReader 8.1, OCRopus 0.3.1, BESUS, TH1, TH2) (Fig. 6, p. 1374) [s2]
- r-1020 to r-1039 (PRImA metric), r-1040 to r-1059 (F-measure), r-1060 to r-1079 (recall), r-1080 to r-1099 (precision): Smith 2009 Table 1, columns Noise / Sep / Text / Image / Overall for 2007-Besus, 2007-TH1, 2007-TH2, Tesseract (Table 1, PDF p. 5) [s3]
- r-1759 to r-1773 (`metric/match-table-f-measure`): 15 rows from the 2007 report itself, EDM per entity (Fig. 3) and SM (Fig. 4) for BESUS, TH1, TH2 (Figs. 3-4, p. 1283) [s1]

## Local copy (dataset agent fills)

- Not downloaded (scout lead). Proposed `download_dataset` lead: `leads/inbox/L-000147-1.json`

## Open questions

- Is the 2007 training/evaluation subset publicly downloadable today, and under which licence? The report names no URL or licence. A web search on 2026-12-19 found no download page for it; the PRImA layout dataset (`dataset/prima-lad`) is the likely parent, but which of its pages form the 32-image set is not documented in the sources read.
- Size of the training set: not stated in s1.
- Smith 2009 does not state the test-set size; that it is the same 32 images as s1/s2 is assumed by the row labels, not stated in s3.
- Curator L-000456 (2026-12-19): every claim line was checked against s1, s2 and s3. One line failed: the Facts row said the Smith 2009 values were "computed by A. Antonacopoulos"; s3 says only that he provided them (Sec. 7, PDF p. 5). Who computed them, and with which version of the evaluation tool, is not stated. The row now quotes s3. The results pointer to `results/inbox/L-000147.csv` now gives the merged ids r-1759 to r-1773.
