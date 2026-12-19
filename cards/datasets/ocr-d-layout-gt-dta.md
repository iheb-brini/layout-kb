---
id: dataset/ocr-d-layout-gt-dta
type: dataset
title: "OCR-D-LAYOUT-GT-DTA"
aliases: ["OCR-D-DTA", "ocrd-dta", "OCR-D-LAYOUT_DTA", "Zenodo 19348674"]
blocks: [B1, B3, B4, B7]
status: verified
scope: in
sources:
  - url: https://zenodo.org/records/19348674   # s1
    where: "Zenodo record metadata read through https://zenodo.org/api/records/19348674 on 2026-12-19: title 'OCR-D-LAYOUT-GT-DTA'; resource_type dataset; version 1.0; publication_date 2026-03-31; DOI 10.5281/zenodo.19348674, concept DOI 10.5281/zenodo.19348673; license id cc-by-sa-4.0; creators Langhanki, Florian and Reul, Christian (ZPD 'Kallimachos', Universität Würzburg); community ocrd"
  - url: https://zenodo.org/records/19348674/files/OCR-D-LAYOUT-GT-DTA.md   # s2
    where: "Datasheet in the record (paper/doi-10-5281-zenodo-19348674), read in full 2026-12-19: section 'Description'"
  - url: https://zenodo.org/records/19348674/files/OCR-D-LAYOUT-GT-DTA.md   # s3
    where: "Datasheet, 'Composition': 'Object type', 'Dataset structure', 'Compliance with Standard(s)', 'Data splits', 'Language', 'Descriptive Statistics' ('The dataset amounts to 6,38 GB')"
  - url: https://zenodo.org/records/19348674/files/OCR-D-LAYOUT-GT-DTA.md   # s4
    where: "Datasheet, 'Data Collection Process': 'Source Data Producers' paragraph and 'Preprocessing and Cleaning'"
  - url: https://zenodo.org/records/19348674/files/OCR-D-LAYOUT-GT-DTA.md   # s5
    where: "Datasheet, 'Distribution' > 'Licensing information' (CC-BY-SA-4.0, https://creativecommons.org/licenses/by-sa/4.0/legalcode) and 'Citation information' (BibTeX key Langhaki_2026_19348674, title 'OCR-D-LAYOUT_DTA', month apr, year 2026); 'Ethical considerations' > 'Personal or other sensitive information' and 'Potential societal impact'"
  - url: https://zenodo.org/records/19348674   # s6
    where: "Zenodo API files list, 2026-12-19: batches.tar.gz 4,928,471,444 B md5 416ad39bc0fdb317968abc6eadba99d0; batches_lines.tar.gz 124,619,475 B md5 94f7fb9a1dcb0c4e460e361ca971dc5c; graphic-region_lines.tar.gz 1,158,708,479 B md5 c8427b1ca9e68821b54f52d0d6b322b5; marginalia_lines.tar.gz 597,297,196 B md5 e0528ff2d3838e780b73aebeb523b98f; OCR-D-LAYOUT-GT-DTA-filelisting.csv 1,028,587 B md5 88450812b40898c36c73c8dbe90cc782; OCR-D-LAYOUT-GT-DTA.md 9,279 B; sum 6,810,134,460 B; access open"
  - url: https://zenodo.org/records/19348674/files/OCR-D-LAYOUT-GT-DTA-filelisting.csv   # s7
    where: "File listing CSV in the record (16,301 file rows after the header; recounted by curator L-000416 on 2026-12-19), counted 2026-12-19: batches/ 4,413 .jpg + 4,413 .xml in 22 folders batch_01 to batch_22; batches_lines/ 4,413 .xml; graphic-region_lines/ 963 .jpg + 963 .xml; marginalia_lines/ 568 .jpg + 568 .xml"
  - url: runs/20261129-experimenter-reading-order-historical-ocrd/data_stats_ocrd-dta.json   # s8
    where: "This repository, E-B4-03 parse of batches/ (whole file): xml_files 4413, pages_with_reading_order 4412, pages_without_reading_order 1, pages_without_pairs 13, ro_regions 20600, regions_not_in_ro 3172, gt_pairs 55308, pages_ro_equals_xml_order 1959"
  - url: runs/20261129-experimenter-reading-order-historical-ocrd/notes.md   # s9
    where: "This repository, E-B4-03 run notes, 'Surprises / problems' bullets 2-3: Zenodo returned 403 to API download URLs from the DGX; the owner downloaded batches.tar.gz by hand, md5 416ad39bc0fdb317968abc6eadba99d0 checked, 4,413 PAGE files, archive deleted after extraction"
  - url: experiments/E-B4-03/README.md   # s10
    where: "This repository, E-B4-03 README, section 'What each GT really contains' > 'OCR-D-LAYOUT-GT-DTA' (how ReadingOrder groups are turned into pairs; regions outside the ReadingOrder are not items) and open decision 4 (reading order called gold by owner decision)"
  - url: results/results.csv   # s11
    where: "This repository, results/results.csv as of 2026-12-19: the 16 rows whose dataset column is dataset/ocr-d-layout-gt-dta (r-0223 to r-0230, r-0243 to r-0248, r-0792, r-0793), all kind reproduced; conditions of r-0229, r-0230 say 'SUPERSEDED by r-0792' / 'r-0793'"
links: [paper/doi-10-5281-zenodo-19348674, concept/page-xml, method/top-to-bottom-order, method/xy-cut, method/column-aware-order, method/layoutreader, method/paddleocr-vl, metric/kendall-tau, metric/reading-order-edit-distance, dataset/textbite]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A layout ground-truth dataset of 5,944 pages from historical documents, released on Zenodo (record 19348674, v1.0, 2026-03-31). [s1] [s2]
- Core part: 4,413 Deutsches Textarchiv (DTA) pages with PAGE-XML regions and reading order, plus PAGE-XML text lines for the same images. [s2]
- Extra parts: 963 pages with graphic regions and 568 pages with marginalia, with images and PAGE-XML. [s2]
- Made by ZPD, Universität Würzburg, in the DFG project "Robust and high-performance methods for layout analysis in OCR-D". [s1] [s2]
- Primary source: the datasheet in the record, carded as `paper/doi-10-5281-zenodo-19348674`; no paper is cited. [s2] [s5]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical German prints: monographs, broadsheets, dissertations published before the middle of the 19th century; language German; source Deutsches Textarchiv | [s3] [s4] [s5] |
| Pages (train/val/test) | No splits ("does not contain data splits"). 5,944 GT pages: batches 4,413 (regions + reading order), batches_lines 4,413 xml for the same images (lines), graphic-region_lines 963, marginalia_lines 568 | [s3] [s7] |
| Classes (exact list) | Not listed in the record or datasheet. PAGE region types per the OCR-D GT Guidelines; the datasheet names graphic regions (graphicRegion) and marginalia | [s2] [s3] |
| Annotation format | PAGE-XML (PRImA schema), OCR-D GT Guidelines; images JPEG; regions with reading order in batches/, text lines (polygons and baselines) in batches_lines/, region and line annotations in graphic-region_lines/, region annotations in marginalia_lines/ (the datasheet says "region annotations only" for marginalia_lines despite the folder name) | [s3] [s4] |
| Licence | CC-BY-SA-4.0 (Creative Commons Attribution-ShareAlike 4.0, https://creativecommons.org/licenses/by-sa/4.0/legalcode) | [s1] [s5] |
| Access | direct (Zenodo, open, no login) | [s6] |
| Download URL(s) and size | https://zenodo.org/records/19348674: batches.tar.gz 4,928,471,444 B; batches_lines.tar.gz 124,619,475 B; graphic-region_lines.tar.gz 1,158,708,479 B; marginalia_lines.tar.gz 597,297,196 B; file listing CSV 1,028,587 B; datasheet 9,279 B; md5 per file in sources | [s6] |
| Official metric + eval script | None stated | [s2] [s3] |

## Construction
- The DTA source data were produced by a digitisation service provider in PAGE-XML; GT followed the OCR-D transcription guidelines on level 3. [s4]
- Pages were selected by heuristics from existing segmentations: many different region types, under-represented region types, polygons that suggested accurate tagging. [s4]
- The 4,424 selected pages were checked by hand in LAREX and corrected where necessary for accuracy and tagging guidelines. [s4]
- Line polygons and baselines were generated with a modified OCRopus line segmentation script (ocrd_cis, branch fix-alpha-shape) and checked heuristically. [s4]

## Known issues (label noise, overlaps, leakage)
- No official splits; results from different groups are not comparable unless the split is stated. [s3]
- Text lines are machine-generated and only heuristically checked, not checked by hand. [s4]
- The datasheet says 4,424 pages were checked in LAREX; the release has 4,413 pages in batches/. [s4] [s7]
- The datasheet does not say that the reading order itself was checked; E-B4-03 treats it as gold by owner decision. [s4] [s10]
- Our parse of batches/: 1 of 4,413 pages has no ReadingOrder, 13 have no ordered pair, 3,172 regions sit outside the ReadingOrder, and in 1,959 pages the ReadingOrder equals the XML region order. [s8]
- Size: the datasheet says "6,38 GB"; the record's files sum to 6,810,134,460 B (6.34 GiB). [s3] [s6]
- Citation block differs from the record: title "OCR-D-LAYOUT_DTA", key "Langhaki_2026", month April vs publication date 2026-03-31. [s1] [s5]
- Zenodo answered HTTP 403 to API download URLs from the DGX; the owner downloaded by hand. [s9]

## Results in this repository
- Reproduced, region level, all 4,412 pages parsed, 4,399 scored, ground-truth boxes as input: r-0223, r-0224 (`method/top-to-bottom-order`); r-0225, r-0226 (`method/xy-cut`); r-0227, r-0228 (`method/column-aware-order`); r-0792, r-0793 (`method/layoutreader`, layout-only port). [s8] [s11]
- r-0229, r-0230 (`method/layoutreader`) are superseded by r-0792, r-0793. [s11]
- Reproduced on the PaddleOCR-VL-matched subset (3,419 pages scored): r-0243, r-0244 (`method/paddleocr-vl`); r-0245, r-0246 (top-to-bottom); r-0247, r-0248 (column-aware). [s11]
- Metrics: `metric/kendall-tau` and `metric/reading-order-edit-distance`; scoring of the PAGE ReadingOrder groups is described in E-B4-03. [s10] [s11]
- Reported: none; the source reports no scores. [s2]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. The owner downloaded batches.tar.gz (md5 checked) to the DGX for E-B4-03 and the archive was deleted after extraction; batches_lines, graphic-region_lines and marginalia_lines were not downloaded. [s9]

## Open questions
- Region class list and instance counts per class: not in the record; needs a parse of batches/ (dataset agent).
- File names in batches/ end in a four-digit number before the page number, from 1592 to 1905 across 305 name stems (from the file listing). If these are print years, 1905 conflicts with "youngest titles ... printed in the early 19th century". Not checked.
- Whether the 963 graphic-region and 568 marginalia pages overlap with the 4,413 DTA pages is not stated.
