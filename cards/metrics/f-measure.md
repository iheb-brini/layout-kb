---
id: metric/f-measure
type: metric
title: "F-measure (harmonic mean of precision and recall; van Rijsbergen's E with F = 1 - E)"
aliases: ["F measure", "F-Measure", "F1", "F-score", "E measure", "van Rijsbergen effectiveness measure"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.dcs.gla.ac.uk/Keith/Chapter.7/Ch.7.html   # s1
    where: "C. J. van Rijsbergen, Information Retrieval, 2nd ed., Chapter 7 'Evaluation', author's online edition; section 'Precision and recall, and others' (contingency table image P.148.GIF, definitions image P.149.1.GIF). Read 2026-12-19."
  - url: https://www.dcs.gla.ac.uk/Keith/Chapter.7/Ch.7.html   # s2
    where: "Same chapter, section 'Explicit measures of effectiveness': Definition 6, formula images P.174.3.GIF (E in terms of alpha, P, R) and P.175.1.GIF (P and R as sets), special cases (1)-(3) in the text after them. Read 2026-12-19."
  - url: https://www.dcs.gla.ac.uk/Keith/Preface.html   # s3
    where: "Book preface page: 'PREFACE TO THE SECOND EDITION (London: Butterworths, 1979)'; 'PREFACE TO THE FIRST EDITION (London: Butterworths, 1975)'; first-edition chapter 6 'became chapter 7 in the second edition'. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s4
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback (md5 1323dfc1b57a1b9cadb14223f529e638): Sec. 5.2 p. 109:24, Sec. 5.2.1 p. 109:25 Eqs. (5)-(7); Table 4 p. 109:28. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s5
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC), authors' copy, publisher pp. 1370-1374: Sec. 1 p. 1370; Sec. 4 p. 1371; Sec. 5.1 p. 1372; Sec. 6 and Fig. 3 p. 1373; Sec. 7 p. 1374. Read 2026-12-19."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s6
    where: "paper/doi-10-1109-icdar-2009-257 (Smith 2009, Hybrid page layout analysis via tab-stop detection), author's copy: Sec. 7 and Table 1, PDF p. 5. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s7
    where: "paper/doi-10-1109-icdar-2011-282 (Clausner et al. 2011), authors' copy: Sec. III.B p. 1405. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s8
    where: "ICDAR2007 Page Segmentation Competition (Antonacopoulos, Gatos, Bridson; ICDAR 2007 pp. 1279-1283; DOI 10.1109/ICDAR.2007.4377121 per Crossref), authors' copy, 5 pages = pp. 1279-1283: Sec. 2 p. 1280; Sec. 4 Eqs. (1)-(5) p. 1281; Sec. 6 p. 1282; Figs. 3-4 p. 1283. sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604. Read in full 2026-12-19."
  - url: https://www.primaresearch.org/tools/PerformanceEvaluation   # s9
    where: "PRImA Tools > Performance Evaluation page, read 2026-12-19: 'Layout Evaluation' entry and download terms text."
  - url: results/results.csv   # s10
    where: "rows with metric = metric/f-measure, read 2026-12-19 by curator L-000458: 58 rows, all kind reported; r-1684 to r-1740 (every fourth id, 15 rows) come from paper/arxiv-2012.14163 (Doc-UFCN) Tables II and IV"
links: [metric/match-table-f-measure, metric/line-f-measure, metric/prima-measure, metric/cbad-f-value, paper/doi-10-1145-3355610, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2009-257, paper/doi-10-1109-icdar-2011-282, paper/doi-10-1109-icdar-2007-4377117, dataset/icdar2007-page-segmentation-competition, dataset/icdar2009-page-segmentation-competition, dataset/prima-lad, dataset/cbad, dataset/diva-hisdb, dataset/impact]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Origin of the formula: C. J. van Rijsbergen, Information Retrieval, 2nd ed., London: Butterworths, 1979 (first ed. 1975), Chapter 7, read in the author's open online edition [s1] [s3]
This book has no paper card yet: it has no DOI or arXiv id, and its Semantic Scholar id could not be resolved during this lead (see Open questions) [s3]

## Definition

- Precision = |A ∩ B| / |B| and recall = |A ∩ B| / |A|, where A is the set of relevant items and B the set of retrieved items ("| . | is the counting measure") [s1] [s2]
- Van Rijsbergen derives an effectiveness measure E from a theory of measurement, with a parameter for the relative importance a user gives to precision and recall (Definition 6) [s2]
- Formula as text: E = 1 - 1 / (α·(1/P) + (1 - α)·(1/R)) [s2]
- With α = 1/(β² + 1), ∂E/∂R = ∂E/∂P when P/R = β; β expresses that the user "attaches β times as much importance to recall as precision" [s2]
- Special case α = 1/2 (β = 1): E = |A Δ B| / (|A| + |B|), a normalised symmetric difference; it "corresponds to a user who attaches equal importance to precision and recall" [s2]
- Limits: E → 1 - R as α → 0, and E → 1 - P as α → 1 [s2]
- So 1 - E at α = 1/2 is 1 / (½·(1/P) + ½·(1/R)), the harmonic mean of P and R, i.e. 2PR / (P + R) (substitution in the formula above) [s2]
- Range: E is 0 (best) to 1; 1 - E is 0 to 1, higher is better; layout papers print 1 - E style values as percentages (e.g. "F-measure" 91.3%) [s2] [s6]
- The name "F-measure" and the convention F = 1 - E are not in this chapter; the chapter's "F" is the 'combination' function of its derivation, not the score [s2]

## Layout form used in page segmentation evaluation

- The layout survey writes the page-segmentation F measure as F = 2 × DR × RR / (DR + RR), with DR and RR computed from a pixel-level match-score table and weighted one2one / one2many / many2one counts (Sec. 5.2.1, p. 109:25, Eqs. (5)-(7)); see `metric/match-table-f-measure` [s4]
- The survey states "detection rate (DR) ≈ Pr and recognition rate (RR) ≈ R", but its Eq. (5) divides DR by N_i, the ground-truth count, and Eq. (6) divides RR by M_i, the segmented count (Sec. 5.2.1, p. 109:25) [s4]
- The ICDAR2007 Page Segmentation Competition defines the same harmonic-mean form per entity type, EDM_i = 2·DetectRate_i·RecognAccuracy_i / (DetectRate_i + RecognAccuracy_i), and a weighted average SM = Σ N_i·EDM_i / Σ N_i, without calling it F-measure (Sec. 4, p. 1281, Eqs. (2)-(5)) [s8]
- Weights used there: w1 = 1, w2 = 0.75, w3 = 0.75, w4 = 1, w5 = 0.75, w6 = 0.75, "to give maximum score to one-to-one matches and rather generous scores to other (partial) matches" (Sec. 6, p. 1282) [s8]
- The ICDAR2009 PSC reports "a simple F-measure report" (Fig. 3: Non-text, Text, Overall) next to the PRImA measure, and calls the evaluation of earlier editions a "simpler pixel-based precision/recall-type method" (Sec. 4 p. 1371; Sec. 6 p. 1373) [s5]
- The ICDAR2009 PSC does not give the formula, pixel/region basis or averaging of its Fig. 3 F-measure (whole text, pp. 1370-1374) [s5]
- The successor PRImA framework evaluates "the widely used measures precision, recall and F-measure ... as well", "for completeness and to allow the comparison to more simplistic evaluation approaches"; no formula is printed (Sec. III.B, p. 1405) [s7]

## Reference implementation

- No open reference implementation was found for the page-segmentation F-measure in these sources [s5] [s7] [s8]
- PRImA distributes a "Layout Evaluation" tool on its Performance Evaluation page; the download terms say it is "made available exclusively for personal research" and must not be "copied, distributed or used in any other way without the permission of the PRImA Lab"; the page gives no F-measure formula [s9]
- The ICDAR2007 PSC evaluation system "was not made available (only the principles were publicised)" (Sec. 2, p. 1280) [s8]
- Not downloaded and not run for this card (scout does not run code; licence is research-only) [s9]

## Known pitfalls

- "F-measure" in layout papers names different computations: the generic 2PR/(P+R) [s2], the weighted match-table form [s4] [s8], the line-level FM at a MatchScore threshold (`metric/line-f-measure`), and baseline-level F-values (`metric/cbad-f-value`) [s4]
- Same methods, same ICDAR2007 set, different numbers: the 2007 PSC reports BESUS text EDM 68.29% and SM 55.75% (Sec. 6, p. 1282; Figs. 3-4, p. 1283) [s8]
- For the same set, Smith 2009 Table 1 prints 2007-Besus F-measure Text 95.8% and Overall 90.2%, scores computed by A. Antonacopoulos, with the method pointed to refs [11] and [13] (Table 1 and Sec. 7, PDF p. 5) [s6]
- So the "F-measure" rows from Smith 2009 cannot be compared with the 2007 PSC EDM/SM values, and their exact definition is unstated [s6] [s8]
- The ICDAR2009 PSC authors note "while the F-measure results are close, the PRImA measure is clearer and more informative" (Sec. 7, p. 1374) [s5]
- Same set, different spread: F-measure Overall 78.35-93.14% vs PRImA measure Overall 20.81-77.55% for the same methods (Fig. 3 p. 1373; Fig. 5 p. 1374); see `metric/prima-measure` [s5]
- For a pixel classifier such as DICE, the ICDAR2009 organisers judge precision/recall-type metrics "more applicable" than metrics that consider region structure and reading order (Sec. 5.1, p. 1372) [s5]
- Surveys may copy F values from many papers into one column: the survey's Table 4 has an "F Measure" column group for works on different datasets, with no common protocol (Table 4, p. 109:28) [s4]
- The choice of β (α) changes the score; layout sources here do not state β, and the printed values are consistent with but not proven to be β = 1 [s2] [s5] [s6]

## Which datasets use it (rows in this knowledge base)

- ICDAR2009 page segmentation competition set: 18 reported rows, r-0937 to r-0954, from the ICDAR2009 PSC Fig. 3 (Fig. 3, p. 1373) [s5]
- ICDAR2007 page segmentation competition test set: 20 reported rows, r-1040 to r-1059, from Smith 2009 Table 1 (Table 1, PDF p. 5) [s6]
- cBAD, PRImA, DIVA-HisDB and IMPACT: 5 reported rows, r-0921 to r-0925, copied in the survey's Table 4 from the cited works (Table 4, p. 109:28) [s4]
- BALSAC, HORAE, READ-BAD and DIVA-HisDB: 15 reported rows for `method/doc-ufcn`, r-1684 to r-1740 (every fourth id), from `paper/arxiv-2012.14163` Tables II and IV; added after this card was written [s10]

## Reported results

- 58 rows of results/results.csv use `metric/f-measure`, all `kind: reported`, none reproduced: r-0921 to r-0925, r-0937 to r-0954, r-1040 to r-1059, and every fourth id from r-1684 to r-1740 (count on 2026-12-19, curator L-000458; the scout's count of 43 predates the Doc-UFCN rows) [s4] [s5] [s6] [s10]

## Open questions

- Semantic Scholar corpus id of van Rijsbergen, Information Retrieval (2nd ed., 1979): the API returned HTTP 429 for every request on 2026-12-19; a paper card waits for it (proposed lead L-000156-1).
- Who first named 1 - E the "F-measure" (often attributed to the MUC evaluations, around 1992): not checked against a primary source.
- Exact definition (pixel- or region-based, averaging over pages, β) of the F-measure printed in the ICDAR2009 PSC Fig. 3 and in Smith 2009 Table 1.
- Curator L-000458 (2026-12-19): all 9 sources fetched again and every claim line checked (van Rijsbergen formula images P.149.1, P.174.3, P.175.1 viewed; ICDAR2009 PSC pdf pp. 2-5 = pp. 1371-1374; ICDAR2007 PSC sha256 matches). One line failed: the row count (43) was stale, 58 rows now use this slug; fixed with s10. Left `found` for a re-check.
- Doc-UFCN (`paper/arxiv-2012.14163`) F-measure: whether it is pixel-level 2PR/(P+R) with β = 1 is for that paper card to state; not checked here.
