---
id: paper/arxiv-2503.16664
type: paper
title: "TextBite: A Historical Czech Document Dataset for Logical Page Segmentation"
aliases: [TextBite, "doi:10.1007/978-3-032-09368-4_8"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2503.16664v1
    where: "s1. arXiv v1 (only version), PDF 17 pages, read in full on 2026-11-28; HTML https://arxiv.org/html/2503.16664 used to check Tables 1-4. Section, table and page are given on each line."
  - url: https://export.arxiv.org/api/query?id_list=2503.16664
    where: "s2. arXiv API entry: id, title, author, published, updated and category fields. Fetched 2026-11-28."
  - url: https://api.crossref.org/works/10.1007/978-3-032-09368-4_8
    where: "s3. Crossref record: fields title, author, container-title, page, published-online, assertion (ConferenceInfo group). Fetched 2026-11-28."
  - url: https://zenodo.org/records/15113923
    where: "s4. Zenodo record page, version 1.0.1: header ('Published March 31, 2025 | Version 1.0.1', banner 'There is a newer version'), Files box (three files, sizes, md5), Rights box ('Creative Commons Attribution 4.0 International'); byte sizes and related identifiers from https://zenodo.org/api/records/15113923. Fetched 2026-11-28."
  - url: https://zenodo.org/api/records/15113923/versions
    where: "s5. Zenodo version list of concept record 15057330: three versions (15057331 v1.0.0, 15113923 v1.0.1, 15746283 v1.0.2), publication dates, licence ids and file sizes. Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/README.md
    where: "s6. README.md at commit a235983 (branch main): lines 28-36 (Download), 38-61 (Dataset structure), 63-69 (Evaluation), 71-89 (Paper). Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/LICENSE
    where: "s7. LICENSE file at commit a235983, lines 1-3 ('MIT License', 'Copyright (c) 2025 DCGM'). Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/tree/a23598355ee67ab91f45814f6a2761fc9ea5501e
    where: "s8. Repository file tree at commit a235983 (folders baselines/, data/, evaluation/; files LICENSE, README.md); repository page sidebar (licence 'MIT license', 23 commits); commit feed https://github.com/DCGM/textbite-dataset/commits/main.atom (latest commit a235983, 2025-06-27). Fetched 2026-11-28."
  - url: https://arxiv.org/abs/2503.16664
    where: "s9. arXiv abstract page: submission history (v1 only) and the 'view license' link, which points to http://arxiv.org/licenses/nonexclusive-distrib/1.0/. Fetched 2026-11-28."
links: [dataset/textbite, metric/pixel-rand-index, method/textbite-gnn, method/textbite-transformer, method/yolov11, metric/map-50, metric/map-50-95, code/dcgm-textbite-dataset, paper/arxiv-2102.11838, paper/arxiv-2409.19672, paper/arxiv-2401.11874]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)

- Authors: Martin Kostelník, Karel Beneš, Michal Hradiš; Faculty of Information Technology, Brno University of Technology (title block, p. 1) [s1]
- arXiv preprint v1, published 2025-03-20, category cs.CV; v1 is the only version on 2026-11-28 [s2] [s9]
- Published version: pp. 124-140 of "Document Analysis and Recognition – ICDAR 2025 Workshops" (Lecture Notes in Computer Science, Springer), online 2025-11-24, DOI 10.1007/978-3-032-09368-4_8; that version was not read, this card is written from arXiv v1 [s3]
- Introduces TextBite: 8,449 page images of historical Czech documents (18th to 20th centuries) with 78,863 annotated segments of "logically and thematically coherent text" (Abstract, p. 1) [s1]
- Proposes to score logical page segmentation as pixel clustering with the Rand index over foreground text pixels, and reports three baselines; best test Rand index 92.5 % (YOLOv11 + graph neural network; Table 4, p. 14) [s1]

## Task(s) addressed

- B4 / B7, logical page segmentation: dividing a page into "smaller, meaningful, semantically coherent units", here on historical printed and handwritten Czech pages (Sec. 1, p. 1; Sec. 3, pp. 4-5) [s1]
- The task is defined "purely as segmentation in the image domain", to avoid dependence on OCR (Abstract, p. 1) [s1]
- Sub-task inside the baselines: text region detection, then relation prediction that merges detected regions into segments (Abstract, p. 1; Sec. 4.1, p. 11) [s1]
- Other uses of the dataset named by the authors, without experiments: reading order prediction, title detection and association, document layout analysis in general (Sec. 3, p. 5) [s1]
- Text recognition is not addressed; OCR output of PERO-OCR is used to build the pixel ground truth and as a text feature of one baseline (Sec. 3.4, p. 9; Sec. 4.2, p. 12) [s1]

## Method

- The paper's main contributions are a dataset (`dataset/textbite`) and an evaluation scheme (`metric/pixel-rand-index`); the methods are baselines (contribution list, Sec. 1, p. 3) [s1]
- Baseline 1, "YOLOv11" (`method/yolov11`, fine-tuned): detects text regions; each detected box is one segment; a box fully enclosed in a larger box is removed (Sec. 4.1, pp. 10-11) [s1]
- Detector training: Ultralytics implementation, batch size 16, learning rate 2e-4, Adam, stopped after 20 epochs without improvement on the validation set (Sec. 4.1, p. 11) [s1]
- Detector selection: three sizes (n, s, m) and five resolutions (640 to 1400) tried; the small variant at resolution 1,200 was selected (Sec. 4.1 and Table 2, p. 11) [s1]
- Stated limit of baseline 1: it treats every predicted region as an independent segment, while a segment may span several columns or several boxes (Sec. 4.1, p. 11) [s1]
- Baseline 2, "GNN" (`method/textbite-gnn`): graph neural network trained as a binary edge classifier on a complete undirected graph of detected regions; edges predicted positive are merged (Sec. 4.2, pp. 11-12; Figure 6, p. 12) [s1]
- Baseline 3, "Transformer" (`method/textbite-transformer`): transformer that predicts one relation per detected box; the relations form chains of regions that are grouped into segments (Sec. 4.3, pp. 12-13) [s1]
- The YOLOv11 detector "serves as the basis for the other methods" (Sec. 4.1, p. 10) [s1]

## Datasets used

- `dataset/textbite` (introduced here): 8,449 pages, 7,346 printed and 1,103 handwritten, 78,863 segments (Sec. 3, p. 5) [s1]
- Official split: development and test; the test subset has 964 pages, 185 of them handwritten (Sec. 3, p. 5) [s1]
- Split used for the baselines: the development portion was divided into a validation set of 1,000 images (200 handwritten) and "the remaining 6,400 images" for training (Sec. 4, p. 10) [s1]
- No other dataset is used for training or evaluation; no pre-training data is named for the detector (Sec. 4, pp. 10-13) [s1]
- PubLayNet, DocLayNet, DocBank, HRDoc, Comp-HRDoc, ROOR, Europeana Newspapers, TexBiG and HBA 1.0 are discussed as related work only (Sec. 2.1, pp. 3-4) [s1]

## Reported results

- All ten rows below are also in `results/inbox/L-000029.csv`; values as printed, in percent [s1]
- Rand index rows: computed over ground-truth foreground pixels (see `metric/pixel-rand-index`); 95 % confidence intervals by bootstrapping (Sec. 3.4, p. 10; Sec. 4, p. 10) [s1]

| Method | Split | Metric | Value | 95 % CI | Location | Source |
| --- | --- | --- | --- | --- | --- | --- |
| YOLOv11 (detector only) | test | Rand index | 83.9 | [82.6, 85.1] | Table 4, p. 14 | [s1] |
| GNN (YOLOv11 + graph neural network) | test | Rand index | 92.5 | [91.6, 93.3] | Table 4, p. 14 | [s1] |
| Transformer (YOLOv11 + transformer) | test | Rand index | 86.9 | [85.9, 88.0] | Table 4, p. 14 | [s1] |
| Transformer, no image backbone | validation | Rand index | 86.5 | [85.4, 87.5] | Table 3, p. 13 | [s1] |
| Transformer, ResNet-18, not frozen | validation | Rand index | 88.3 | [87.3, 89.2] | Table 3, p. 13 | [s1] |
| Transformer, ResNet-18, frozen (chosen as final) | validation | Rand index | 88.5 | [87.5, 89.5] | Table 3, p. 13 | [s1] |
| Transformer, ResNet-50, not frozen | validation | Rand index | 87.5 | [86.5, 88.5] | Table 3, p. 13 | [s1] |
| Transformer, ResNet-50, frozen | validation | Rand index | 88.9 | [88.0, 89.8] | Table 3, p. 13 | [s1] |
| YOLOv11s, resolution 1200 (selected detector) | not stated | mAP50 | 92.0 | none given | Table 2, p. 11 | [s1] |
| YOLOv11s, resolution 1200 (selected detector) | not stated | mAP50-95 | 72.2 | none given | Table 2, p. 11 | [s1] |

- Table 2 in full, mAP50 at resolutions 640 / 800 / 1000 / 1200 / 1400: YOLOv11n 86.4 / 89.1 / 90.7 / 91.3 / 91.5; YOLOv11s 88.0 / 90.0 / 91.2 / 92.0 / "-"; YOLOv11m 90.0 / 91.4 / "-" / "-" / "-" (Table 2, p. 11) [s1]
- Table 2 in full, mAP50-95 at the same resolutions: YOLOv11n 65.4 / 68.2 / 69.9 / 70.9 / 70.8; YOLOv11s 67.9 / 69.9 / 71.4 / 72.2 / "-"; YOLOv11m 70.3 / 71.4 / "-" / "-" / "-" (Table 2, p. 11) [s1]
- Table 2 is captioned "Training results"; it does not name the split the mAP values are computed on, nor which classes are counted (Table 2 and Sec. 4.1, p. 11) [s1]
- The text repeats the GNN interval with three decimals: [91.583, 93.291] (Sec. 4.4, p. 13) [s1]
- The paper states that with 10 % of the considered pixels misassigned the Rand index is "typically around 0.83" (Sec. 3.4, p. 10) [s1]
- No result is reported separately for printed and handwritten pages (Tables 2-4, pp. 11-14) [s1]
- No comparison with a method from another paper is reported (Sec. 4, pp. 10-13) [s1]

## Code and weights

- Repository named by the paper: https://github.com/DCGM/textbite-dataset (Abstract, p. 1; footnote 1, p. 14) [s1]
- Repository licence: MIT License, "Copyright (c) 2025 DCGM" (LICENSE lines 1-3) [s7]
- Repository content at commit a235983 (latest, 2025-06-27): `baselines/` (yolo.py, gnn.py, transformer.py), `evaluation/` (eval_labeling.py, common.py, produce_labeling.py, label_studio_to_json.py, render_predictions.py), `data/` (sample files) [s8]
- Baseline weights: file `models.zip`, 77,268,851 bytes, in Zenodo record 15113923; the record's licence is Creative Commons Attribution 4.0 International [s4]
- The README lists "Baseline Models, 77.3M" with a download link to `models.zip` in Zenodo record 15746283 (lines 32-36) [s6]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000029-2.json` for `code/dcgm-textbite-dataset` [s8]

## Limitations stated by authors

- The paper has no limitations section (Secs. 1-5, pp. 1-14) [s1]
- The pixel annotation "arises from this automatic process and is thus not gold-label in a strict sense" (Sec. 3.4, p. 10) [s1]
- If text-line detection or thresholding omit part of the text, "the result is just a decreased weight of the specific segment" (Sec. 3.4, p. 10) [s1]
- The pure detection baseline cannot represent segments that span several columns or boxes (Sec. 4.1, p. 11) [s1]
- For the transformer, a larger image backbone or freezing its weights "has no effect on the model performance" (Table 3 caption, p. 13) [s1]

## Inconsistencies and open questions (noted by the scout, not judged)

- Page counts: 8,449 total minus 964 test leaves 7,485 development pages (subtraction by the scout); the baselines use 1,000 validation plus "the remaining 6,400" training images, which is 7,400 (Sec. 3, p. 5; Sec. 4, p. 10) [s1]
- The 85-page difference is not explained in the paper (Sec. 4, p. 10) [s1]
- Final transformer: the frozen ResNet-18 model (88.5 on validation) was chosen although the frozen ResNet-50 model has the highest validation value in Table 3 (88.9); the paper says no significant difference can be observed (Sec. 4.3 and Table 3, p. 13) [s1]
- The classification threshold of the GNN and how it was chosen are not stated (Sec. 4.2, pp. 11-12) [s1]
- Which YOLO classes (text, title, page number) the baselines turn into segments is not stated (Sec. 4.1, pp. 10-11) [s1]
- Number of bootstrap resamples is not stated in the paper (Sec. 4, p. 10) [s1]
- Open: whether the train / validation division of the development set used in Sec. 4 is distributed; the README shows only `coco/test.json` and `coco/dev.json` (lines 47-61) [s6]
- Open: differences between arXiv v1 and the Springer chapter; the publisher page could not be opened by this lead (see log) [s3]

## Leads raised

- `leads/inbox/L-000029-1.json`: `download_dataset` for `dataset/textbite` (Zenodo concept record 15057330; versions 15113923 and 15746283) [s5]
- `leads/inbox/L-000029-2.json`: `check_code` for `code/dcgm-textbite-dataset` (official repository, Abstract, p. 1) [s1]
- `leads/inbox/L-000029-3.json`: `chase_refs` for this paper, as a new benchmark (42 references, pp. 14-17) [s1]
- `leads/inbox/L-000029-4.json`: `read_paper` for arXiv:2102.11838, "Page Layout Analysis System for Unconstrained Historic Documents", the PERO layout system whose text lines define the pixel ground truth (reference [14], p. 15; Sec. 3.4, p. 9) [s1]
- `leads/inbox/L-000029-5.json`: `read_paper` for arXiv:2409.19672, "Modeling Layout Reading Order as Ordering Relations for Visually-rich Document Understanding" (ROOR; reference [41], p. 17; Sec. 2.1, p. 3) [s1]
- `leads/inbox/L-000029-6.json`: `read_paper` for arXiv:2401.11874, "Detect-Order-Construct" (Comp-HRDoc; reference [38], p. 17; Sec. 2.1, p. 3) [s1]
- No lead written for DLAFormer (reference [37]) or HRDoc (reference [22]): `leads/inbox/L-000014-2.json` and `leads/inbox/find-2025-14.json` already name them (references, pp. 16-17) [s1]
