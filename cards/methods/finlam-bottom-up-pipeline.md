---
id: method/finlam-bottom-up-pipeline
type: method
title: Bottom-up newspaper pipeline (YOLO26 + LSD + LayoutReader + title-driven cut)
aliases: ["Pipeline (bottom-up)", "bottom-up pipeline", "sequential pipeline"]
blocks: [B7, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2607.15082v1
    where: "s1: PDF v1, 17 pages; section, table, figure and page given on each line (abstract page: https://arxiv.org/abs/2607.15082v1)"
links:
  - paper/arxiv-2607.15082
  - method/tiramisu
  - method/yolo26
  - method/layoutreader
  - concept/lsd-line-segment-detector
  - dataset/finlam-la-liberte
  - metric/map-50
  - metric/coco-map
  - metric/article-separation-f1
  - metric/count-jaccard-index
  - metric/reading-order-bleu
  - paper/arxiv-2108.11591
  - paper/arxiv-2509.25164
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The modular baseline system of `paper/arxiv-2607.15082` for scanned-newspaper structure: block detection, reading order, then article and section segmentation, in sequence (Sec. 4, p. 6; Fig. 2, p. 6). [s1]
- The paper gives it no proper name: it is "Pipeline (bottom-up)" in Tables 1-4 (p. 14-16); the slug of this card was chosen by the scout from the dataset name. [s1]
- It is the system the paper reports as better on block detection, article F1 and block reading order, and faster, than the end-to-end model Tiramisu (Tables 1-4, p. 14-16). [s1]
- The French national library plans to "implement this bottom-up pipeline and test it" on its newspaper collection ("over 8 million documents") by the end of 2026 (Sec. 8, p. 16). [s1]

## Paradigm
- detection (YOLO26) + rule-based line segment detection (LSD) + sequence model for ordering (LayoutReader) + rule-based grouping (Sec. 4.1-4.3, p. 7). [s1]

## Inputs / outputs
- Input: page image (Fig. 2, p. 6). [s1]
- Stage 1 output: block boxes with class and confidence from YOLO26, plus vertical and horizontal separators from OpenCV's Line Segment Detection (Sec. 4.1-4.2, p. 7; Fig. 2 caption, p. 6). [s1]
- Stage 2 input: block box coordinates normalised to 0-1000, the predicted class as an integer, and the LSD separators; LayoutReader "does not see the page images" (Sec. 4.2, p. 7; Sec. 6.1, p. 12). [s1]
- Stage 2 output: the reading sequence of the blocks over the page (Sec. 4.2, p. 7). [s1]
- Stage 3 output: blocks grouped into articles and sections following the hierarchy of Sec. 3 (Sec. 4.3, p. 7). [s1]
- No text input is described for any stage: YOLO26 takes the image, LayoutReader takes boxes, classes and separators, the cut takes ordered zones (Sec. 4.1-4.3, p. 7; Sec. 6.1, p. 12). [s1]
- No text-line detection stage: LSD is used for separator rules ("column and section boundaries"), not for text lines (Sec. 4.2, p. 7). [s1]

## Key idea (≤5 lines)
- Reuse open-source components per stage instead of one model: "leverages existing robust components while maintaining flexibility and interpretability" (Abstract, p. 1). [s1]
- Reading order is solved first, over the whole page; articles are then cut out of the ordered sequence: the "hierarchy updater" walks the zones in predicted order and opens a new article at each ARTICLE-TITLE zone or group of zones, and a new section at each SECTION-TITLE (Sec. 4.3, p. 7). [s1]
- Article boundaries therefore depend on two upstream predictions: the title classes from YOLO26 and the order from LayoutReader (Sec. 4.3, p. 7). [s1]
- Separator information is added because "preliminary experiments showed it improves reading order quality"; no number is given for this (Sec. 4.2, p. 7). [s1]

## Stage settings stated in the paper
- YOLO26: images resized to 1024 pixels, batch size 8, 250 epochs with early stopping (patience 100), best epoch 116 after 15 hours of training, data augmentation on (Sec. 4.1, p. 7). [s1]
- YOLO26 training ignores zones of type ADVERTISEMENT and FREEAD "so that YOLO can focus on article content" (Sec. 4.1, p. 7). [s1]
- YOLO26 inference: zones with confidence below 0.2 are discarded; overlapping blocks are removed with NMS (Sec. 4.1, p. 7). [s1]
- LayoutReader: fine-tuned from the Hugging Face checkpoint `hantian/layoutreader`, 30 epochs, batch size 8, learning rate 5e-5; input zones are shuffled during training (Sec. 4.2 and footnote 5, p. 7). [s1]
- LayoutReader inference: zones are pre-sorted left-to-right and top-to-bottom before the model is applied (Sec. 4.2, p. 7). [s1]
- Training data for both: the training split of `dataset/finlam-la-liberte` (1,350 issues, 7,957 pages) (Sec. 6.1, p. 12). [s1]
- Not stated: YOLO26 model size, how separators are encoded as LayoutReader input, the NMS threshold, training hardware (Sec. 4.1-4.2, p. 7). [s1]

## Reported results
Rows r-0108 to r-0113 of `results/results.csv` (merged from `results/inbox/L-000023.csv`; method `method/finlam-bottom-up-pipeline`, dataset `dataset/finlam-la-liberte`, split unstated). [s1]

| Metric | Value (%) | Where | Source |
| --- | --- | --- | --- |
| mAP@50 (blocks) | 72.27 | Table 1, p. 14 | [s1] |
| mAP@50-95 (blocks) | 59.08 | Table 1, p. 14 | [s1] |
| AS@0.5 F1 (articles) | 80.39 | Table 2, p. 15 | [s1] |
| AS@0.5 mIOU (articles), not in results.csv | 88.82 | Table 2, p. 15 | [s1] |
| Jaccard_article | 86.19 | Table 2, p. 15 | [s1] |
| Jaccard_section, not in results.csv | 74.26 | Table 2, p. 15 | [s1] |
| BLEU_block | 87.20 | Table 3, p. 15 | [s1] |
| BLEU_article | 97.08 | Table 3, p. 15 | [s1] |

- No stage-wise ablation is reported (e.g. reading order on ground-truth blocks, or with and without LSD separators) (Tables 1-4, p. 14-16). [s1]

## Code / weights
- No repository and no checkpoint for the pipeline are given in the paper; the released items are the dataset, the evaluation framework and the Tiramisu training code ("Reproducibility", p. 16). [s1]
- Components named: YOLO26 (reference [16], p. 17), LayoutReader checkpoint `hantian/layoutreader` (footnote 5, p. 7), OpenCV LSD (reference [4], p. 17). [s1]

## Compute
- Inference time per image: 0.83 s on GPU (A100), 1.66 s on CPU (i5-12450H) (Table 4, p. 16). [s1]
- YOLO26 training: 15 hours to the best epoch (116); hardware not stated (Sec. 4.1, p. 7). [s1]
- Parameter counts and GPU memory are not stated (Sec. 4, p. 6-7; Table 4, p. 16). [s1]
- Deployment cost noted by the authors: "a dependency chain consisting of three models" (Sec. 7.2, p. 16), written as "four stages" in the conclusion (Sec. 8, p. 16). [s1]
