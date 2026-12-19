---
id: metric/prima-measure
type: metric
title: PRImA measure (layout analysis region error and success rates)
aliases: ["PRImA measure", "PRImA layout evaluation", "PRImA scores", "scenario-driven layout evaluation", "overall success rate (area based)"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s1
    where: "paper/doi-10-1109-icdar-2011-282, authors' copy, pp. 1404-1408; location given on each line. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s2
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 5.2.3 pp. 109:26-109:27, Eq. (10)-(11), Fig. 13. Read 2026-12-19. Secondary source."
links: [paper/doi-10-1109-icdar-2011-282, concept/page-xml, paper/doi-10-1109-icdar-2007-4377117, paper/doi-10-1109-icpr-2008-4761541, paper/doi-10-1145-3355610]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from the 2011 framework paper (scout, L-000035). The measure was used earlier in the ICDAR2009 Page Segmentation Competition (ref. [2]); that paper (L-000037) and the 2007 framework paper should append here [s1]

## Definition

- Region representation: each region polygon is made isothetic (only horizontal and vertical edges), then decomposed into intervals, an interval being "a maximal rectangle that can be fitted horizontally inside a region"; a box is one interval (Sec. III.A, p. 1405; Fig. 1) [s1]
- Correspondence: overlap candidates are found with bounding boxes, then the exact overlap is computed from a combined interval representation; two look-up tables list, per GT region, the overlapping result regions, and per result region, the overlapping GT regions (Sec. III.B, p. 1405) [s1]
- Merge: a result region overlaps more than one GT region (Sec. III.B, p. 1405) [s1]
- Split: a GT region is overlapped by more than one result region (Sec. III.B, p. 1405) [s1]
- Miss / partial miss: a GT region is not, or not completely, overlapped by a result region (Sec. III.B, p. 1405) [s1]
- False detection: a result region overlaps no GT region (Sec. III.B, p. 1405) [s1]
- Misclassification: a GT region is overlapped by a result region of another type (Sec. III.B, p. 1405) [s1]
- Further measures: absolute and relative region count deviation; reading order, evaluated against PAGE XML ordered/unordered groups as a graph problem; precision, recall and F-measure (Sec. III.B, p. 1405) [s1]
- At text-line, word and glyph level a reduced set is used, without misclassification (Sec. III.B, p. 1406) [s1]
- Quantification: the overlap area of each error is recorded, either whole area or foreground-pixel area only; count-based errors (each region involved counts as one unit) are computed as well (Sec. III.C, p. 1406) [s1]
- Qualification 1, implicit: merges and splits are flagged allowable or non-allowable from reading order, relative position, reading direction and orientation; e.g. merging two vertically adjacent paragraphs of one column is allowable, merging paragraphs of two columns is not (Sec. III.C, p. 1406) [s1]
- Qualification 2, user-defined: an evaluation profile of region-type weights and error-type weights (per region type, split into allowable and non-allowable values) (Sec. III.D, p. 1406) [s1]
- Weighted errors are combined into overall error and success rates "by using a non-linear function in order to maximise contrast and allow an open scale"; the function itself is not given in this paper (Sec. III.C, p. 1406) [s1]

## Reference implementation

- PRImA command-line tool and GUI described in the paper; results stored in an XML schema of the PAGE framework (with the profile) or CSV (Sec. III.E and IV, pp. 1406-1407) [s1]
- No download location, file or function is given in the paper; the implementation is still to be located (Sec. IV, pp. 1406-1407) [s1]

## Profiles named in the paper

- General recognition: all error and region types, "finely balanced weights" (Sec. III.D, p. 1406) [s1]
- Full text recognition: only text regions evaluated (Sec. III.D, p. 1406) [s1]
- Text indexing: text regions only; merge and split less significant (Sec. III.D, p. 1406) [s1]
- Images, Graphics and Charts: image and graphic detection only; other region types ignored (Sec. III.D, p. 1406) [s1]
- The profile weight values are not listed in the paper; a GUI screenshot shows example weights for one profile (Fig. 2, p. 1407) [s1]

## Known pitfalls

- Scores depend on the profile: the same FineReader 9.0 output scored 77.8% to 97.5% area-based success across four profiles (Fig. 4, p. 1407) [s1]
- Values from different weightings are not directly comparable: re-scoring ICDAR2009 with the new framework gave "slightly different" absolute values (Sec. V, p. 1407) [s1]
- Area-based and count-based variants, and whole-area vs foreground-area, give different numbers; a reported value must say which (Sec. III.C, p. 1406) [s1]

## Datasets that use it

- ICDAR2009 Page Segmentation Competition dataset (Sec. V, p. 1407) [s1]
- The authors state the framework is used in the IMPACT project and the ICDAR Page Segmentation Competition (Sec. VI, p. 1408) [s1]

## Note from paper/doi-10-1145-3355610 (scout, L-000002, 2026-12-19)

- A 2019 survey calls this the Customizable Evaluation Framework (CEF), first introduced in 2007 by Antonacopoulos & Bridson [12] and used in the ICDAR page segmentation competitions [8, 11, 14, 15] (Sec. 5.2.3, p. 109:26) [s2]
- Survey's three steps: region transformation into intervals, region correspondence, error qualification and quantification; error types merge, split, miss, partial miss, false detection (Sec. 5.2.3, pp. 109:26-109:27; Fig. 13) [s2]
- Survey's Eq. (10): w_i = ((N − 1)·ER_i + 1) / N, with ER_i the affected area of error type i times its weight α_i and N the number of error types; the bound on N is printed as "1 ≤ N ≥ 5" (likely meant 1 ≤ N ≤ 5) (Sec. 5.2.3, p. 109:27) [s2]
- Survey's Eq. (11): SR = Σ w_i / Σ (w_i / (1 − ER_i)), summed over i = 1..N (Sec. 5.2.3, p. 109:27) [s2]
- Affected area: the result-region area for false detection, foreground pixel count for the other error types (Sec. 5.2.3, p. 109:27) [s2]
- These formulas are the survey's restatement; compare with the 2011 definition above before implementing (Sec. 5.2.3, p. 109:27) [s2]
