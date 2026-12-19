---
id: metric/recall
type: metric
title: "Recall (proportion of relevant / ground-truth items that are retrieved / detected)"
aliases: ["Recall", "recall ratio", "sensitivity", "true positive rate", "R"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.dcs.gla.ac.uk/Keith/Chapter.7/Ch.7.html   # s1
    where: "C. J. van Rijsbergen, Information Retrieval, 2nd ed., Chapter 7 'Evaluation', author's online edition (HTML sha256 63de6b1c68d12607689ba1eef6d1f570539ddb3ebeb9996af5fd3a1aa577d57b). Introduction: Cleverdon's six measurable quantities, item (5); section 'Precision and recall, and others': contingency table image P.148.GIF, definitions image P.149.1.GIF (sha256 0b97cba8d7bf72d517a31dd79e0f6e03ea116c9eb39524eabb38cb677d4971de), parameter lambda and precision-recall curve paragraph; observed points paragraph (Figure 7.3); section on Swets' model: probabilistic definition of Recall; ref. 27. Read 2026-12-19."
  - url: https://www.dcs.gla.ac.uk/Keith/Preface.html   # s2
    where: "Book preface page: 'PREFACE TO THE SECOND EDITION (London: Butterworths, 1979)'; 'PREFACE TO THE FIRST EDITION (London: Butterworths, 1975)'; chapter 6 'became chapter 7 in the second edition'. Read 2026-12-19."
  - url: https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/35094.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-257 (Smith 2009, Hybrid Page Layout Analysis via Tab-Stop Detection), author's copy (sha256 8b418e92ab3d631e156c1d3b9e5baecb09e445d523979692f25eeebe8db9fa92): Sec. 7 and Table 1 ('Recall' block), PDF p. 5. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s4
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC), authors' copy (sha256 85d298c04a7c03c8991f43e5e641f6f1f6150c1364d352f1cc8794cea56e0a41), publisher pp. 1370-1374: Sec. 1 p. 1370; Sec. 4 p. 1371; Sec. 5.1 p. 1372; Sec. 7 p. 1374; ref. [3]. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf   # s5
    where: "paper/doi-10-1109-icdar-2007-4377121 (ICDAR2007 PSC), authors' copy (sha256 782f6cbd5992cc6db41618fda8f3b903b50933e70bf0bb2072d7ab702f9b3604), pp. 1279-1283: Sec. 2 p. 1280; Sec. 4 Eqs. (1)-(5) p. 1281; full text searched for 'precision' and 'recall'. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s6
    where: "paper/doi-10-1109-icdar-2011-282 (Clausner, Pletschacher, Antonacopoulos 2011), authors' copy (sha256 b6b9441117e3095e746c18d6e9bd992db39a628453b35cdeb4ffb0d464c66905): Sec. I, PDF p. 1 (p. 1404); Sec. III.B, PDF p. 2 (p. 1405). Read 2026-12-19."
links: [metric/precision, metric/f-measure, metric/match-table-f-measure, metric/prima-measure, paper/doi-10-1109-icdar-2009-257, paper/doi-10-1109-icdar-2009-275, paper/doi-10-1109-icdar-2007-4377121, paper/doi-10-1109-icdar-2011-282, dataset/icdar2007-page-segmentation-competition, method/tesseract-tab-stop-layout, method/icdar2007-psc-besus, method/icdar2007-psc-tsinghua1, method/icdar2007-psc-tsinghua2]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Defining source used here: C. J. van Rijsbergen, Information Retrieval, 2nd ed., London: Butterworths, 1979 (first ed. 1975), Chapter 7, read in the author's open online edition [s1] [s2]
Van Rijsbergen credits the quantity to Cleverdon, who "as early as 1966" listed the recall of a system among six measurable quantities [s1]
That sentence carries no reference number; the chapter's reference list has one 1966 work by Cleverdon, ref. 27 (Cleverdon, Mills and Keen, "Factors Determining the Performance of Indexing Systems", ASLIB Cranfield Project, 1966), which the text cites only for Vickery's 1965 measure; that report was not read for this card (see Open questions) [s1]
No paper card is written for the textbook: lead L-000324 (paper card for this book) was closed `dead` by the curator in L-000209 as out of scope; this card cites the chapter directly, like `metric/precision` and `metric/f-measure` [s1]

## Definition

- In words: "the proportion of relevant material actually retrieved in answer to a search request" (Cleverdon's item (5), as quoted in the chapter introduction) [s1]
- Contingency table: A = set of relevant documents, B = set of retrieved documents; cells A ∩ B, Ā ∩ B, A ∩ B̄, Ā ∩ B̄ (image P.148.GIF) [s1]
- Formula as text: RECALL = |A ∩ B| / |A|, where | . | is the counting measure (image P.149.1.GIF) [s1]
- Companion measures in the same figure: PRECISION = |A ∩ B| / |B| and FALLOUT = |Ā ∩ B| / |Ā| (image P.149.1.GIF) [s1]
- In detection terms (substitution in the formula above): relevant ∩ retrieved = true positives, relevant = true positives + false negatives, so R = TP / (TP + FN) [s1]
- Probabilistic reading (Swets' model, as given in the chapter): recall is "an estimate of the conditional probability that an item will be retrieved given that it is relevant", P(B/A) [s1]
- One table is built per request, giving one precision-recall value; varying a parameter λ (rank position, co-ordination level) gives pairs (R_λ, P_λ) that form the precision-recall curve [s1]
- Recall only rises when one more relevant item is retrieved; "Between any two observed points the recall remains constant" (Figure 7.3 paragraph) [s1]
- Range 0 to 1 (|A ∩ B| ≤ |A|); layout papers print it as a percentage, e.g. 93.8% (formula above; Table 1, PDF p. 5) [s1] [s3]
- Recall is one of a pair; the chapter assumes "precision and recall are sufficient for the measurement of effectiveness" and builds its composite measure E from both (see `metric/f-measure`) [s1]

## Reference implementation

- No reference implementation for page-segmentation recall was found in the layout sources read for this card [s3] [s4] [s5] [s6]
- Smith 2009 does not define the recall of its Table 1; the scores were computed by A. Antonacopoulos and the reader is sent to refs [11] (ICDAR2007 PSC) and [13] (ICDAR2009 PSC) for the testing methodology (Sec. 7, PDF p. 5) [s3]
- The ICDAR2007 PSC paper ([11] in Smith 2009) does not contain the words "precision" or "recall"; it defines DetectRate, RecognAccuracy, EDM and SM from a MatchScore table (Sec. 4, p. 1281, Eqs. (1)-(5)); see `metric/match-table-f-measure` [s5]
- Its evaluation system "was not made available (only the principles were publicised)" (Sec. 2, p. 1280) [s5]
- The ICDAR2009 PSC ([13] in Smith 2009) calls the method of previous editions "the simpler pixel-based precision/recall-type method" and cites the ICDAR2007 PSC for it (Sec. 4, p. 1371; ref. [3]) [s4] [s5]
- The ICDAR2009 PSC prints no recall formula and no recall values; its results are PRImA measure and F-measure (Sec. 6-7, pp. 1373-1374) [s4]
- The PRImA framework of 2011 evaluates "the widely used measures precision, recall and F-measure ... as well", "for completeness and to allow the comparison to more simplistic evaluation approaches"; no formula is printed (Sec. III.B, p. 1405) [s6]

## Known pitfalls

- The unit being counted is not fixed by the name: documents in IR [s1]; in page segmentation it may be pixels or regions; the ICDAR2009 PSC says "pixel-based" for earlier editions (Sec. 4, p. 1371) [s4]
- Smith 2009 Table 1 does not say whether its recall is pixel- or region-based, per page or pooled, or how "Overall" combines classes (Sec. 7 and Table 1, PDF p. 5) [s3]
- Consistency check on Smith 2009 Table 1: the printed F-measure matches 2PR/(P+R) of the printed recall and precision, e.g. Tesseract Overall R 93.8%, P 88.9% gives 91.3% and 2007-TH1 Text R 96.9%, P 87.4% gives 91.9% (arithmetic on Table 1, PDF p. 5) [s3]
- A high recall can sit next to a low region-level score: 2007-Besus prints 94.9% "Text" recall but 37.4% on the PRImA Metric "Text" column; read recall with precision and with region-level measures (Table 1, PDF p. 5) [s3]
- Three methods (2007-TH1, 2007-TH2, Tesseract) print the same "Noise" recall, 65.6%, next to 100.0% precision (Table 1, PDF p. 5) [s3]
- The ICDAR2009 PSC calls the precision/recall-type metrics of earlier editions "rather basic" with "rather limited insight" (Sec. 1, p. 1370) [s4]
- The same paper says for a pixel classifier such as DICE "the precision/recall type of evaluation metrics are more applicable than the higher-level metrics that consider region structure and penalise the violation of reading-order" (Sec. 5.1, p. 1372) [s4]
- Recall of a ranked or thresholded output depends on the cut-off λ; a single value hides the operating point (precision-recall curve paragraph) [s1]

## Which datasets use it (rows in this knowledge base)

- ICDAR2007 page segmentation competition test set: 20 reported rows, r-1060 to r-1079, from Smith 2009 Table 1, 'Recall' block, columns Noise, Sep, Text, Image, Overall for 2007-Besus, 2007-TH1, 2007-TH2 and Tesseract (Table 1, PDF p. 5) [s3]

## Reported results

- 20 rows of results/results.csv use `metric/recall`, all `kind: reported`, none reproduced: r-1060 to r-1079 (grep of results/results.csv on 2026-12-19; all 20 values checked against Table 1, PDF p. 5) [s3]
- Overall recall as printed: Tesseract 93.8%, 2007-TH2 90.2%, 2007-TH1 89.8%, 2007-Besus 88.2% (Table 1, PDF p. 5) [s3]

## Reproduced

- No reproduced row uses `metric/recall` (grep of results/results.csv on 2026-12-19) [s3]

## Open questions

- Who introduced the term "recall"? The chapter credits Cleverdon "as early as 1966" without a reference number; that ref. 27 (Cranfield report) is the work meant is an inference from the reference list (curator L-000412). The report was not read. Lead L-000171-1, which would have covered it, was closed `dead` by curator L-000412 (out of scope, same ruling as L-000324); the owner may reopen it.
- Curator L-000412 (2026-12-19): all other claim lines hold against s1-s6 (chapter sha256, images P.148/P.149.1, Figure 7.3 paragraph, Swets definitions; Smith 2009 Table 1 incl. all 20 rows r-1060 to r-1079 and the 2PR/(P+R) checks; ICDAR2009 PSC pp. 1370-1374; ICDAR2007 PSC; Clausner 2011 Sec. III.B). One line was wrong: the chapter does not cite ref. 27 at the 1966 sentence; reworded. Status left `found`.
- Exact counting unit, averaging and class handling of the recall in Smith 2009 Table 1 (computed by A. Antonacopoulos, method not published in the paper).
- Whether the PRImA Layout Evaluation tool computes recall on pixels or regions (tool licence is research-only; not downloaded).
