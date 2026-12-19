---
id: dataset/horae-lsv2
type: dataset
title: "HORAE-LSv2. Layout Segmentation Dataset for Medieval Books of Hours (Version 2)"
aliases: ["HORAE_LSv2", "HORAE-LSv2", "HORAE_LS v2", "doi:10.5281/zenodo.16919911"]
blocks: [B7]
status: found
scope: in
sources:
  - url: https://zenodo.org/api/records/16919911
    where: "s1. Zenodo API JSON of record 16919911, fetched 2026-12-19: metadata.title, publication_date 2025-08-21, version 2.0, license.id cc-by-4.0, resource_type dataset, creators (5), related_identifiers (isContinuedBy 10.5281/zenodo.17279364, isSupplementedBy 10.5281/zenodo.17279775), conceptrecid 16919910, doi, files[] (key, size, md5 checksum)"
  - url: https://zenodo.org/records/16919911/files/README.md
    where: "s2. README.md of the record (17,640 bytes, md5 066c951402b61dd5027e63c15d73179a, equal to the md5 listed by the API), fetched 2026-12-19; line numbers given on each claim"
  - url: https://zenodo.org/records/16919911
    where: "s3. Record description (metadata.description in the API JSON), fetched 2026-12-19: sections 'Dataset Overview', 'Annotation Types', 'Known Limitations', 'Version History', 'Citation', 'Notes / Integration with Modern Workflows'"
  - url: https://zenodo.org/api/records/16919911/versions
    where: "s4. Version list of concept record 16919910, fetched 2026-12-19: one hit, 16919911, version 2.0, 2025-08-21, cc-by-4.0"
  - url: experiments/E-B7-03/README.md
    where: "s5. Section 'Data / HORAE-LSv2', lines 79-91 (zip listings and conversion by experiment E-B7-03 on 2026-11-28: page matching, boxes after conversion, missing split files, labels.zip ontology); line 7 (licence gate)"
  - url: experiments/E-B7-03/splits/horae-lsv2.json
    where: "s6. Keys 'method', 'seed', 'counts' (train 378, val 55, test 109, groups 320), 'subsets' (n10, n50); written by experiments/E-B7-03/make_splits.py lines 11-14"
  - url: runs/20261128-experimenter-doclayout-yolo-horae-lsv2-zeroshot/notes.md
    where: "s7. Line 3 (test split, 109 pages), lines 6-11 (scorer and views), lines 17-18 (owner downloaded the zips by hand, md5 checked; 47 pages with size mismatch, 46 scaled)"
  - url: runs/20261128-experimenter-doclayout-yolo-horae-lsv2-zeroshot/view_stats.json
    where: "s8. 'images' 109, 'gt_boxes' 4366; views.mapped.gt_boxes 1505 with classes text, rubrication, miniature, initial, decoration"
  - url: results/results.csv
    where: "s9. Rows with dataset = dataset/horae-lsv2, grep 2026-12-19: r-0285, r-0286, r-0289..r-0302, r-0309, r-0310, r-0313, r-0314, r-0317, r-0318, r-1385, r-1386 (24 rows, all kind = reproduced, experiment E-B7-03)"
  - url: cards/papers/arxiv-2506.20326.md
    where: "s10. Section 'Datasets used', table column HORAE and subsection 'HORAE' (8 classes, the paper's own 90%/10% split); result rows r-0104, r-0105 in results/results.csv use dataset/horae"
links: [paper/arxiv-2012.00351, paper/arxiv-2506.20326, dataset/horae, method/doclayout-yolo, method/aryn-deformable-detr, method/docling-heron, method/paddleocr-vl, method/paddleocr-vl-1-5, metric/coco-map, metric/coco-ap50]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A corrected republication of the HORAE_LS layout dataset of medieval books of hours (first published on GitHub in 2019), deposited on Zenodo as a dataset record. [s1] [s2]
- Annotations cover the whole page: page zones, text zones, text lines, rubrics, miniatures, initials and decoration, as polygons in a CSV file. [s2]
- What v2 changes (README lines 27-35): images downloaded as JPEG instead of IIIF links, annotations corrected, coordinates updated for resized images, format moved from PAGE-XML to CSV. [s2]
- The primary source is the Zenodo record and its README; no paper describing v2 is published. The README names "Bernard & Stutzmann (2025)" as "(submitted)". [s3]
- The original 2019 version is described in Boillet et al., HIP'19, DOI 10.1145/3352631.3352633 (README lines 324-337); that paper has its own open lead (L-000327, `paper/arxiv-2012.00351`). [s2]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Record | Zenodo 16919911, DOI 10.5281/zenodo.16919911, version 2.0, published 2025-08-21; concept record 16919910, which has this one version | [s1] [s4] |
| Creators | Stutzmann, Dominique; Bernard Leterme, Lise; Boillet, Mélodie; Bonhomme, Marie-Laurence; Kermorvant, Christopher | [s1] |
| Domain / document types | Medieval and early modern books of hours, manuscripts and printed books (README line 5), 13th-16th centuries (description, 'Dataset Overview') | [s2] [s3] |
| Sources of images | IIIF libraries: BnF Gallica about 200, French municipal libraries via BVMM/Arca about 250, international institutions about 100 (README lines 269-275) | [s2] |
| Pages | 555 images (README line 11) from 334 manuscripts and printed books (line 12); line 5 of the same README says 557 images from 335 sources | [s2] |
| Pages (train/val/test) | The README lists `metadata/train.csv`, `val.csv`, `test.csv` (lines 43-48), but the record's `metadata.zip` contains no split file (E-B7-03 listing, line 90). No official split is usable | [s2] [s5] |
| Classes (exact list) | 7 element types (`type_arkindex`): single_page 852, text 896, text_line 13,879, rubrication 1,224, miniature 159, initial 3,542, decoration 2,412; total 22,964 (README lines 57-67) | [s2] |
| Sub-classes (`class_name`) | single_page: calendar 52; text: border_text 57; text_line: calendar 88; rubrication: blue 1, gold 1, red 190; initial: simple_initial 600, decorated_initial 2,917, historiated_initial 25; decoration: line_filler 1,260, ornament 2, music_notation 9, decorated_border 980, illustrated_border 161 (README lines 59-65) | [s2] |
| Annotation format | CSV `HORAE_LSv2_elements.csv`, one row per element, polygon as `[[x,y],...]` in absolute pixels (README lines 95-110); YOLO labels as a secondary format, 545 files (lines 42, 118-125) | [s2] |
| Annotation process | 2019: Transkribus, rectangles except text lines (polygons); text lines detected with the CITlab tool, then corrected; 3 annotators, checked by a 4th (README lines 137-143) | [s2] |
| Licence | Annotations: Creative Commons Attribution 4.0 International, https://creativecommons.org/licenses/by/4.0/ (record licence id `cc-by-4.0`; README lines 348-350). Images: "retain their original institutional licenses"; users "should verify specific image rights via provided IIIF URLs" (README line 352) | [s1] [s2] |
| Access | Direct: open Zenodo record, no form or login | [s1] |
| Download URL(s) and size | https://zenodo.org/records/16919911: `images.zip` 1,528,196,957 B (md5 9a6b73e3282040b45a12c17b922f9404), `metadata.zip` 3,892,857 B (md5 a4de7cc226b8aeda32f35b297499dde5), `extras.zip` 2,258,980 B (md5 8c88a32c19a30ba86958997766d1ffc8), `labels.zip` 464,808 B (md5 0ce2ed685f87c249c77ce2966f839900), `README.md` 17,640 B | [s1] |
| Official metric + eval script | None stated in the record or the README | [s2] [s3] |
| Related records | Continued by HORAE_Minit, 10.5281/zenodo.17279364 (14,225 images, decoration only; README lines 166-176); supplemented by "HORAE Detection Models", 10.5281/zenodo.17279775 | [s1] [s2] |

## Known issues (label noise, overlaps, leakage)

- Author-stated (README lines 288-294): the ontology changed during annotation, so not all elements are annotated the same way; text lines may contain errors; polygons vary in how tightly they fit; line fillers and ornaments are not always distinct; the calendar class is applied inconsistently. [s2]
- Author-stated (README lines 281-286): 10 images had their coordinates adjusted for IIIF size changes; IRHT images are capped at 8000 px; the PAGE-XML to CSV migration "may have introduced minor inconsistencies". [s2]
- Inconsistent counts in the source: README line 5 says 557 images and 335 sources, while lines 11-12 and the record description say 555 and 334. [s2] [s3]
- Inconsistent year in the source: the record description dates version 2.0 to 2024 and cites `stutzmann2024horae_lsv2`; the README (lines 27, 311) and the publication date say 2025. [s3] [s2] [s1]
- The record description says "The dataset includes train/validation/test splits", but the files contain no split (see Facts). [s3] [s5]
- Measured by E-B7-03 (2026-11-28): 546 page names in the CSV, 542 of which match an image; 4 CSV names have no image and 13 images have no annotation. [s5]
- Measured by E-B7-03: after conversion to COCO, 542 pages and 22,711 boxes, with 18 degenerate polygons dropped and 19 boxes clipped. [s5]
- The YOLO `labels.zip` uses a different 14-class ontology from the CSV, including "transfert" and "marginal medallion" (E-B7-03 listing of `labels.txt`). [s5]
- Measured by E-B7-03: 47 of the 542 pages have a JPEG whose size differs from the CSV page size. 46 of them are uniform downscales and their boxes were scaled to fit. [s7]
- No page-level licence list was checked: the image rights depend on each holding library. [s2]

## Splits used in this knowledge base (ours, not official)

- E-B7-03 split, grouped by manuscript (file-name prefix), seed 0: train 378, val 55, test 109 pages, from 320 manuscript groups; training subsets n10 and n50 in three draws. [s6]
- On the test split there are 4,366 GT boxes over all 7 classes. The "mapped view" used for zero-shot scoring keeps 1,505 boxes in 5 classes: text, rubrication, miniature, initial, decoration. [s8]
- Class mapping from model labels to HORAE classes is our own table (`mapping_horae-lsv2.json`); scorer is pycocotools COCOeval bbox through `experiments/E-B2-02/eval_coco.py`. [s7]

## Reported results

- The record and README report no benchmark numbers. [s2] [s3]
- Note: `paper/arxiv-2506.20326` reports results on "HORAE" (8 decoration classes, its own 90/10 split, `dataset/horae`); those rows are not on this dataset id. [s10]

## Reproduced results (E-B7-03, test split, mapped view)

- Zero-shot, DocLayNet-trained: Aryn Deformable DETR r-0285 (mAP), r-0286 (AP50); DocLayout-YOLO r-0309, r-0310; Docling heron r-0313, r-0314. [s9]
- Zero-shot, PaddleOCR-VL: v1 r-0317, r-0318; v1.5 layout stage r-1385, r-1386. [s9]
- DocLayout-YOLO fine-tuned from the DocLayNet checkpoint: all 378 pages r-0289, r-0290; n10 draws d0-d2 r-0291..r-0296; n50 draws d0-d2 r-0297..r-0302. [s9]
- All 24 rows are kind `reproduced`, metric/coco-map or metric/coco-ap50, unit pct; values and conditions are in results/results.csv. [s9]

## Local copy (dataset agent fills)

- Not filled by a dataset agent. E-B7-03 downloaded and converted the record on the DGX (zips copied in by the owner, md5 checked); converted COCO and stats are at `$DATA_ROOT/horae-lsv2/coco/` on that machine. [s7] [s5]
