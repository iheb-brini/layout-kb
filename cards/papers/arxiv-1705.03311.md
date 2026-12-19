---
id: paper/arxiv-1705.03311
type: paper
title: "READ-BAD: A New Dataset and Evaluation Scheme for Baseline Detection in Archival Documents"
aliases: ["READ-BAD", "cBAD evaluation scheme paper", "Grüning et al. 2018 (DAS)"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/1705.03311v2
    where: "s1. arXiv v2 (11 Dec 2017), PDF https://arxiv.org/pdf/1705.03311v2, 6 PDF pages, read in full. Page numbers below are PDF pages: p.1 abstract and Sec. I; p.2 Sec. I end, Sec. II.A-B, Fig. 1; p.3 Sec. II.B splits, II.C, Sec. III, III.A steps 1-2; p.4 Fig. 2, tolerance formula, Alg. 1, steps 3-4 and Eq. (2); p.5 Table I, Alg. 2, Eq. (3), steps 5-6, Sec. III.B, III.C, Table II, Sec. IV start; p.6 Table III, Sec. V, references"
  - url: https://export.arxiv.org/api/query?id_list=1705.03311
    where: "s2. arXiv API record: title, five authors, published 2017-05-09, updated 2017-12-11, comment 'Submitted to DAS2018'. Fetched 2026-12-19."
  - url: https://api.crossref.org/works/10.1109/DAS.2018.38
    where: "s3. Crossref record of DOI 10.1109/DAS.2018.38: same title, container '2018 13th IAPR International Workshop on Document Analysis Systems (DAS)', pages 351-356, published 2018-04. Fetched 2026-12-19."
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme
    where: "s4. Repository page and GitHub API record: licence LGPL-3.0, language Java, 10 stars, last commit 7a2c86a on 2020-04-17; README lines 1-3 link arXiv 1705.03311 and a standalone jar TranskribusBaseLineEvaluationScheme_v0.1.3.tar.gz. Fetched 2026-12-19."
links: [metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, dataset/read-bad, code/transkribus-transkribusbaselineevaluationscheme]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)

- Introduces the cBAD (ICDAR 2017 Competition on Baseline Detection) dataset of 2036 archival page images from 9 European archives with 132,124 annotated baselines (Abstract p.1; Sec. II.C p.3) [s1]
- Introduces a baseline-based evaluation scheme (R-value, P-value and their harmonic mean, the F value) that needs no binarization or pixel-level ground truth and handles skewed and rotated lines (Abstract p.1; Sec. III pp.3-5) [s1]
- The scheme was used by the ICDAR 2017 cBAD competition and the ICDAR 2017 Competition on Layout Analysis for Challenging Medieval Manuscripts (Abstract p.1; Sec. I p.2) [s1]
- Reports a training-free superpixel baseline system (ref. [27]): F1 0.912 on the Simple test track and 0.728 on the Complex test track (Table III p.6) [s1]
- Authors Tobias Grüning, Roger Labahn (University of Rostock), Markus Diem, Florian Kleber, Stefan Fiel (TU Wien); arXiv comment "Submitted to DAS2018"; published at DAS 2018, pp. 351-356, DOI 10.1109/DAS.2018.38 (title block p.1) [s1] [s2] [s3]

## Task(s) addressed

- B3: text-line detection represented by baselines, in historical and archival documents; entity classification and reading order are explicitly ignored (Sec. I p.1) [s1]
- B1-type contribution for B3: a dataset plus an evaluation protocol (metric) (Sec. I p.2) [s1]

## Method

- Evaluation scheme, carded as `metric/cbad-f-value` (with P and R as `metric/cbad-precision`, `metric/cbad-recall`): polygonal-chain normalization, per-GT-line tolerance tg = 0.25 · min(dg, dG), coverage function with linear fall-off between t and 3t, R averaged over GT lines, P over a greedy one-to-one alignment divided by the number of hypothesis lines, F = 2RP/(R+P), page-wise averaging (Sec. III pp.3-5) [s1]
- The scheme is implemented in Java as a standalone command-line tool, licensed LGPLv3, at github.com/Transkribus/TranskribusBaseLineEvaluationScheme (Sec. III p.3, footnote 4 p.3) [s1] [s4]
- Baseline definition: "the virtual line where most characters rest upon and descenders extend below"; one baseline per text line; non-textual symbols not annotated; a baseline is split if it spans columns, pages, or connects marginalia and body text (Sec. II.A p.2) [s1]
- Baseline system of Sec. IV is the method of ref. [27] (Grüning, Leifert, Strauß, Labahn, ICDAR 2017): clustering of superpixels computed with FAST, no training, applied to the test sets without parameter tuning (Sec. IV p.5) [s1]

## Datasets used

- cBAD 2017 dataset (`dataset/read-bad`): 250 images sampled per archival collection (2500), reduced to 2118 after quality/content removal, then 2036 after review; annotation by DigiTexx in PAGE XML (text regions and baselines) (Sec. II.B-C pp.2-3) [s1]
- Nine collections: Archive Bistum Passau (ABP), Bohisto (Bozen State Archive), Venice Time Machine (EPFL), Humboldt University Berlin (HUB), National Archive Finland (NAF), Marburg State Archive, University College London (UCL, Bentham papers), Brabant Archive (BHIC), University Bibliography Basel (unibas, e-manuscripta) (Sec. II.B p.2) [s1]
- Documents written between 1470 and 1930 (Sec. II.B p.3) [s1]
- Two subsets: Simple Documents (simple layouts, text regions annotated) and Complex Documents (full-page tables, multi-column text, rotated lines); 30 training images per collection give 216 training images for Simple and 270 for Complex; the rest is test (Sec. II.B p.3) [s1]
- Data and GT public at Zenodo, DOI 10.5281/zenodo.257972 (ref. [26] p.6) [s1]
- Test-set line counts from Table III: Simple 14,735 GT lines, Complex 88,962 GT lines (Table III p.6) [s1]

## Reported results

- Table III (results/inbox/L-000146.csv): method of ref. [27] on cBAD 2017 test sets [s1]

| Track | GT lines | HY lines | R | P | F1 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Simple | 14735 | 15836 | 0.941 | 0.884 | 0.912 | [s1] |
| Complex | 88962 | 50166 | 0.67 | 0.795 | 0.728 | [s1] |

- Table II gives R, P, F1 for five subsets of the four GT and four HY baselines of the Fig. 2a snippet at a fixed tolerance of 20 (e.g. all lines: R 0.91, P 0.61, F1 0.73); these are worked examples of the metric, not benchmark results, and are not written to results/inbox (Table II p.5) [s1]

## Code and weights

- Evaluation tool: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme, LGPL-3.0, Java; README offers a standalone jar v0.1.3 (footnote 4 p.3) [s1] [s4]
- Code of the baseline system of Sec. IV: not linked in this paper (whole text) [s1]
- Sampling script for the collection step: https://github.com/TUWien/Benchmarking (footnote 1 p.2) [s1]

## Limitations stated by authors

- The baseline method of [27] "struggles if faced with complex layouts", suffers from undersegmentation, and scores lower on the Complex track (Sec. IV p.6) [s1]
- The greedy alignment is chosen because no reading order is available; the authors state it is "in most practical cases the exact solution", i.e. not guaranteed optimal (Sec. III.A.5 p.5) [s1]
- The tolerance default of 250 is used when a GT line has no neighbouring vertices to estimate interline distance (Sec. III.A.2 p.3) [s1]

## Leads raised

- `leads/inbox/L-000146-1.json`: `check_code` for `code/transkribus-transkribusbaselineevaluationscheme` (footnote 4 p.3) [s1]
- `leads/inbox/L-000146-2.json`: `read_paper` ref. [25], Diem et al., "cBAD: ICDAR2017 Competition on Baseline Detection", ICDAR 2017, pp. 1355-1360 (ref. [25] p.6) [s1]
- `leads/inbox/L-000146-3.json`: `read_paper` ref. [27], Grüning et al., "A robust and binarization-free approach for text line detection in historical documents", ICDAR 2017, pp. 236-241 (ref. [27] p.6) [s1]
- Not proposed: `download_dataset` for `dataset/read-bad`, because lead L-000178 already covers its card; the curator may add one (ref. [26] p.6) [s1]
