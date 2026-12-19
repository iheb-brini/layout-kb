---
id: metric/precision
type: metric
title: "Precision (proportion of retrieved / detected items that are relevant / correct)"
aliases: ["Precision", "precision ratio", "positive predictive value", "P"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.dcs.gla.ac.uk/Keith/Chapter.7/Ch.7.html   # s1
    where: "C. J. van Rijsbergen, Information Retrieval, 2nd ed., Chapter 7 'Evaluation', author's online edition (HTML sha256 63de6b1c68d12607689ba1eef6d1f570539ddb3ebeb9996af5fd3a1aa577d57b). Introduction: Cleverdon's six measurable quantities, item (6); section 'Precision and recall, and others': contingency table image P.148.GIF, definitions image P.149.1.GIF, parameter lambda and precision-recall curve paragraph; section on Swets' model: probabilistic definition of Precision. Read 2026-12-19."
  - url: https://www.dcs.gla.ac.uk/Keith/Preface.html   # s2
    where: "Book preface page: 'PREFACE TO THE SECOND EDITION (London: Butterworths, 1979)'; 'PREFACE TO THE FIRST EDITION (London: Butterworths, 1975)'; chapter 6 'became chapter 7 in the second edition'. Read 2026-12-19."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith 2009, Hybrid Page Layout Analysis via Tab-Stop Detection), author's copy (sha256 8b418e92ab3d631e156c1d3b9e5baecb09e445d523979692f25eeebe8db9fa92): Sec. 7 and Table 1 ('Precision' block), PDF p. 5. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s4
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC), authors' copy (sha256 85d298c04a7c03c8991f43e5e641f6f1f6150c1364d352f1cc8794cea56e0a41), publisher pp. 1370-1374: Sec. 1 p. 1370; Sec. 4 p. 1371; Sec. 5.1 p. 1372; Sec. 7 p. 1374; ref. [3]. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s5
    where: "paper/doi-10-1109-icdar-2007-4377121 (ICDAR2007 PSC), authors' copy (sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604), pp. 1279-1283: Sec. 2 p. 1280; Sec. 4 Eqs. (1)-(5) p. 1281; full text searched for 'precision' and 'recall'. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s6
    where: "paper/doi-10-1109-icdar-2011-282 (Clausner, Pletschacher, Antonacopoulos 2011), authors' copy (sha256 b6b9441117e3095e746c18d6e9bd992db39a628453b35cdeb4ffb0d464c66905): Sec. I, PDF p. 1; Sec. III.B, PDF p. 2 (p. 1405). Read 2026-12-19."
links: [metric/f-measure, metric/match-table-f-measure, metric/prima-measure, paper/doi-10-1109-icdar-2009-257, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2011-282, dataset/icdar2007-page-segmentation-competition, method/tesseract-tab-stop-layout, method/icdar2007-psc-besus, method/icdar2007-psc-tsinghua1, method/icdar2007-psc-tsinghua2]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Defining source used here: C. J. van Rijsbergen, Information Retrieval, 2nd ed., London: Butterworths, 1979 (first ed. 1975), Chapter 7, read in the author's open online edition [s1] [s2]
Van Rijsbergen attributes the quantity to Cleverdon, who "as early as 1966" listed the precision of a system among six measurable quantities; that sentence carries no reference number [s1]
The chapter's reference list has one 1966 work by Cleverdon: ref. 27, Cleverdon, Mills and Keen, "Factors Determining the Performance of Indexing Systems", Vol. I Design, Vol. II Test Results, ASLIB Cranfield Project, 1966; the text cites [27] only for Vickery's 1965 measure [s1]
That 1966 report was not read for this card; see Open questions [s1]
No paper card is written for the textbook: lead L-000324 (paper card for this book) was closed `dead` by the curator in L-000209 as out of scope; this card cites the chapter directly, like `metric/f-measure` [s1]

## Definition

- In words: "the proportion of retrieved material that is actually relevant" (Cleverdon's item (6), as quoted in the chapter introduction) [s1]
- Contingency table: A = set of relevant documents, B = set of retrieved documents, N = number of documents in the system; cells A ∩ B, Ā ∩ B, A ∩ B̄, Ā ∩ B̄ (image P.148.GIF) [s1]
- Formula as text: PRECISION = |A ∩ B| / |B|, where | . | is the counting measure (image P.149.1.GIF) [s1]
- Companion measures in the same figure: RECALL = |A ∩ B| / |A| and FALLOUT = |Ā ∩ B| / |Ā| (image P.149.1.GIF) [s1]
- In detection terms (substitution in the formula above): relevant ∩ retrieved = true positives, retrieved = true + false positives, so P = TP / (TP + FP) [s1]
- Probabilistic reading (Swets' model, as given in the chapter): precision is "an estimate of the conditional probability that an item will be relevant given that it is retrieved", P(A/B) [s1]
- One table is built per request, giving one precision-recall value; varying a parameter λ (rank position, co-ordination level) gives pairs (R_λ, P_λ) that form the precision-recall curve [s1]
- Range 0 to 1 (a ratio of counts with |A ∩ B| ≤ |B|); layout papers print it as a percentage, e.g. 88.9% (formula above; Table 1, PDF p. 5) [s1] [s3]
- Precision alone is one of a pair; the chapter assumes "precision and recall are sufficient for the measurement of effectiveness" and builds its composite measure E from both (see `metric/f-measure`) [s1]

## Reference implementation

- No reference implementation for page-segmentation precision was found in the layout sources read for this card [s3] [s4] [s5] [s6]
- Smith 2009 does not define the precision of its Table 1; the scores were computed by A. Antonacopoulos and the reader is sent to refs [11] (ICDAR2007 PSC) and [13] (ICDAR2009 PSC) for the testing methodology (Sec. 7, PDF p. 5) [s3]
- The ICDAR2007 PSC paper ([11] in Smith 2009) does not contain the words "precision" or "recall"; it defines DetectRate, RecognAccuracy, EDM and SM from a MatchScore table (Sec. 4, p. 1281, Eqs. (1)-(5)); see `metric/match-table-f-measure` [s5]
- Its evaluation system "was not made available (only the principles were publicised)" (Sec. 2, p. 1280) [s5]
- The ICDAR2009 PSC ([13] in Smith 2009) calls the method of previous editions "the simpler pixel-based precision/recall-type method" and cites the ICDAR2007 PSC for it (Sec. 4, p. 1371; ref. [3]) [s4] [s5]
- The ICDAR2009 PSC prints no precision formula and no precision values; its results are PRImA measure and F-measure (Sec. 6-7, pp. 1373-1374) [s4]
- The PRImA framework of 2011 evaluates "the widely used measures precision, recall and F-measure ... as well", "for completeness and to allow the comparison to more simplistic evaluation approaches"; no formula is printed (Sec. III.B, p. 1405) [s6]

## Known pitfalls

- The unit being counted is not fixed by the name: documents in IR [s1]; in page segmentation it may be pixels or regions; the ICDAR2009 PSC says "pixel-based" for earlier editions (Sec. 4, p. 1371) [s4]
- Smith 2009 Table 1 does not say whether its precision is pixel- or region-based, per page or pooled, or how "Overall" combines classes (Sec. 7 and Table 1, PDF p. 5) [s3]
- Consistency check on Smith 2009 Table 1: the printed F-measure matches 2PR/(P+R) of the printed recall and precision, e.g. Tesseract Overall R 93.8%, P 88.9% gives 91.3% and 2007-Besus Noise R 65.7%, P 60.4% gives 62.9% (arithmetic on Table 1, PDF p. 5) [s3]
- Precision 100.0% on "Noise" for three methods (2007-TH1, 2007-TH2, Tesseract) next to recall 65.6% (Table 1, PDF p. 5): a high precision with a lower recall can mean few detections, so read the pair together [s1] [s3]
- The ICDAR2009 PSC calls the precision/recall-type metrics of earlier editions "rather basic" with "rather limited insight" (Sec. 1, p. 1370) [s4]
- The same paper says for a pixel classifier such as DICE "the precision/recall type of evaluation metrics are more applicable than the higher-level metrics that consider region structure and penalise the violation of reading-order" (Sec. 5.1, p. 1372) [s4]
- Precision of a ranked or thresholded output depends on the cut-off λ; a single value hides the operating point (precision-recall curve paragraph) [s1]

## Which datasets use it (rows in this knowledge base)

- ICDAR2007 page segmentation competition test set: 20 reported rows, r-1080 to r-1099, from Smith 2009 Table 1, 'Precision' block, columns Noise, Sep, Text, Image, Overall for 2007-Besus, 2007-TH1, 2007-TH2 and Tesseract (Table 1, PDF p. 5) [s3]

## Reported results

- 20 rows of results/results.csv use `metric/precision`, all `kind: reported`, none reproduced: r-1080 to r-1099 (grep of results/results.csv on 2026-12-19; values checked against Table 1, PDF p. 5) [s3]
- Overall precision as printed: 2007-Besus 92.2%, Tesseract 88.9%, 2007-TH2 87.0%, 2007-TH1 86.7% (Table 1, PDF p. 5) [s3]

## Reproduced

- No reproduced row uses `metric/precision` (grep of results/results.csv on 2026-12-19) [s3]

## Open questions

- Who introduced the term "precision" (and the earlier "relevance ratio" / "pertinency factor" names)? The chapter credits Cleverdon "as early as 1966" without a reference number; that ref. 27 (Cranfield report) is the work meant is an inference from the reference list (curator L-000412). The report was not read. Lead L-000171-1 was closed `dead` by curator L-000412 (out of scope, same ruling as L-000324); the owner may reopen it.
- Curator L-000412 (2026-12-19): all other claim lines hold against s1-s6 (chapter sha256 and images P.148/P.149.1, preface, Smith 2009 Table 1 incl. all 20 rows r-1080 to r-1099, ICDAR2009 PSC pp. 1370-1374, ICDAR2007 PSC (0 hits for precision/recall), Clausner 2011 Sec. III.B). One line was wrong: the chapter does not cite ref. 27 at the 1966 sentence; reworded. Status left `found`.
- Exact counting unit, averaging and class handling of the precision in Smith 2009 Table 1 (computed by A. Antonacopoulos, method not published in the paper).
- Whether the PRImA Layout Evaluation tool computes precision on pixels or regions (tool licence is research-only; not downloaded).
