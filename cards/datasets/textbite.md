---
id: dataset/textbite
type: dataset
title: TextBite
aliases: ["TextBite dataset", "TextBite: A Historical Czech Document Dataset for Logical Page Segmentation", "doi:10.5281/zenodo.15057330"]
blocks: [B4, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2503.16664v1
    where: "s1. arXiv v1 (only version), PDF 17 pages, read in full on 2026-11-28: Abstract p. 1; Sec. 3 pp. 4-5; Sec. 3.1 pp. 5-7; Sec. 3.2 p. 7; Sec. 3.3 and Figure 4 p. 8; Table 1 p. 9; Sec. 3.4 pp. 8-10; Sec. 4 p. 10. Location given on each line."
  - url: https://zenodo.org/records/15113923
    where: "s2. Zenodo record page, version 1.0.1: header ('Published March 31, 2025 | Version 1.0.1', banner 'There is a newer version'), description, Files box ('12.0 GB' total; three files with sizes and md5), Rights box ('Creative Commons Attribution 4.0 International'). Byte sizes, access_right, DOI, language and related identifiers from https://zenodo.org/api/records/15113923. Fetched 2026-11-28."
  - url: https://zenodo.org/api/records/15113923/versions
    where: "s3. Zenodo version list of concept record 15057330 (concept DOI 10.5281/zenodo.15057330): 15057331 v1.0.0 (2025-03-20), 15113923 v1.0.1 (2025-03-31), 15746283 v1.0.2 (2025-06-26, is_last true); licence id and file list of each. Record 15746283 also read at https://zenodo.org/api/records/15746283. Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/README.md
    where: "s4. README.md at commit a235983 (branch main, 2025-06-27): lines 20-26 (Overview), 28-36 (Download), 38-61 (Dataset structure), 63-69 (Evaluation). Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/evaluation/eval_labeling.py
    where: "s5. evaluation/eval_labeling.py at commit a235983: lines 22-32 (score_bites_segmentation), 35-43 (bootstrap), 49-77 (main). Fetched 2026-11-28, read only, not run."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/evaluation/produce_labeling.py
    where: "s6. evaluation/produce_labeling.py at commit a235983: line 19 (--overlap-threshold), lines 118-126 (get_thresholded_mask), lines 82-115 (OverlapFilter), line 159 (prune_classes), line 206 (final mask). Fetched 2026-11-28, read only, not run."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/LICENSE
    where: "s7. LICENSE file at commit a235983, lines 1-3 ('MIT License'). Fetched 2026-11-28."
links: [paper/arxiv-2503.16664, metric/pixel-rand-index, method/textbite-gnn, method/textbite-transformer, method/yolov11, code/dcgm-textbite-dataset]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A dataset of scanned historical Czech documents "spanning the 18th to 20th centuries", built for logical page segmentation; introduced in `paper/arxiv-2503.16664` (Abstract, p. 1) [s1]
- 8,449 manually annotated pages, 7,346 printed and 1,103 handwritten, holding 78,863 segments (Sec. 3, p. 5) [s1]
- A logical segment is a unit of "logically and thematically coherent text"; it is annotated as a set of axis-aligned bounding boxes linked by directed relations (Abstract, p. 1; Sec. 3, p. 5) [s1]
- Published on Zenodo under Creative Commons Attribution 4.0 International, with open access (record 15113923, Rights box) [s2]
- Comes with an evaluation script that scores a segmentation by the Rand index over foreground text pixels (`metric/pixel-rand-index`) (README lines 63-69) [s4]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Scanned historical Czech documents: book pages, dictionaries, newspapers, periodicals and "other printed materials", plus handwritten documents, "primarily records from schools and public organizations" (Sec. 3, pp. 4-5) | [s1] |
| Period | "18th to 20th centuries" (Abstract, p. 1); the paper gives no year range and no per-period counts | [s1] |
| Language | Czech only by selection; "occasional traces" of other languages, German the most frequent, French occasionally (Sec. 3.1, p. 5); Zenodo language field `ces` | [s1] [s2] |
| Pages, total | 8,449: 7,346 printed, 1,103 handwritten (Sec. 3, p. 5) | [s1] |
| Pages (train/val/test) | Official split is development / test. Test: 964 pages, 185 handwritten (Sec. 3, p. 5). Development: count not printed; 8,449 - 964 = 7,485 by subtraction (scout). No official train / validation split is described | [s1] |
| Pages, split used by the paper's baselines | Development divided into validation 1,000 images (200 handwritten) and "the remaining 6,400" for training (Sec. 4, p. 10); 6,400 + 1,000 = 7,400, see Known issues | [s1] |
| Segments | 78,863 in total (Sec. 3, p. 5); per-split counts not given | [s1] |
| Classes (exact list) | Three bounding-box categories: "text region", "title", "page number" (Sec. 3.2, p. 7); Table 1 prints them as "Title", "Text", "Page number" (p. 9). The category names inside the COCO files were not checked (nothing downloaded) | [s1] |
| Instances per class | Title: 46,140 printed, 2,648 handwritten. Text: 76,469 printed, 3,989 handwritten. Page number: 5,248 printed, 965 handwritten (Table 1, p. 9) | [s1] |
| Relations | Directed links between bounding boxes of the same segment, "representing reading order"; stored under a new top-level COCO key `relations`, each entry with a source and a target box (Sec. 3, p. 5). Total number of relations not given | [s1] |
| Annotation format | "Extended COCO format": standard COCO boxes plus the top-level key `relations` (Sec. 3, p. 5). Files `coco/test.json` and `coco/dev.json` (README lines 47-61) | [s1] [s4] |
| Other files per page | JPG image "in their original resolution"; PAGE-XML with a polygon per text line, transcription and confidences; ALTO with polygons of individual words; the PAGE-XML and ALTO are OCR output of PERO-OCR, not manual transcription (Sec. 3, p. 5; README lines 40-45) | [s1] [s4] |
| Folder layout | `coco/`, `images/`, `pagexml/`, `alto/` (README lines 47-61) | [s4] |
| Image size | Not given as numbers; Figure 4(b) plots width and height on axes from 0 to 6000 px (Figure 4, p. 8) | [s1] |
| Licence | Creative Commons Attribution 4.0 International (Zenodo licence id `cc-by-4.0`; the Rights box of record 15113923 links to https://creativecommons.org/licenses/by/4.0/legalcode); the same id is on all three versions | [s2] [s3] |
| Licence of the code repository | MIT License (applies to the repository; the README sends readers to Zenodo for the data) | [s7] [s4] |
| Access | direct: Zenodo `access_right: open`, no form or login shown on the record page | [s2] |
| Download URL(s) and size | https://zenodo.org/records/15113923 (v1.0.1, DOI 10.5281/zenodo.15113923), total 11,996,327,160 bytes, shown as "12.0 GB": `textbite-dataset.zip` 11,700,711,172 bytes (md5 55d31e5ea4a239fd4ae2ed93db0d0f2d), `textbite-test-labels.zip` 218,347,137 bytes (md5 66d1953fa385e2b2d1994c77d5fa151e), `models.zip` 77,268,851 bytes (md5 1db7273cde93395123498d6f58e30a58) | [s2] |
| Newer version | https://zenodo.org/records/15746283 (v1.0.2, 2025-06-26, latest): `textbite-dataset.zip` 11,699,948,641 bytes (md5 883ffea9f869c21644b95db4820c340d); the other two files have the same size and md5 as in v1.0.1 | [s3] |
| Official metric + eval script | Rand index over ground-truth foreground pixels, averaged over pages, with a bootstrap 95 % confidence interval (Sec. 3.4, pp. 8-10); script `evaluation/eval_labeling.py --ref-dir <.npy labels> --hyp-dir <.json predictions>` in https://github.com/DCGM/textbite-dataset (README lines 63-69) | [s1] [s4] [s5] |

## How a logical segment is annotated

- Each page has two annotation types: bounding boxes and relations (Sec. 3.2, p. 7) [s1]
- A bounding box encloses "a single-column text region" and has one of three categories: text region, title, page number (Sec. 3.2, p. 7) [s1]
- Relations link bounding boxes into one coherent segment and form "an implicit reading order"; the paper calls the result an "intra-segment reading order" (Sec. 3, p. 5; Sec. 3.2, p. 7) [s1]
- No order between different segments is described (Sec. 3 and 3.2, pp. 5-7) [s1]
- A title is connected to its text block, unless the title box is fully enclosed in another region, as with named paragraphs in dictionaries and newspapers; an enclosed title "has no effect on the evaluation" (Sec. 3.2, p. 7; Figure 3, p. 7) [s1]
- Page numbers were annotated later as an additional sub-task, have no relations, and are excluded from the logical segmentation evaluation (Sec. 3.2, p. 7) [s1]
- Page metadata is not annotated: headers, footers, publication date, newspaper name, edition (Sec. 3.2, p. 7; Figure 1 caption, p. 2) [s1]
- Tool and people: Label Studio; "more than ten people" (university students, librarians, researchers), with written instructions and initial training (Sec. 3.2, p. 7) [s1]
- Checking: researchers manually checked and corrected the test portion; students reviewed the development portion (Sec. 3.2, p. 7) [s1]
- No inter-annotator agreement figure is reported (Sec. 3.2, p. 7) [s1]

## How the pages were chosen

- Source: collections digitised by "several Czech libraries"; the libraries are not named in the paper (Sec. 3.1, p. 5) [s1]
- About 4,000 pages of various document types and periods were selected by hand from a single library; about 1,000 newspaper title pages were then selected and filtered by annotators; the remaining printed pages were sampled at random from several libraries and filtered (Sec. 3.1, p. 5) [s1]
- Excluded: pages that were "damaged, rotated, overly blurry, or otherwise unsuitable for segmentation" (Sec. 3.1, pp. 5-7) [s1]
- How the handwritten pages were sampled is not described (Sec. 3.1, pp. 5-7) [s1]

## Official evaluation

- Ground-truth pixel labels are built automatically: the mask of each annotated segment is intersected with the text lines detected by PERO-OCR, then with an adaptive threshold of the image estimated on a 301x301 pixel patch (Sec. 3.4, pp. 9-10; Figure 5, p. 9) [s1]
- The Rand index is computed over the pixels of that ground-truth segmentation only; background pixels are ignored, so extra predicted segments on unannotated areas (page numbers, page-level titles) do not lower the score (Sec. 3.4, p. 10) [s1]
- A ground-truth pixel that the system leaves unlabelled is "treated as assigned to an extra cluster", which lowers the score (Sec. 3.4, p. 10) [s1]
- Uncertainty: 95 % confidence intervals by bootstrapping (Sec. 4, p. 10); the script draws 1,000 resamples of the per-page scores (lines 35-43 and 74) [s1] [s5]
- Prediction format expected by the script: one JSON file per page holding a list of segments, each segment a list of polygons (README line 69) [s4]
- Reference format expected by the script: one `.npy` label array per page (README line 68; script lines 49-56) [s4] [s5]
- The Zenodo record lists a file `textbite-test-labels.zip` (218,347,137 bytes); its content was not opened by this lead [s2]
- Reported baseline scores on the test portion: YOLOv11 83.9, GNN 92.5, Transformer 86.9 (Rand index, %; Table 4, p. 14); rows r-0179 to r-0181 in `results/results.csv` [s1]

## Known issues (label noise, overlaps, leakage)

- Split arithmetic: 7,485 development pages by subtraction against 7,400 (6,400 training + 1,000 validation) used by the baselines; the paper does not explain the 85-page difference (Sec. 3, p. 5; Sec. 4, p. 10) [s1]
- The train / validation division used in the paper is not listed among the released files; the README shows `coco/test.json` and `coco/dev.json` only (lines 47-61) [s4]
- Two versions with different data archives: record 15113923 (v1.0.1) is not the latest; in v1.0.2 `textbite-dataset.zip` has another md5 and is 762,531 bytes smaller; the record states no change note [s2] [s3]
- The paper (March 2025) predates v1.0.2 (2025-06-26); which archive version its results correspond to is not stated on the record [s1] [s3]
- In v1.0.0 (record 15057331) `models.zip` is 448 bytes [s3]
- README download table: the row "TextBite Dataset, 11.7G" links to `models.zip`, the same URL as the "Baseline Models" row (lines 34 and 36) [s4]
- The pixel ground truth is derived automatically (OCR text lines and thresholding) and is "not gold-label in a strict sense" (Sec. 3.4, p. 10) [s1]
- The labelling script removes the classes "note", "image", "image-desc" and "page-number" before building masks (line 159); the classes "note", "image" and "image-desc" are not mentioned in the paper, and whether they occur in the released COCO files was not checked [s6]
- Overlapping boxes: title boxes can lie inside text boxes (Sec. 3.2, p. 7); the labelling script links a box to another one when more than 0.75 of its area is covered (lines 19 and 82-115) [s1] [s6]
- Reading order is annotated inside segments only (Sec. 3, p. 5) [s1]
- Damaged, rotated and overly blurry pages were filtered out, so they are absent by construction (Sec. 3.1, pp. 5-7) [s1]
- Rights of the scans: the paper says the libraries make most documents "publicly accessible for personal and research use" (Sec. 3.1, p. 5); the Zenodo record states CC BY 4.0 for the dataset; neither source says how the two relate [s1] [s2]
- The test labels are published as a file of the record, so the test set is not a hidden benchmark [s2]

## Local copy (dataset agent fills)

- None. Nothing was downloaded by this lead; `download_dataset` proposed in `leads/inbox/L-000029-1.json` [s2]
- Curator note (L-000415, 2026-12-19): that proposal is queued as L-000272 (open); no dataset agent has filled this section yet [s2]
