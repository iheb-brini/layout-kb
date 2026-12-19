---
id: metric/cbad-f-value
type: metric
title: "cBAD baseline-detection F value (READ-BAD evaluation scheme)"
aliases: ["cBAD F-measure", "cBAD F1", "F value", "baseline F1", "Transkribus baseline evaluation F_1", "READ-BAD evaluation scheme"]
blocks: [B3]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/1705.03311v2
    where: "s1. Grüning, Labahn, Diem, Kleber, Fiel, READ-BAD (arXiv v2, 6 PDF pages, read in full). Sec. III intro p.3; III.A.1-2 p.3; tolerance formula p.4; Alg. 1 and III.A.3-4, Eq. (2) p.4; Table I, Alg. 2, Eq. (3), III.A.5-6, III.B, III.C, Table II p.5; Table III p.6"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme/blob/7a2c86abcb413f0c3be364132040eb98240238f4/src/main/java/eu/transkribus/baselineevaluationscheme/Metric_BL_eval.java
    where: "s2. Reference implementation at commit 7a2c86a (2020-04-17): line 29 relTol = 0.25; lines 36-43 default constructor (fixed tolerances 10..30, desPolyTickDist 5); lines 82-134 calcMetricForPageBaseLinePolys (degenerate pages lines 89-109, normalisation lines 111-113, dynamic tolerance via Util.calcTols(..., 250, relTol) line 117 when maxTols[0] < 0); lines 138-173 calcPrecision (greedy alignment); lines 194-230 cntRelHits (count 1 within t, (3t - d)/(2t) between t and 3t; line 212 minDist = |xA - xC| + |yA - yC|)"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme/blob/7a2c86abcb413f0c3be364132040eb98240238f4/src/main/java/eu/transkribus/baselineevaluationscheme/Metric_BL_run.java
    where: "s3. Command-line entry point at commit 7a2c86a: lines 49-50 options minT/maxT ('default is -1 -> dynamic calculation'); lines 110-119 minT = maxT = -1 by default; line 240 new Metric_BL_eval(minT, maxT); lines 287-289 output 'Avg (over pages) P value', 'Avg (over pages) R value', 'Resulting F_1 value' = Util.fmeas(avg P, avg R)"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme/blob/7a2c86abcb413f0c3be364132040eb98240238f4/src/main/java/eu/transkribus/baselineevaluationscheme/util/BaseLineMetricResult.java
    where: "s4. At commit 7a2c86a: lines 43-67 addPerDistTolTickPerLineRecall and lines 74-98 addPerDistTolTickPerLinePrecision (page value = mean over lines, then mean over tolerance ticks; a null per-line array counts as 1.0); lines 132-148 calcRecall / calcPrecision (plain mean over pages)"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme/blob/7a2c86abcb413f0c3be364132040eb98240238f4/src/main/java/eu/transkribus/baselineevaluationscheme/util/Util.java
    where: "s5. At commit 7a2c86a: lines 286-289 normDesDist = blowUp then thinOut(desDist); line 489 calcTols(polyTruthNorm, tickDist, maxD, relTol); lines 707-712 fmeas = 2·rec·prec/(rec+prec), 0 when both are 0"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme
    where: "s6. Repository page and GitHub API record: licence LGPL-3.0, Java, last commit 7a2c86a 2020-04-17; README lines 1-3 link arXiv 1705.03311 and the standalone jar v0.1.3. Fetched 2026-12-19."
  - url: results/results.csv
    where: "s7. This repository, results/results.csv as of 2026-12-19: rows whose metric column is metric/cbad-f-value (172 rows: 27 reported, 145 reproduced, after the L-000206 merge), listed below by dataset"
  - url: runs/20261128-experimenter-kraken-cbad2017/notes.md
    where: "s8. This repository, run notes line 8 ('TranskribusBaseLineEvaluationScheme v0.1.3 prebuilt jar, txt input, dynamic tolerance') and lines 19-20 (pages the evaluator cannot load are excluded); experiments/shared/arabic_lines/score.py lines 10-11 and 41-43 (same jar, dynamic tolerance, 'F from page-averaged P and R')"
links: [paper/arxiv-1705.03311, metric/cbad-precision, metric/cbad-recall, dataset/read-bad, dataset/cbad-2019, dataset/diva-hisdb, code/transkribus-transkribusbaselineevaluationscheme, paper/arxiv-2606.04166, paper/doi-10-1007-s10032-025-00526-w, paper/arxiv-2508.19162]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Introduced by Grüning et al. (READ-BAD, DAS 2018) for baseline detection; used by the ICDAR 2017 cBAD competition and the ICDAR 2017 Competition on Layout Analysis for Challenging Medieval Manuscripts (Abstract p.1; Sec. I p.2) [s1]
- Input per page: G = set of GT baselines, H = set of hypothesis baselines, each a polygonal chain (Sec. III.A p.3) [s1]
- Step 1, normalisation: each chain is resampled so adjacent vertices are in each other's 8-neighbourhood (distance ≤ √2) (Sec. III.A.1 p.3) [s1]
- Step 2, tolerance per GT line g: estimate orientation αg by linear regression; dg = minimum distance, orthogonal to αg, from g to vertices of other GT chains that project inside g; dG = mean of all dg not set to the default; tg = 0.25 · min(dg, dG); dg defaults to 250 when no such vertex exists (Sec. III.A.2 pp.3-4) [s1]
- Step 3, coverage COV(p, q, t): for each vertex of p, take the minimum Euclidean distance d to vertices of q; count 1 if d ≤ t, (3t − d)/(2t) if t < d ≤ 3t, 0 otherwise; divide by the number of vertices of p; COVS takes a set of chains as q (Alg. 1, Sec. III.A.3 p.4) [s1]
- R value: R = Σ_{g∈G} COVS(g, H, tg) / |G|; no alignment, so segmentation errors are not penalised in R (Eq. (2) p.4; p.5) [s1]
- P value: P = Σ_{(g,h)∈M(G,H)} COV(h, g, tg) / |H|, where M is a one-to-one alignment of GT and HY chains (Eq. (3) p.5) [s1]
- Alignment M: greedy on the matrix cij = COV(hi, gj, tgj); repeatedly take a maximal element > 0, pair its row and column, delete them; stop when the maximum is 0 (Alg. 2, Sec. III.A.5 p.5) [s1]
- F value: F = 2·R·P / (R + P) (Sec. III.A.6 p.5) [s1]
- Multi-page: each page is evaluated on its own and the page-wise results are averaged, so pages with many lines (tables) do not dominate (Sec. III.B p.5) [s1]
- Short and long lines weigh the same, since per-line values are divided by the number of lines (p.5) [s1]
- Range 0 to 1, higher is better; the paper prints it as a fraction with 2-3 decimals (Tables II and III pp.5-6) [s1]
- Worked example: a GT line split into two equal halves gives R = 1.0 and expected P = 0.5 (p.5) [s1]

## Reference implementation

- Java tool, LGPL-3.0: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme; the README links the paper and a standalone jar v0.1.3 (footnote 4 p.3) [s1] [s6]
- Per-page computation: `Metric_BL_eval.calcMetricForPageBaseLinePolys`; greedy alignment in `calcPrecision`; coverage in `cntRelHits` with the (3t − d)/(2t) fall-off [s2]
- Tolerance: `Util.calcTols(polysTruthNorm, desPolyTickDist, 250, relTol)` with relTol = 0.25, used only when the tolerance range is negative (dynamic mode) [s2] [s5]
- Command line: `minT` and `maxT` default to −1, i.e. dynamic tolerance; giving them switches to a fixed range of integer tolerances [s3]
- Final output: "Avg (over pages) P value", "Avg (over pages) R value" and "Resulting F_1 value" = fmeas(avg P, avg R) [s3] [s5]
- Page value: mean over lines, then mean over tolerance ticks (a single tick in dynamic mode); corpus value: plain mean over pages [s4]

## Known pitfalls

- Corpus F is the harmonic mean of page-averaged P and page-averaged R, not the mean of per-page F values; the paper's "average is calculated for this page-wise results" does not say which (Sec. III.B p.5) [s1] [s3]
- Tolerance mode: the CLI default is dynamic (paper formula), but the `Metric_BL_eval()` default constructor uses fixed tolerances 10..30 and averages over them; a number produced via the library API may differ from the CLI number [s2] [s3]
- Normalisation in code: chains are blown up to every pixel and then thinned out to a tick distance of 5 (`desPolyTickDist = 5`), not kept at the √2 spacing described in the paper [s1] [s2] [s5]
- Empty pages: a null per-line array counts as 1.0, so a page with GT but no hypothesis gets P = 1.0 and R = 0, a page with hypotheses but no GT gets R = 1.0 and P = 0, and a page with neither gets P = R = 1.0 (Metric_BL_eval.java lines 89-107) [s2] [s4]
- R does not penalise merged or split lines; only P does, through the one-to-one alignment (pp.4-5) [s1]
- Distance in code: `cntRelHits` takes the Manhattan distance |Δx| + |Δy| between vertices (the Euclidean line is commented out), while Alg. 1 of the paper uses the Euclidean norm; tool values can differ slightly from the paper's definition (Alg. 1 p.4; Metric_BL_eval.java line 212) [s1] [s2]
- Greedy alignment is not guaranteed optimal; the authors say it is "in most practical cases the exact solution" (Sec. III.A.5 p.5) [s1]
- Tolerances are in pixels and derived from GT interline distance, so values depend on image resolution only through that distance; the 250 default applies to isolated lines (Sec. III.A.2 p.3) [s1]
- Third-party reimplementations exist: the Orli paper's numbers come from `orli test` (Hungarian matching, one fixed pixel tolerance), per the existing card `paper/arxiv-2606.04166`; such numbers are not guaranteed to equal the Java tool's (see that card) [s7]
- In this repository, runs scored with the v0.1.3 jar in dynamic mode exclude pages the evaluator cannot load from the averages; compare `pages_loaded` and `pages_total` in each run's metrics.json [s8]
- Unit: 167 of the 172 rows are stored as `fraction` and 5 as `pct`; check `unit` before comparing [s7]

## Which datasets use it

- cBAD 2017 / READ-BAD (`dataset/read-bad`), official metric (Sec. II, III pp.2-5) [s1]
- In this repository it is also applied to cBAD 2019, DIVA-HisDB, OHG, FCR, READ-ABP, the Orli corpus, AGAPET, ARAMS-28K, BADAM, MUHARAF, OpenITI Makhzan, RASM 2018, TranscriboQuest 2025, VML-AHTE and VML-MOC (rows below) [s7]

## Results in results/results.csv

- Reported, cBAD 2019 (`dataset/cbad-2019`): r-0084, r-0086 (Orli, `paper/arxiv-2606.04166`); r-0136 to r-0139 (`paper/doi-10-1007-s10032-025-00526-w`); r-1397 (kraken BLLA, `paper/doi-10-1109-icfhr2020-2020-00064`) [s7]
- Reported, kraken BLLA paper other sets: r-1400 (BADAM), r-1403 and r-1406 (OHG), r-1409 and r-1412 (Bozen) [s7]
- Reported, READ-BAD (`dataset/read-bad`): r-0132 to r-0135 (`paper/doi-10-1007-s10032-025-00526-w`) [s7]
- Reported, DIVA-HisDB: r-0140 (`paper/doi-10-1007-s10032-025-00526-w`); r-0175 to r-0178 (`method/connectivity-aware-unetpp`) [s7]
- Reported, Orli paper other sets: r-0087 (OHG), r-0089 (FCR), r-0091 (READ-ABP), r-0095 (Orli composite corpus) [s7]
- Reproduced, READ-BAD: r-0197, r-0198 (kraken); r-0779 to r-0787 (classical baselines) [s7]
- Reproduced, cBAD 2019: r-0203 to r-0206 (kraken fine-tune and zero-shot); r-0788, r-0789 (Orli) [s7]
- Reproduced, DIVA-HisDB: r-0207 to r-0210 (kraken); r-0328, r-0329, r-0331, r-0332, r-0334, r-0335, r-0337, r-0338, r-0340, r-0341, r-0343, r-0344, r-0346, r-0347, r-0349, r-0350, r-0352, r-0353, r-0355, r-0356, r-0358, r-0359, r-0361, r-0362, r-0364, r-0365, r-0367, r-0368, r-0370 to r-0377 (E-B7-04 kraken few-shot runs) [s7]
- Reproduced, MUHARAF: r-0211 to r-0214, r-0405, r-0413, r-0414, r-0422, r-0430, r-0438, r-0469 to r-0477 [s7]
- Reproduced, BADAM: r-0201, r-0202, r-0404, r-0412, r-0421, r-0429, r-0437, r-0460 to r-0468 [s7]
- Reproduced, ARAMS-28K: r-0401, r-0409, r-0418, r-0426, r-0434, r-0442, r-0444, r-0446, r-0448, r-0450, r-0452, r-0454, r-0456, r-0458 [s7]
- Reproduced, RASM 2018: r-0406, r-0415, r-0423, r-0431, r-0439 [s7]
- Reproduced, VML-AHTE: r-0407, r-0416, r-0424, r-0432, r-0440, r-0478 to r-0486 [s7]
- Reproduced, VML-MOC: r-0408, r-0417, r-0425, r-0433, r-0441 [s7]
- Reproduced, AGAPET: r-0543 to r-0547 [s7]
- Reproduced, TranscriboQuest 2025: r-0548 to r-0552 [s7]
- Reproduced, OpenITI Makhzan: r-0575 to r-0579 [s7]
- Reported, READ-BAD, defining paper (Table III, superpixel method of its ref. [27] on cBAD 2017 Simple and Complex test): r-1391, r-1394 (Table III p.6) [s1] [s7]

## Open questions

- Whether the v0.1.3 jar used in our runs is built from commit 7a2c86a or an earlier commit was not checked.
- Whether the official cBAD 2017 and 2019 competition rankings used dynamic tolerance and F from averaged P and R is stated in the competition reports, which were not read for this card.
