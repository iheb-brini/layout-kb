---
id: metric/match-table-f-measure
type: metric
title: Match-score-table F-measure (detection rate / recognition rate, one2one / one2many / many2one)
aliases: ["DR/RR F-measure", "pixel-level evaluation framework", "PLEF", "MatchScore F-measure", "ICDAR 2003 page segmentation F-measure"]
blocks: [B0, B3]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 5.2 p. 109:24, Sec. 5.2.1 p. 109:25, Eq. (4)-(7), Sec. 5.2.3 p. 109:27. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s2
    where: "paper/doi-10-1109-icdar-2003-1227750 (ICDAR2003 PSC report), authors' copy: Sec. 4 p. 690, Eq. (1)-(5); Sec. 2 p. 689; Sec. 6 p. 691. Read 2026-12-19 (scout, L-000040)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s3
    where: "ICDAR2007 Page Segmentation Competition (Antonacopoulos, Gatos, Bridson; DOI 10.1109/ICDAR.2007.4377121 per Crossref), authors' copy = pp. 1279-1283: Sec. 2 p. 1280; Sec. 4 Eqs. (1)-(5) p. 1281; Sec. 6 p. 1282; Figs. 3-4 p. 1283. Read in full 2026-12-19 (scout, L-000156)."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s4
    where: "paper/doi-10-1109-icdar-2009-257 (Smith, ICDAR 2009), author's copy: Table 1 'Results on the ICDAR 2007 set', PDF p. 5. Read 2026-12-19 (added by curator L-000410)."
links: [paper/doi-10-1145-3355610, metric/line-f-measure, metric/prima-measure, paper/doi-10-1109-icdar-2003-1227750, dataset/icdar2003-page-segmentation-competition, metric/f-measure, dataset/icdar2007-page-segmentation-competition]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey that restates the formulas from refs [9], [69], [93]; the ICDAR 2003 page segmentation competition (ref [9], lead L-000040) should append the primary definition [s1]

## Definition

- Pixel-level evaluation: counts pixel matches between segmentation results and ground truth, possibly using foreground pixels of image I only (Sec. 5.2.1, p. 109:25) [s1]
- Match score table, Eq. (4) as printed: MS(i, j) = α · T(G_j ∩ R_j ∩ I) / T((G_j ∪ R_j) ∩ I), α = 1 if g_i = r_i, else 0; T counts pixel matches, and the text defines R_i as the segmented region i (Sec. 5.2.1, p. 109:25) [s1]
- From the table, one2one, one2many and many2one match counts are derived (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (5): DR = w1·one2one/N + w2·one2many/N + w3·many2one/N, with N the number of ground-truth elements (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (6): RR = w4·one2one/M + w5·one2many/M + w6·many2one/M, with M the number of segmented elements (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (7): F = 2·DR·RR / (DR + RR); weights w1-w6 are predefined per analysis objective (Sec. 5.2.1, p. 109:25) [s1]

## Reference implementation

- None named in the survey (Sec. 5.2.1, p. 109:25) [s1]

## Known pitfalls

- The survey writes DR ≈ precision and RR ≈ recall, but by Eq. (5)-(6) DR is normalised by ground-truth count and RR by result count, the opposite of the usual mapping; check the primary source (Sec. 5.2.1, p. 109:25) [s1]
- The survey's summary calls pixel-based evaluation rigid, without in-depth error analysis (Sec. 5.2.3 summary, p. 109:27) [s1]
- Weights w1-w6 enter Eqs. (5)-(6) directly and are chosen per analysis objective, so a value is defined only together with its weights (Sec. 5.2.1, Eqs. (5)-(6), p. 109:25) [s1]

## Datasets that use it

- The survey says the metric is used in several studies and competitions [9, 47, 67, 117, 118], without naming datasets (Sec. 5.2.1, p. 109:25) [s1]

## Primary definition from the ICDAR2003 PSC report (appended 2026-12-19, scout, L-000040)

- Used as the evaluation of the ICDAR2003 Page Segmentation Competition; based on counting matches between detected and ground-truth entities, following refs [5-7] (Phillips & Chhabra and co-authors, graphics recognition evaluation) (Sec. 4, p. 690) [s2]
- Eq. (1): MatchScore(i, j) = a · T(G_j ∩ R_j ∩ I) / T((G_j ∪ R_j) ∩ I), a = 1 if g_j = r_i else 0; I is the set of all image points, G_j / R_i the points inside ground-truth region j / result region i, T counts set elements; one global MatchScore table for all entities (Sec. 4, p. 690) [s2]
- The printed Eq. (1) has R_j where the text defines R_i as the result region (Sec. 4, p. 690) [s2]
- The survey's printed Eq. (4) also writes R_j, while its text defines R_i (Sec. 5.2.1, p. 109:25) [s1]
- The ICDAR2007 report's Eq. (1) writes R_i, matching the definition in its text (Sec. 4, p. 1281) [s3]
- The values come from the intersection of the ON pixel sets of result and ground truth (Sec. 4, p. 690) [s2]
- Eq. (2): DetectRate_i = w1·one2one_i/N_i + w2·g_one2many_i/N_i + w3·g_many2one_i/N_i, N_i = ground-truth elements of entity i (Sec. 4, p. 690) [s2]
- Eq. (3): RecognAccuracy_i = w4·one2one_i/M_i + w5·d_one2many_i/M_i + w6·d_many2one_i/M_i, M_i = result elements of entity i (Sec. 4, p. 690) [s2]
- The primary source has separate counts for ground-truth-side (g_one2many, g_many2one) and detection-side (d_one2many, d_many2one) matches, computed "following the steps of [5]" (Sec. 4, p. 690) [s2]
- The survey writes one2many and many2one without the g_/d_ distinction (Sec. 5.2.1, p. 109:25) [s1]
- Eq. (4): Entity Detection Metric EDM_i = 2·DetectRate_i·RecognAccuracy_i / (DetectRate_i + RecognAccuracy_i) (Sec. 4, p. 690) [s2]
- Eq. (5): Segmentation Metric SM = Σ_i N_i·EDM_i / Σ_i N_i over all entities (Sec. 4, p. 690) [s2]
- Weights used in ICDAR2003: w1 = 1, w2 = 0.75, w3 = 0.75, w4 = 1, w5 = 0.75, w6 = 0.75 (Sec. 6, p. 691) [s2]
- Entities in ICDAR2003: text, graphics, line-art, separator, noise (Sec. 3, pp. 689-690) [s2]
- Reference implementation: the competition evaluation system was not published, only its principles (Sec. 2, p. 689) [s2]
- Name check: the primary source calls EDM the "Entity Detection Metric" and SM the "Segmentation Metric" (Sec. 4, p. 690) [s2]
- Dataset that uses it: `dataset/icdar2003-page-segmentation-competition` (Sec. 6, p. 691) [s2]

## Same equations in the ICDAR2007 PSC report (appended 2026-12-19, scout, L-000156)
- The ICDAR2007 PSC uses the same MatchScore, DetectRate, RecognAccuracy, EDM and SM equations, citing the pixel-based approach of Phillips and Chhabra (ref. [5]) (Sec. 4, p. 1281, Eqs. (1)-(5)) [s3]
- Same weights as ICDAR2003: w1 = 1, w2 = 0.75, w3 = 0.75, w4 = 1, w5 = 0.75, w6 = 0.75 (Sec. 6, p. 1282) [s3]
- Set: 32 bi-level page images, 47% technical articles and 53% magazine pages; region types text, graphics, line art, separator, noise (Sec. 3, pp. 1280-1281) [s3]
- Averaged SM: BESUS 55.75%, TH2 55.46%, TH1 51.75%; averaged text EDM: BESUS 68.29%, TH1 53.82%, TH2 58.56% (Sec. 6, p. 1282; Figs. 3-4, p. 1283) [s3]
- The evaluation system "was not made available (only the principles were publicised)" (Sec. 2, p. 1280) [s3]
- These EDM/SM values (Sec. 6, p. 1282) differ from the "F-Measure" block Smith 2009 prints for the same methods on the same set, e.g. BESUS Text 95.8%, Overall 90.2%; see `metric/f-measure` (Table 1, PDF p. 5) [s3] [s4]

## Open questions

- Curator check (L-000410, 2026-12-19): two lines failed against s1. The survey's printed Eq. (4) has R_j (rendered at 200 dpi), not R_i, so the transcription and the 'survey writes R_i' line were wrong; both now state what is printed. The weights pitfall said more than s1 states and was rephrased. The Smith 2009 comparison had no source on this card; s4 was added. All s2 and s3 lines hold. Left `found` for a re-check.
- Curator re-check (L-000454, 2026-12-19): every claim line held against s1-s4. s1 Wayback PDF re-fetched (HTTP 200, sha256 prefix 7f50901234ff, same file as the owner copy); s2 Eq. (1) prints R_j, s3 Eq. (1) prints R_i (rendered at 200 dpi); s3 SM and text-EDM values, weights, set description and Sec. 2 quote match; s4 Table 1 F-Measure BESUS Text 95.8 %, Overall 90.2 %. Set `verified`.
