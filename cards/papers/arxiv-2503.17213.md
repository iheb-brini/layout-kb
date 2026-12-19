---
id: paper/arxiv-2503.17213
type: paper
title: "PP-DocLayout: A Unified Document Layout Detection Model to Accelerate Large-Scale Data Construction"
aliases: [PP-DocLayout]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2503.17213
    where: "s1. arXiv v1 (only version), PDF 9 pages, read in full; HTML https://arxiv.org/html/2503.17213 used to check tables. Section, table and page are given on each line."
  - url: https://export.arxiv.org/api/query?id_list=2503.17213
    where: "s2. arXiv API entry: id, title, author, published, updated, category and comment fields. Fetched 2026-11-28."
  - url: https://github.com/PaddlePaddle/PaddleX/blob/release/3.7/LICENSE
    where: "s3. LICENSE file on default branch release/3.7, lines 1-3 ('Apache License, Version 2.0'). Fetched 2026-11-28."
  - url: https://github.com/PaddlePaddle/PaddleX/blob/release/3.7/docs/module_usage/tutorials/ocr_modules/layout_detection.en.md
    where: "s4. Layout detection module documentation: line 66 (23 categories), lines 80-104 (PP-DocLayout-L/M/S rows), line 253 (test dataset). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-L
    where: "s5. Model page README: line 2 (license), line 19 (introduction), line 25 (note on evaluation set); file inference.yml lines 12-14 (target_size) and 27-50 (label_list). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-M
    where: "s6. Model page README: line 2 (license), line 19 (introduction); file inference.yml lines 12-14 (target_size). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
    where: "s7. Model page README: line 2 (license), line 19 (introduction); file inference.yml lines 12-14 (target_size). Fetched 2026-11-28."
links: [method/pp-doclayout, dataset/pp-doclayout-dataset, dataset/doclaynet, dataset/publaynet, metric/map-50, method/rt-detr, method/pp-picodet, method/doclayout-yolo, paper/arxiv-2410.12628, code/paddlepaddle-paddlex]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)

- Authors: Ting Sun, Cheng Cui, Yuning Du, Yi Liu; affiliation printed as "PaddlePaddle Team, Baidu Inc." (title block, p. 1) [s1]
- arXiv preprint, v1 published 2025-03-21, categories cs.CV and cs.AI; no later version and no journal reference in the arXiv entry on 2026-11-28 [s2]
- Presents PP-DocLayout, a family of three layout detectors (L, M, S) that predict 23 layout region classes on document page images (Abstract, p. 1) [s1]
- Reported mAP@0.5: 90.4% (L), 75.2% (M), 70.9% (S), on the authors' own 500-image evaluation set (Table 2, p. 5; Sec. 4.1, p. 4) [s1]
- Training and evaluation data are a dataset collected by the authors (30,000 training images, 500 evaluation images); the paper gives no download location for it (Sec. 4.1, p. 4) [s1]

## Task(s) addressed

- B2 region detection: page-level layout region detection and classification into 23 classes (Abstract, p. 1; Sec. 4.1, p. 4) [s1]
- Stated purpose: fast layout detection to build structured training data for large models from raw documents (Sec. 1, pp. 1-2; Figure 1, p. 2) [s1]
- Not addressed: reading order, table structure, text lines; none of these appears in any section or table (Secs. 1-5, Appendix A) [s1]

## Method

- Card: `method/pp-doclayout` (model family L / M / S) [s1]
- PP-DocLayout-L: RT-DETR-L detector with a PP-HGNetV2-B4 backbone pre-trained by knowledge distillation (Sec. 4.2, p. 4) [s1]
- PP-DocLayout-M and PP-DocLayout-S: PicoDet-M and PicoDet-S detectors respectively (Sec. 4.2, p. 4) [s1]
- Backbone distillation: teacher is the Vary-ViT-B visual encoder of GOT-OCR2.0 (frozen), student is PP-HGNetV2-B4; loss is the squared L2 distance between teacher features and linearly projected student features, averaged over the batch (Sec. 3.1, Eq. 1, Figure 2, p. 3) [s1]
- Distillation data and settings: 500,000 document samples from five domains, 768x768 resolution, 50 epochs, AdamW (beta1 0.9, beta2 0.999); distilled backbone has 15.6 M parameters (Sec. 3.1, p. 3) [s1]
- Semi-supervised learning for M and S: PP-DocLayout-L predicts on unlabeled images; a box becomes a pseudo-label if its score exceeds a per-class threshold chosen to maximise the class F1-score on labelled data (Sec. 3.2, Eqs. 2-4, pp. 3-4) [s1]
- Detector training: L, constant learning rate 0.0001, 100 epochs, batch size 2 per GPU on 8 GPUs, about 26 hours on NVIDIA V100 GPUs (Sec. 4.2, p. 4) [s1]
- Detector training: M and S, 100 epochs, batch size 2 per GPU on 8 GPUs, learning rate 0.02 (M) and 0.06 (S) with CosineDecay schedule (Sec. 4.2, p. 4) [s1]
- The detector input size is not stated in the paper; 768x768 is given only for backbone distillation (Sec. 3.1, p. 3; Sec. 4.2, p. 4) [s1]
- Released inference configs resize to 640x640 for L and M and to 480x480 for S (inference.yml lines 12-14 of each model page) [s5] [s6] [s7]

## Datasets used

- `dataset/pp-doclayout-dataset` (name derived by the scout; the paper gives the dataset no name): 30,000 images for training and 500 images for evaluation (Sec. 4.1, p. 4) [s1]
- Document types: Chinese and English academic papers, magazines, newspapers, research reports, exam papers, handwritten notes, contracts, books (Sec. 4.1, p. 4) [s1]
- Image origin: "Baidu image search and public datasets, including Doclaynet [6] and PublayNet [15]"; the share of each origin and the DocLayNet / PubLayNet splits drawn from are not stated (Sec. 4.1, p. 4) [s1]
- `dataset/doclaynet` and `dataset/publaynet` are used only as image sources for the collected dataset; no result on either benchmark's own test split is reported (Sec. 4.1, p. 4; Tables 2-4, pp. 5-6) [s1]
- Annotation: 23 classes; per-class instance counts for training and validation in Table 5 (Appendix A.1, p. 8) [s1]
- Exact class list (Table 5 names, ids 0-22): paragraph_title, image, text, number, abstract, content, figure_title, formula, table, table_title, reference, doc_title, footnote, header, algorithm, footer, seal, chart_title, chart, formula_number, header_image, footer_image, aside_text (Table 5, p. 8) [s1]
- Same 23 classes as named in Table 1: Document Title, Paragraph Title, Text, Page Number, Abstract, Content, Reference, Footnote, Header, Footer, Algorithm, Formula, Formula Number, Image, Image Caption, Table, Table Caption, Chart, Chart Caption, Seal, Header Image, Footer Image, Aside Text (Table 1, p. 4) [s1]
- Backbone distillation corpus: 500,000 document samples (mathematical formulas, financial documents, scientific literature from arXiv, academic dissertations, tabular data); its source and availability are not stated (Sec. 3.1, p. 3) [s1]
- Unlabeled images for the semi-supervised stage: number and origin not stated (Sec. 3.2, pp. 3-4) [s1]
- Repository documentation describes the test set as "a self-built layout area detection dataset by PaddleOCR, containing 500 common document type images" and gives no link to it (line 253) [s4]
- Model page says the model is "trained on a self-built dataset" and evaluated on "a self built layout area detection data set, including 500 document type images" (README lines 19 and 25) [s5]

## Reported results

- All six rows of the table below are also `results/results.csv` r-0037..r-0042; metric is mAP at IoU threshold 0.5, in percent (Sec. 4.5, p. 5) [s1]
- Evaluation set for every row: the authors' own 500-image evaluation set; no download location is given for it (Sec. 4.1, p. 4; model page README line 25) [s1] [s5]

| Model | Condition | mAP@0.5 (%) | Location | Source |
| --- | --- | --- | --- | --- |
| PP-DocLayout-L | full model (with knowledge distillation) | 90.4 | Table 2, p. 5 | [s1] |
| PP-DocLayout-M | full model (with semi-supervised learning) | 75.2 | Table 2, p. 5 | [s1] |
| PP-DocLayout-S | full model (with semi-supervised learning) | 70.9 | Table 2, p. 5 | [s1] |
| PP-DocLayout-L | without knowledge distillation | 89.3 | Table 3, p. 5 | [s1] |
| PP-DocLayout-M | without semi-supervised learning | 73.8 | Table 4, p. 6 | [s1] |
| PP-DocLayout-S | without semi-supervised learning | 66.2 | Table 4, p. 6 | [s1] |

- Speed and size (not in result rows; see `method/pp-doclayout`, "Compute"): GPU 13.39 / 12.73 / 8.11 ms, CPU 759.76 / 59.82 / 14.49 ms, parameters 30.94 / 5.65 / 1.21 M for L / M / S (Table 2, p. 5) [s1]
- Table 2 does not name the evaluation set; the only evaluation set described in the paper is the 500-image set of Sec. 4.1 (Table 2, p. 5; Sec. 4.1, p. 4) [s1]
- No mAP@[.5:.95], no per-class AP and no result on a public benchmark is reported (Tables 2-4, pp. 5-6) [s1]
- Comparison with DocLayout-YOLO is qualitative only (Figure 3, p. 6); the paper says quantitative metrics "cannot be directly applied" because the label sets differ (Sec. 4.4, p. 5) [s1]
- The DocLayout-YOLO compared here is the one of arXiv:2410.12628, described as based on YOLOv10 with 10 layout categories (reference [14], p. 7; Sec. 2, p. 2) [s1]

## Code and weights

- Code URL given by the paper: https://github.com/PaddlePaddle/PaddleX (Abstract, p. 1) [s1]
- Repository licence: Apache License, Version 2.0 (LICENSE file, branch release/3.7, lines 1-3) [s3]
- Weights, PP-DocLayout-L: https://huggingface.co/PaddlePaddle/PP-DocLayout-L, licence tag `apache-2.0` (README line 2) [s5]
- Weights, PP-DocLayout-M: https://huggingface.co/PaddlePaddle/PP-DocLayout-M, licence tag `apache-2.0` (README line 2) [s6]
- Weights, PP-DocLayout-S: https://huggingface.co/PaddlePaddle/PP-DocLayout-S, licence tag `apache-2.0` (README line 2) [s7]
- The repository documentation also links an inference-model archive and a training-model `.pdparams` file per model (lines 81, 90, 99) [s4]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000016-1.json` for `code/paddlepaddle-paddlex` [s1]
- Dataset release: none found in the paper, the repository documentation or the model pages (Sec. 4.1, p. 4) [s1] [s4] [s5]

## Limitations stated by authors

- The paper has no limitations or future-work section (Secs. 1-5 and Appendix A, pp. 1-9) [s1]
- Only stated restriction: no quantitative comparison with DocLayout-YOLO because of differing label categories (Sec. 4.4, p. 5) [s1]

## Inconsistencies and open questions (noted by the scout, not judged)

- Table 4 prints "70.9 (+3.7)" for PP-DocLayout-S against a baseline of 66.2; the text of Sec. 4.5 says "improvement of 4.7%" for the same two numbers (Table 4 and Sec. 4.5, p. 6) [s1]
- Sec. 3 announces "three key improvement strategies"; the section has two subsections, 3.1 Knowledge Distillation Framework and 3.2 Semi-supervised Learning (Sec. 3, pp. 3-4) [s1]
- Class names differ between Table 1 (e.g. "Page Number", "Image Caption", "Table Caption", "Chart Caption", "Document Title") and Table 5 (e.g. "number", "figure_title", "table_title", "chart_title", "doc_title") (Table 1, p. 4; Table 5, p. 8) [s1]
- The paper bases PP-DocLayout-M on PicoDet-M (Sec. 4.2, p. 4) [s1]; the model page and the repository documentation say "using PicoDet-L" for PP-DocLayout-M (README line 19; documentation line 95) [s6] [s4]
- Sec. 4.4 says the method identifies "both inline and block-level formulas"; the class list has one "formula" class plus "formula number" (Sec. 4.4, p. 5; Table 1, p. 4) [s1]
- Eq. 3 is said to maximise the F-score "on labeled data"; the sentence under it says the F1-score is "computed on the validation set V" (Sec. 3.2, p. 3) [s1]
- Table 2 note says CPU speeds use "8 threads and FP16 precision"; the inference backend is named only as the "PaddleX inference engine" (Table 2 note, p. 5; Sec. 1, p. 2) [s1]
- Repository documentation lists different timings for the same three models (GPU 33.59 / 13.03 / 11.54 ms in normal mode) than Table 2 of the paper (lines 80-104) [s4]
- Open: who annotated the dataset, with what guideline and quality control; the paper says only that images "are annotated with 23 common layout categories" (Sec. 4.1, p. 4) [s1]
- Open: whether evaluation images overlap public benchmark test splits, since DocLayNet and PubLayNet images are in the collected dataset and splits are not stated (Sec. 4.1, p. 4) [s1]

## Leads raised

- `leads/inbox/L-000016-1.json`: `check_code` for `code/paddlepaddle-paddlex` (official repository named in the Abstract, p. 1) [s1]
- `leads/inbox/L-000016-2.json`: `read_paper` for RT-DETR, "DETRs beat YOLOs on real-time object detection", base detector of PP-DocLayout-L (reference [13], p. 7; Sec. 4.2, p. 4) [s1]
- `leads/inbox/L-000016-3.json`: `read_paper` for arXiv:2111.00902, PP-PicoDet, base detector of PP-DocLayout-M and -S (reference [12], p. 7; Sec. 4.2, p. 4) [s1]
- No lead written for "Vision grid transformer for document layout analysis" (VGT), cited as related work: `leads/inbox/L-000013-5.json` already proposes it (reference [1], p. 6; Sec. 2, p. 2) [s1]
- No lead written for DocLayout-YOLO, arXiv:2410.12628, the only method the paper compares against: `leads/inbox/L-000015-1.json` already proposes it (reference [14], p. 7; Table 1, p. 4) [s1]
