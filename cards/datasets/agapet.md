---
id: dataset/agapet
type: dataset
title: "Agapet (Christian Arabic HTR Model) Training Datasets"
aliases: ["Agapet", "Agapet training datasets", "Zenodo 15473122", "agapet"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://zenodo.org/records/15473122   # s1
    where: "Zenodo record metadata read through https://zenodo.org/api/records/15473122 on 2026-12-19: title, resource_type dataset, version 1.0.0, publication_date 2025-05-20, DOI 10.5281/zenodo.15473122, license id cc-by-4.0, creators Ibrahim, Habib (University of Tübingen) and DiRusso, Giovanni (Harvard University), related_identifiers isSupplementTo 10.5281/zenodo.14382311"
  - url: https://zenodo.org/records/15473122   # s2
    where: "Same record, field 'description' (read in full 2026-12-19): paragraph 1 (images + expert-corrected segmentation and transcription, PAGE .XML, used for training and testing the Agapet HTR models) and the three-item contents list"
  - url: https://zenodo.org/records/15473122   # s3
    where: "Same record, API files list 2026-12-19: 'SA-418 (13th cent).zip' 366,104,900 B md5 4cf6ebb1be75511f59bd6c23726cfef0; 'Sin423 (17th cent).zip' 63,458,654 B md5 c27b5ed444d587f27f330dc7684dce85; 'BnF Arabe 76 pp 68-78.zip' 97,007,724 B md5 23348293f23da17ba20956971cb076b4"
  - url: https://creativecommons.org/licenses/by/4.0/   # s4
    where: "Licence deed for the record's license id cc-by-4.0"
  - url: experiments/shared/arabic_lines/datasets.json   # s5
    where: "This repository, entry slug 'agapet': pages '592 (342 + 239 + 11, zip directories)', split 'none: seeded val 10 / pool 20 / test rest', annotation 'line polygons + baselines (Transkribus)', format 'PAGE 2013-07-15', marginal_labels 'UNVERIFIED', notes (completeness unverified; Sin423 images 1132 x 800)"
  - url: experiments/shared/arabic_lines/prepare.py   # s6
    where: "This repository, function read_agapet (lines 260-276): reads every PAGE xml in the three extracted zips (METS.xml skipped), TextLine Coords + Baseline; DATASETS['agapet'] (line 59): random split, n_val 10, n_pool 20"
  - url: runs/20261217-experimenter-oracle-agapet-zeroshot/metrics.json   # s7
    where: "This repository, E-B3-06 oracle run on the test split: flags.pages 562, flags.gt_lines 17361, flags.gt_baselines_derived 1, flags.gt_pages_polygons_derived 0"
  - url: runs/20261217-experimenter-arabic-lines-zeroshot-summary/notes.md   # s8
    where: "This repository, section '2026-12-17 extension: Agapet and TranscriboQuest 2025': data table (592 pages, 562 test, 17,361 GT lines), 'Findings and caveats' first bullet (GT covers main text block only on SA-418; per-manuscript cBAD F), 'Where the data came from' (Zenodo 403 to curl's default user agent; owner's Drive copy, md5 match)"
  - url: results/results.csv   # s9
    where: "This repository, results/results.csv as of 2026-12-19: rows whose dataset column is dataset/agapet: r-0543 to r-0547, all kind reproduced, metric/cbad-f-value, split test"
  - url: https://zenodo.org/records/14382311/files/Some%20notes%20on%20Agapet.pdf   # s10
    where: "Project report 'Agapet - Advanced HTR for Christian Arabic Manuscripts' (H. Ibrahim, Zenodo 14382311, 2024-12-11), read in full 2026-12-19: p. 1 'Background' (project aims), PDF p. 5 paragraph on polygon errors and footnote 3 (locator corrected by curator L-000459; the PDF has 10 pages)"
links: [paper/doi-10-5281-zenodo-15473122, concept/page-xml, metric/cbad-f-value, method/kraken-blla, method/surya, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Images with expert-corrected line segmentation and transcription of three Christian Arabic manuscripts, in PAGE XML. [s2]
- Released on Zenodo (v1.0.0, 2025-05-20) by Habib Ibrahim and Giovanni DiRusso as the training and test data of the Agapet HTR models. [s1] [s2]
- Built for HTR; the line segmentation (polygons and baselines) makes it usable as text-line ground truth. [s2] [s5]
- The record supplements a project report on the Agapet HTR project (Zenodo 14382311). [s1] [s10]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Handwritten Christian Arabic manuscripts: SA-418 (13th century), Sinai Arabic 423 (17th century), BnF Arabe 76 (14th century) | [s2] |
| Pages (train/val/test) | Record: SA-418 342 pages; Sinai Arabic 423 478 pages across 239 images; BnF Arabe 76 11 pages. No official split. Our copy: 592 PAGE files (342 + 239 + 11); our seeded split 10 val / 20 pool / 562 test | [s2] [s5] [s7] |
| Lines | Not stated in the record. Our parse counts 17,361 GT lines on the 562 test pages | [s7] [s8] |
| Classes (exact list) | Not stated in the record. Line level: TextLine; region types in the files not checked | [s2] [s5] [s6] |
| Annotation format | PAGE XML (record); our copy is PAGE 2013-07-15 from Transkribus, with TextLine polygons and baselines (1 of 17,361 test lines lacks a baseline) | [s2] [s5] [s6] [s7] |
| Licence | Creative Commons Attribution 4.0 International (CC-BY-4.0), https://creativecommons.org/licenses/by/4.0/ | [s1] [s4] |
| Access | direct (Zenodo, no login) | [s1] [s3] |
| Download URL(s) and size | https://zenodo.org/records/15473122: three zips, 526,571,278 B total (366,104,900 + 63,458,654 + 97,007,724 B; md5 in sources) | [s3] |
| Official metric + eval script | None defined with the dataset | [s2] |

## Known issues (label noise, overlaps, leakage)
- On SA-418, only the main text block is annotated: marginal notes, headers, bottom notes and lines of the facing page have no GT lines, so detectors' precision is understated. [s8]
- The record calls SA-418 and Sinai Arabic 423 "Full segmentation", yet our run found unannotated marginal and facing-page lines on SA-418 (above); completeness was not checked on all files. [s2] [s5] [s8]
- Sinai Arabic 423 images in our copy are low-resolution (1132 x 800 px); the record counts 478 pages across 239 images (two pages per image). [s2] [s5] [s8]
- The project report attributes HTR errors to automatically drawn line polygons that are "slightly shifted"; whether the released polygons are corrected was not checked. [s2] [s10]
- Zenodo returns HTTP 403 to curl's default user agent; a generic user agent works. [s8]

## Reported results
- No results are reported with the dataset record. [s2]

## Results in this repository
- Reproduced, cBAD F on the 562 test pages, zero-shot (E-B3-06): r-0543 (`method/kraken-blla`), r-0544 (`method/surya`), r-0545 (`method/doc-ufcn`), r-0546 (`method/pp-ocrv5-det`), r-0547 (`method/pp-ocrv5-det-quad`). [s9]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. E-B3-06 took the three zips from the owner's Drive copy (md5 = Zenodo checksums) into `$DATA_ROOT/arabic-lines/_raw/agapet` via `experiments/shared/arabic_lines/get_data.sh`, prepared with `prepare.py`. [s5] [s8]

## Open questions
- Curator check (L-000459, 2026-12-19): the s10 page locator was wrong (the polygon paragraph is on PDF p. 5, not pp. 3-4), and the line "the record does not say that every line is segmented" conflicted with the record's "Full segmentation" wording; both fixed. Every other line held against s1-s10 (Zenodo API with a non-curl user agent; curl's default agent got HTTP 403 again). Left `found`.
- Exact PAGE region types per manuscript (marginal regions present or not).
- Whether BnF Arabe 76 pages were used for test only ("used for further testing of the eScriptorium models" per the record) and which pages the Agapet models trained on.
- Where the Agapet HTR models are published (the record names Transkribus and eScriptorium/Kraken formats without a link).
