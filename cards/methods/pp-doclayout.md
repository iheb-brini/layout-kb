---
id: method/pp-doclayout
type: method
title: PP-DocLayout
aliases: [PP-DocLayout-L, PP-DocLayout-M, PP-DocLayout-S]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2503.17213
    where: "s1. arXiv v1 (only version), PDF 9 pages, read in full; HTML https://arxiv.org/html/2503.17213 used to check tables. Section, table and page are given on each line."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-L
    where: "s2. Model page README: line 2 (license), line 19 (introduction), line 25 (evaluation-set note), line 83 (example output); file inference.yml line 7 (arch), lines 12-14 (target_size), lines 27-50 (label_list). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-M
    where: "s3. Model page README: line 2 (license), line 19 (introduction); file inference.yml line 7 (arch), lines 12-14 (target_size). Fetched 2026-11-28."
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
    where: "s4. Model page README: line 2 (license), line 19 (introduction); file inference.yml line 7 (arch), lines 12-14 (target_size). Fetched 2026-11-28."
  - url: https://github.com/PaddlePaddle/PaddleX/blob/release/3.7/docs/module_usage/tutorials/ocr_modules/layout_detection.en.md
    where: "s5. Layout detection module documentation: lines 80-104 (PP-DocLayout-L/M/S rows: mAP, timings, storage size), line 253 (test dataset), lines 260-270 (test hardware and software). Fetched 2026-11-28."
  - url: https://github.com/PaddlePaddle/PaddleX/blob/release/3.7/LICENSE
    where: "s6. LICENSE file on default branch release/3.7, lines 1-3 ('Apache License, Version 2.0'). Fetched 2026-11-28."
links: [paper/arxiv-2503.17213, dataset/pp-doclayout-dataset, metric/map-50, method/rt-detr, method/pp-picodet, method/doclayout-yolo, paper/arxiv-2410.12628, code/paddlepaddle-paddlex]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A family of three document layout detectors (PP-DocLayout-L, -M, -S) from the PaddlePaddle team at Baidu, each predicting 23 layout region classes on a page image (Abstract and title block, p. 1) [s1]
- PP-DocLayout-L is built on RT-DETR-L with a PP-HGNetV2-B4 backbone; PP-DocLayout-M and -S are built on PicoDet-M and PicoDet-S (Sec. 4.2, p. 4) [s1]
- Introduced in `paper/arxiv-2503.17213`, arXiv v1 dated 21 Mar 2025 (arXiv stamp, p. 1) [s1]
- The model page and repository documentation name PicoDet-L, not PicoDet-M, as the base of PP-DocLayout-M (README line 19) [s3]

## Paradigm

- detection (single-image object detector; DETR-family for L, PicoDet for M and S) (Sec. 4.2, p. 4) [s1]
- Released configs record `arch: DETR` for L and `arch: GFL` for M and S (inference.yml line 7) [s2] [s3] [s4]

## Inputs / outputs

- Input: one document page image; no text, OCR or PDF vector input is used anywhere in the method (Sec. 3, pp. 3-4; Sec. 4.2, p. 4) [s1]
- Input size: not stated in the paper for the detectors (Sec. 4.2, p. 4) [s1]
- Input size in released inference configs: 640x640 for L and M, 480x480 for S, resized without keeping the aspect ratio (`keep_ratio: false`, inference.yml lines 10-15) [s2] [s3] [s4]
- Output: axis-aligned boxes, each with class id, label, score and `coordinate` [x1, y1, x2, y2] (README example output, line 83) [s2]
- Classes (23, ids 0-22 in this order): paragraph_title, image, text, number, abstract, content, figure_title, formula, table, table_title, reference, doc_title, footnote, header, algorithm, footer, seal, chart_title, chart, formula_number, header_image, footer_image, aside_text (Table 5, p. 8) [s1]
- The `label_list` of the released model is the same 23 names in the same order (inference.yml lines 27-50) [s2]
- No reading order, polygons or masks are output (Secs. 3-4, pp. 3-6) [s1]

## Key idea (≤5 lines)

- Backbone distillation for L: PP-HGNetV2-B4 (student) learns to match features of the frozen Vary-ViT-B visual encoder of GOT-OCR2.0 (teacher) through a linear projection and a squared-L2 feature loss (Sec. 3.1, Eq. 1, Figure 2, p. 3) [s1]
- Distillation corpus: 500,000 document samples from five domains, 768x768, 50 epochs, AdamW (Sec. 3.1, p. 3) [s1]
- Semi-supervised training for M and S: pseudo-labels from PP-DocLayout-L on unlabeled images, kept when the score exceeds a per-class threshold that maximises F1 on labelled data; pseudo-labelled and labelled data are trained together (Sec. 3.2, Eqs. 2-4, pp. 3-4) [s1]
- A 23-class label set that separates document title, paragraph title, page number, header, footer, footnote, formula, formula number, chart and seal (Sec. 4.1 and Table 1, p. 4) [s1]
- Detector training: 100 epochs, batch 2 per GPU on 8 GPUs; learning rate 0.0001 constant (L), 0.02 (M) and 0.06 (S) with CosineDecay (Sec. 4.2, p. 4) [s1]

## Reported results

- The six rows below are `results/results.csv` r-0037..r-0042; all are on the authors' own 500-image evaluation set, `dataset/pp-doclayout-dataset`, for which neither the paper nor the model page gives a download location (Sec. 4.1, p. 4; README line 25) [s1] [s2]

| Variant | Condition | mAP@0.5 (%) | Location | Source |
| --- | --- | --- | --- | --- |
| PP-DocLayout-L | with knowledge distillation | 90.4 | Table 2, p. 5 | [s1] |
| PP-DocLayout-M | with semi-supervised learning | 75.2 | Table 2, p. 5 | [s1] |
| PP-DocLayout-S | with semi-supervised learning | 70.9 | Table 2, p. 5 | [s1] |
| PP-DocLayout-L | without knowledge distillation | 89.3 | Table 3, p. 5 | [s1] |
| PP-DocLayout-M | without semi-supervised learning | 73.8 | Table 4, p. 6 | [s1] |
| PP-DocLayout-S | without semi-supervised learning | 66.2 | Table 4, p. 6 | [s1] |

- No result on DocLayNet, PubLayNet or any other public benchmark is reported in the paper (Tables 2-4, pp. 5-6) [s1]
- The model pages repeat 90.4 / 75.2 / 70.9 mAP(0.5) and say the evaluation set is a self-built 500-image set (README lines 21-25) [s2] [s3] [s4]

## Code / weights

- Code: `code/paddlepaddle-paddlex`, https://github.com/PaddlePaddle/PaddleX, named in the Abstract (p. 1) [s1]
- Repository licence: Apache License, Version 2.0 (LICENSE lines 1-3) [s6]
- Weights: https://huggingface.co/PaddlePaddle/PP-DocLayout-L, https://huggingface.co/PaddlePaddle/PP-DocLayout-M, https://huggingface.co/PaddlePaddle/PP-DocLayout-S; licence tag `apache-2.0` on each (README line 2) [s2] [s3] [s4]
- Inference-model archives and training-model `.pdparams` files are also linked per model in the repository documentation (lines 81, 90, 99) [s5]
- Not run by this lead; `check_code` proposed in `leads/inbox/L-000016-1.json`, accepted by curator L-000212 [s1]

## Compute

| Variant | Params (M) | GPU inference (ms) | CPU inference (ms) | Location | Source |
| --- | --- | --- | --- | --- | --- |
| PP-DocLayout-L | 30.94 | 13.39 | 759.76 | Table 2, p. 5 | [s1] |
| PP-DocLayout-M | 5.65 | 12.73 | 59.82 | Table 2, p. 5 | [s1] |
| PP-DocLayout-S | 1.21 | 8.11 | 14.49 | Table 2, p. 5 | [s1] |

- Test hardware in the paper: GPU NVIDIA Tesla T4; CPU Intel Xeon Gold 6271C @ 2.60GHz, "8 threads and FP16 precision" (Table 2 note, p. 5) [s1]
- The paper converts these to about 74.6 FPS (L, GPU), 1.32 FPS (L, CPU), 123 FPS (S, GPU), 69.04 FPS (S, CPU) and 16.72 FPS (M, CPU) (Sec. 4.3, pp. 4-5) [s1]
- Batch size, image set and inference backend settings for the timings are not stated beyond "PaddleX inference engine" (Sec. 1, p. 2; Table 2 note, p. 5) [s1]
- Training cost: PP-DocLayout-L about 26 hours on 8 NVIDIA V100 GPUs for 100 epochs; not stated for M and S (Sec. 4.2, p. 4) [s1]
- Distilled PP-HGNetV2-B4 backbone: 15.6 M parameters (Sec. 3.1, p. 3) [s1]
- GPU memory: not stated (Secs. 3-4, pp. 3-6) [s1]
- The repository documentation lists different timings for the same models: GPU 33.59 / 13.03 / 11.54 ms and CPU 503.01 / 43.39 / 18.53 ms in normal mode for L / M / S, and storage sizes 123.76 / 22.578 / 4.834 MB (lines 80-104) [s5]
- Test environment of the documentation timings: NVIDIA Tesla T4, Intel Xeon Gold 6271C, paddlepaddle 3.0.0, paddlex 3.0.3, TensorRT 8.6.1.6 (lines 260-270) [s5]
