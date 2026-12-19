---
id: dataset/read-bad
type: dataset
title: "READ-BAD (cBAD 2017 dataset)"
aliases: ["READ-BAD", "cBAD", "cBAD 2017", "cBAD 2017 dataset", "ICDAR 2017 Competition on Baseline Detection dataset", "ScriptNet cBAD", "READ-ICDAR2017-cBAD-dataset"]
blocks: [B3]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/1705.03311v2
    where: "s1. Grüning, Labahn, Diem, Kleber, Fiel, 'READ-BAD: A New Dataset and Evaluation Scheme for Baseline Detection in Archival Documents', arXiv v2 (11 Dec 2017), PDF https://arxiv.org/pdf/1705.03311v2, 6 PDF pages, read in full. Abstract and Sec. I p.1-2; Sec. II.A-B p.2-3 (Fig. 1 p.2); Sec. II.C p.3; Sec. III p.3-5; Sec. IV and Table III p.5-6; Sec. V and ref. [26] p.6. Published at DAS 2018 (DOI 10.1109/DAS.2018.38, see paper/arxiv-1705.03311)"
  - url: https://zenodo.org/records/257972
    where: "s2. Zenodo record 257972 (DOI 10.5281/zenodo.257972, the version cited as ref. [26] in s1), read via https://zenodo.org/api/records/257972 on 2026-12-19: title 'ScriptNet: ICDAR 2017 Competition on Baseline Detection in Archival Documents (cBAD)', creators Diem, Kleber, Fiel, Grüning, Gatos, publication date 2017-01-23, licence cc-by-4.0, access open, description, 4 files with sizes and md5"
  - url: https://zenodo.org/records/1491441
    where: "s3. Zenodo record 1491441 (DOI 10.5281/zenodo.1491441, latest version, concept DOI 10.5281/zenodo.746925), read via https://zenodo.org/api/records/1491441 on 2026-12-19: created 2018-11-20, licence cc-by-sa-4.0, access open, description (2035 pages, Track A / Track B, 'Version 3 is the version of the cBad competition', 'Version 4 contains also the page region ...'), one file READ-ICDAR2017-cBAD-dataset-v4.zip 4,192,982,772 bytes, md5 5004e86616187cae3f2d177baaabbfe4"
  - url: https://zenodo.org/api/records/1491441/versions?allversions=true
    where: "s4. Zenodo versions list of concept 746925, read 2026-12-19: four records. 257972 (created 2017-01-23, cc-by-4.0, 4 tar.gz files); 835441 (created 2017-07-27, cc-by-sa-4.0, READ-ICDAR2017-cBAD-dataset.zip 4,189,108,379 bytes, md5 7c27c484b7d7b94b1d7da5631c19cd96); 1208366 (created 2018-03-27, cc-by-sa-4.0, READ-ICDAR2017-cBAD-dataset-v3.zip 4,193,862,516 bytes, md5 81b8cc8aedc9021febcae840b551b870); 1491441 (created 2018-11-20, cc-by-sa-4.0, v4 zip as in s3)"
  - url: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme
    where: "s5. Reference evaluation tool named in s1 (Sec. III p.3, footnote 4): Java, LGPL-3.0; carded as code/transkribus-transkribusbaselineevaluationscheme by lead L-000146 (GitHub API, last commit 7a2c86a on 2020-04-17)"
  - url: results/results.csv
    where: "s6. This repository, results/results.csv as of 2026-12-19 after the L-000409 merge: the 48 rows whose dataset column is dataset/read-bad (37 reported, 11 reproduced), ids listed under 'Reported results on it'"
  - url: runs/20261128-experimenter-kraken-cbad2017/notes.md
    where: "s7. This repository, run notes of experiment E-B3-02, sections 'What was run' and 'Deviations and things to check': data READ-ICDAR2017-cBAD-dataset-v4.zip (Zenodo 1491441); Zenodo answered HTTP 403 from the DGX network and the owner copied the zip in; complex test track 88,647 GT baselines"
links: [paper/arxiv-1705.03311, metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, code/transkribus-transkribusbaselineevaluationscheme, dataset/cbad-2019, method/aru-net, method/jia-2021-baseline-primitives, method/kraken-blla, method/projection-profile, method/docstrum, method/rlsa, method/gruening-2017-superpixel-line-detection]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A dataset of 2036 archival page images from 9 European archives, annotated with one baseline per text line, 132,124 baselines in total (Abstract p.1; Sec. II.C p.3). [s1]
- It is the dataset of the ICDAR 2017 Competition on Baseline Detection (cBAD); the paper calls it "the ICDAR 2017 Competition on Baseline Detection (cBAD) dataset [26]" (Sec. II p.2). [s1]
- It is split into two subsets that became the two competition tracks: Simple Documents (Track A) and Complex Documents (Track B) (Sec. II.B p.3; Fig. 1 p.2). [s1] [s3]
- It comes with a baseline evaluation scheme (R, P, F values), carded as `metric/cbad-f-value` (Sec. III pp.3-5). [s1]
- Made by the University of Rostock (CITlab) and TU Wien (Computer Vision Lab) in the EU Horizon 2020 project READ (title block p.1; Acknowledgment p.6). [s1]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical archival documents written between 1470 and 1930. Nine collections: Archive Bistum Passau (ABP, parish registers of baptisms, marriages, funerals, photographed at 300 dpi); Bohisto, Bozen State Archive (council minutes 1470-1804); Venice Time Machine, EPFL (indexes of records, property transactions, death registrations, 16th-18th c.); Humboldt University Berlin (student notes of A. von Humboldt's lectures, 1827-1829); National Archive Finland (account, court, census and church books, 1774 to the 1930s); Marburg State Archive (Grimm collection: letters, postcards, greeting cards); University College London (Bentham papers, 1760-1832); Brabant Archive, BHIC (tables with census information); University Library Basel (unibas, e-manuscripta) (Sec. II.B p.2-3). Zenodo v1 describes the second track as "handwritten and printed documents" with tables and marginalia; v4 names "marginalia, tables, and noise" for Track B | [s1] [s2] [s3] |
| Pages (train/val/test) | Paper: 2036 pages after review. Train: 30 images per collection, giving 216 (Simple) and 270 (Complex); the rest is test; no validation split (Sec. II.B-C p.3). Test-set GT line counts: Simple 14,735, Complex 88,962 (Table III p.6). Zenodo v2-v4 descriptions say 2035 pages | [s1] [s3] [s4] |
| Classes (exact list) | One object type: the text-line baseline (a polyline). Text regions are also annotated. Not annotated: decoration lines, dotted lines, images, noise/stains, initials, bleed-through text. A baseline is split if it spans columns, spans pages, or joins marginalia and body text; a line clearly outside a table system may cross column borders (Sec. II.A p.2; Sec. II.C p.3) | [s1] |
| Track difference | Simple Documents: simple layouts, text regions given, so it tests text-line segmentation only. Complex Documents: full-page tables, multi-column text, rotated lines; the baselines must also be split correctly with the layout (Sec. II.B p.3). Zenodo v4: Track A is published with annotated text regions, Track B "provides only the page area" | [s1] [s3] |
| Annotation format | PAGE XML with text regions and baselines, annotated by DigiTexx, then reviewed by two independent operators (Sec. II.C p.3). Zenodo v1: training set images plus PAGE XML, test set images only. Zenodo v2-v4: images plus PAGE XML with text regions and baselines; v4 also holds the page region and, for double pages, the page split as a separator | [s1] [s2] [s3] |
| Licence | Differs by version. Zenodo v1 (record 257972, the DOI cited in the paper): `cc-by-4.0`. Zenodo records 835441, 1208366 (v3, the competition version) and 1491441 (v4): `cc-by-sa-4.0` (Creative Commons Attribution-ShareAlike 4.0, https://creativecommons.org/licenses/by-sa/4.0/) | [s2] [s3] [s4] |
| Access | Direct: all four Zenodo records are `open`, no login | [s2] [s3] [s4] |
| Download URL(s) and size | v4: https://zenodo.org/records/1491441 , READ-ICDAR2017-cBAD-dataset-v4.zip, 4,192,982,772 bytes, md5 5004e86616187cae3f2d177baaabbfe4. v3: https://zenodo.org/records/1208366 , READ-ICDAR2017-cBAD-dataset-v3.zip, 4,193,862,516 bytes, md5 81b8cc8aedc9021febcae840b551b870. v1: https://zenodo.org/records/257972 , four tar.gz files (train complex 572,263,199 B; train simple 331,394,600 B; test complex 2,319,064,864 B; test simple 964,465,252 B) | [s2] [s3] [s4] |
| Official metric + eval script | R value, P value and their harmonic mean F, per page, then averaged over pages (Sec. III p.3-5); see `metric/cbad-f-value`. Reference tool: TranskribusBaseLineEvaluationScheme, Java, LGPL-3.0 (Sec. III p.3, footnote 4) | [s1] [s5] |

## Reported results on it
- In the paper, the training-free superpixel method of ref. [27] scores R 0.941, P 0.884, F1 0.912 on the Simple test set and R 0.67, P 0.795, F1 0.728 on the Complex test set (Table III p.6). [s1]
- These six numbers are r-1389 to r-1394 in `results/results.csv` (method `method/gruening-2017-superpixel-line-detection`). [s6]
- Reported rows quoted by a review (`paper/doi-10-1007-s10032-025-00526-w`, Table 9), not checked in the original papers: r-0132, r-0133 (ARU-Net, Track A and B), r-0134, r-0135 (Jia et al. 2021, Track A and B). [s6]
- Reported rows merged by L-000409 (curator, 2026-12-19), not yet checked against their papers: r-1642 to r-1644 (`method/kiessling-2019-baseline-unet`, Simple Track, from `paper/arxiv-1907.04041` Table 1); r-1689 to r-1696, r-1709 to r-1716, r-1729 to r-1736 (`method/doc-ufcn`, READ-Simple and READ-Complex subsets of the Doc-UFCN paper's own 486-page READ-BAD set, pixel-level metrics, `paper/arxiv-2012.14163` Tables II and IV). [s6]
- Reproduced rows (our runs, all on Zenodo v4, test split, metric `metric/cbad-f-value`): [s6]
  - r-0197, r-0198: kraken blla stock model, Track A and B, run `runs/20261128-experimenter-kraken-cbad2017`. [s6]
  - r-0779 to r-0781: projection profile, Docstrum, RLSA, Track A with GT regions given, run `runs/20261217-experimenter-classical-baselines-cbad2017`. [s6]
  - r-0782 to r-0787: the same three methods on the whole page, Track A and B, same run. [s6]

## Known issues (label noise, overlaps, leakage)
- Page count differs between sources: the paper says 2036 pages (Abstract, Sec. II.C) while the Zenodo v2-v4 descriptions say 2035. [s1] [s3]
- The paper's own sampling numbers do not add up: it samples 250 images from each of 9 collections and says this gives 2500 images, then that removal "reduced from 2250 to 2118" (Sec. II.B-C pp.2-3). [s1]
- 30 training images per collection over 9 collections is 270; the paper gives 270 for Complex but 216 for Simple without saying which collections are in each subset (Sec. II.B p.3). [s1]
- Four Zenodo versions exist; v4 adds page regions and page-split separators, and the competition used v3. Results should name the version. [s3]
- Our runs count 88,647 GT baselines in the v4 Complex test set, the paper's Table III gives 88,962 (version difference not checked). [s1] [s7]
- Licence changed from CC BY 4.0 (v1) to CC BY-SA 4.0 (later versions); ShareAlike applies to derived copies (e.g. converted annotations) of the later versions. [s2] [s4]
- Zenodo answered HTTP 403 ("unusual traffic") to the DGX network during E-B3-02; the owner fetched the zip elsewhere. [s7]

## Open questions
- Which collections make up the Simple subset (216 training images) is not stated in the paper; the 2017 competition report (`leads/queue.jsonl` L-000217, Diem et al., ICDAR 2017) may say.
- Exact page counts per split and track: our run logs show 539 Track A and 1010 Track B test pages (results rows r-0197/r-0198 conditions), i.e. 1549 test + 486 train = 2035, matching Zenodo, not the paper's 2036; a dataset agent should confirm from the files.
- Whether the cBAD 2019 dataset (`dataset/cbad-2019`) reuses any cBAD 2017 page (relevant to the kraken stock model, trained on cBAD 2019).
- `results/results.csv` row r-0921 uses the slug `dataset/cbad` (linked from `metric/f-measure`); it is probably this dataset, for the curator to decide.

## Local copy (dataset agent fills)
