---
id: metric/prima-measure
type: metric
title: PRImA measure (layout analysis region error and success rates)
aliases: ["PRImA measure", "PRImA layout evaluation", "PRImA scores", "scenario-driven layout evaluation", "overall success rate (area based)"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s1
    where: "paper/doi-10-1109-icdar-2011-282, authors' copy, pp. 1404-1408; location given on each line. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s2
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 5.2.3 pp. 109:26-109:27, Eq. (10)-(11), Fig. 13. Read 2026-12-19. Secondary source."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s3
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC report), authors' copy: Sec. 1 p. 1370, Sec. 4 pp. 1371-1372, Sec. 6-7 pp. 1373-1374, Fig. 4-6. Read 2026-12-19 (scout, L-000037)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2007_Antonacopoulos_PerformanceAnalysis.pdf   # s4
    where: "paper/doi-10-1109-icdar-2007-4377117 (Antonacopoulos & Bridson, ICDAR2007), authors' copy, pp. 1258-1262: Sec. 2-6, Fig. 1-4. Read 2026-12-19 (scout, L-000067)."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR1995_Antonacopoulos_WhiteTiles.pdf   # s5
    where: "paper/doi-10-1109-icdar-1995-602119 (Antonacopoulos & Ritchings, ICDAR 1995; ref. [14] of the 2007 paper), authors' copy on the PRImA site, printed pp. 1132-1135: Sec. 3, pp. 1133-1134, Fig. 1. Read 2026-12-19 (scout, L-000098)."
links: [paper/doi-10-1109-icdar-2011-282, concept/page-xml, paper/doi-10-1109-icdar-2007-4377117, paper/doi-10-1109-icpr-2008-4761541, paper/doi-10-1145-3355610, paper/doi-10-1109-icdar-2009-275, dataset/icdar2009-page-segmentation-competition, paper/doi-10-1109-icdar-1995-602119, concept/interval-region-representation]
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

- A 2019 survey calls this the Customizable Evaluation Framework (CEF), first introduced in 2007 by Antonacopoulos & Bridson [12] and used in the ICDAR Page Segmentation Competitions series [8, 11, 14, 15, 43] (Sec. 5.2.3, p. 109:26) [s2]
- Survey's three steps: region transformation into intervals, region correspondence, error qualification and quantification; error types merge, split, miss, partial miss, false detection (Sec. 5.2.3, pp. 109:26-109:27; Fig. 13) [s2]
- Survey's Eq. (10): w_i = ((N − 1)·ER_i + 1) / N, with ER_i the affected area of error type i times its weight α_i and N the number of error types; the bound on N is printed as "1 ≤ N ≥ 5" (likely meant 1 ≤ N ≤ 5) (Sec. 5.2.3, p. 109:27) [s2]
- Survey's Eq. (11): SR = Σ w_i / Σ (w_i / (1 − ER_i)), summed over i = 1..N (Sec. 5.2.3, p. 109:27) [s2]
- Affected area: the result-region area for false detection, foreground pixel count for the other error types (Sec. 5.2.3, p. 109:27) [s2]
- These formulas are the survey's restatement; compare with the 2011 definition above before implementing (Sec. 5.2.3, p. 109:27) [s2]

## Note from paper/doi-10-1109-icdar-2009-275 (scout, L-000037, 2026-12-19)

- The ICDAR2009 PSC is where the name "PRImA measure" is used for results; it replaced the pixel-based precision/recall-type scoring of earlier editions (Sec. 1 p. 1370; Sec. 4 p. 1371; Sec. 6 p. 1373) [s3]
- 2009 description: three stages (interval-based representation, region correspondence, error qualification and quantification), evaluation system cited as Antonacopoulos & Bridson ICDAR2007 (Sec. 4, pp. 1371-1372) [s3]
- 2009 conditions: wrongly detected region (no GT overlap); correctly detected region (GT fully overlapped by one result region); split; merge; partially or wholly missed region. Misclassification is not in this list (Sec. 4, p. 1372) [s3]
- Allowable vs non-allowable: merges within reading order allowable; merges violating reading order or across region types non-allowable; splits violating reading order non-allowable, others allowable (Sec. 4, p. 1372) [s3]
- Context and scenario significance are "expressed by corresponding adjustable weights"; weight values and the combining formula are not given in the 2009 paper (Sec. 4, p. 1372) [s3]
- Reported variants in 2009: per region type under the full-recognition scenario with equal region weights; Overall; Overall text-weighted; Text / Non-text / Overall (Sec. 6 p. 1373; Fig. 4-6 p. 1374) [s3]
- Pitfall: the same methods score close on F-measure (Overall 78.35-93.14%) but far apart on the PRImA measure (Overall 20.81-77.55%) on the same set (Fig. 3 p. 1373; Fig. 5 p. 1374) [s3]

## Note from paper/doi-10-1109-icdar-2007-4377117 (scout, L-000067, 2026-12-19)

- The 2007 paper is the origin of the framework: three steps, region representation as intervals, region correspondence, error qualification and quantification (Sec. 2, p. 1259) [s4]
- Interval definition credited to ref. [14] (Antonacopoulos & Ritchings, ICDAR95, white tiles); ground truth regions are isothetic polygons (Sec. 3 and 4.1, p. 1259) [s4]
- Correspondence: each line of the combined GT + result interval representation is scanned for result-only, result-and-GT, and GT-only intervals; overlap area is computed per overlap (Sec. 4.2, p. 1260; Fig. 2) [s4]
- 2007 conditions: wrongly detected, correctly detected, split, merged, partially missed, completely missed; no misclassification condition (Sec. 4.2, p. 1260) [s4]
- Significance by context and by user-defined application scenario, "expressed by corresponding weights"; no weight values and no combining formula are given in 2007 (Sec. 4.3, pp. 1260-1261) [s4]
- First validation: ICDAR2005 PSC dataset and its four methods; Fig. 4 shows the competition's and the framework's overall scores as unlabelled bars, which the authors say "broadly agree" (Sec. 6, p. 1261; Fig. 4) [s4]
- No implementation or download is given; an on-line web service is announced as further work (Sec. 6, p. 1262) [s4]

## Note from paper/doi-10-1109-icdar-1995-602119 (scout, L-000098, 2026-12-19)

- The 1995 origin of the interval representation (ref. [14] in 2007) defines intervals for region description and classification, not for evaluation; see `concept/interval-region-representation` (Sec. 3, pp. 1133-1134; Fig. 1) [s5]
- 1995 definition: rectangular intervals spanning the whole region width, heights set by the contour-polygon corners; a bay at top or bottom splits an interval into parts; stored as a 1-D array with one entry per pixel row (Sec. 3, p. 1134) [s5]
- The 1995 paper uses no "maximal rectangle" wording; that phrase is from the 2007 paper [s4] (Sec. 3, pp. 1133-1134) [s5]
