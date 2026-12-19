---
id: method/pp-doclayoutv3
type: method
title: PP-DocLayoutV3
aliases: ["PP-DocLayout-V3", "PPDocLayoutV3"]
blocks: [B6, B2, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2601.21957v2            # s1
    where: "Title page p. 1 (Source Code link); Sec. 1 Introduction (first bullet), p. 3"
  - url: https://arxiv.org/abs/2601.21957v2            # s2
    where: "Sec. 2.1.1 PP-DocLayoutV3, Figure 3, Eq. (1)-(2), pp. 5-6"
  - url: https://arxiv.org/abs/2601.21957v2            # s3
    where: "Sec. 2.2.1 Layout Analysis (training), p. 7"
  - url: https://arxiv.org/abs/2601.21957v2            # s4
    where: "Sec. 3.1 Layout Analysis (dataset), p. 9"
  - url: https://arxiv.org/abs/2601.21957v2            # s5
    where: "Full text of v2 PDF, pp. 1-46, read 2026-12-19 (no mAP, no layout benchmark, no parameter count for the layout model)"
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3   # s6
    where: "HF API (sha 241f8bdfc77a7c7bee915a5057aaee58c235a8d3): cardData.license apache-2.0, gated false, inference.pdiparams 130,806,572 bytes; file inference.yml lines 1-6 (arch DETR), 12-15 (Resize 800 x 800, keep_ratio false), 27-52 (label_list); read 2026-12-19"
  - url: https://arxiv.org/abs/2603.10910               # s7
    where: "GLM-OCR report v2: Abstract p. 1; Sec. 1 p. 3 ('The layout stage is powered by PP-DocLayout-V3 [7]'); reference [7] p. 15 = arXiv 2601.21957"
  - url: results/results.csv                            # s8
    where: "s8: rows r-1381..r-1388 and r-1929..r-1931 (method = method/paddleocr-vl-1-5, kind reproduced, conditions 'layout stage only', PP-DocLayoutV3@241f8bdf), read 2026-12-19"
links:
  - paper/arxiv-2601.21957
  - method/paddleocr-vl-1-5
  - method/pp-doclayoutv2
  - method/pp-doclayout
  - method/rt-detr
  - method/glm-ocr
  - metric/reading-order-edit-distance
  - code/paddlepaddle-paddleocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The layout analysis model of PaddleOCR-VL-1.5: element detection, instance segmentation, classification and reading order in one model. [s1] [s2]
- Successor of PP-DocLayoutV2 (`method/pp-doclayoutv2`), which used a detector plus a separate pointer network. [s2]
- Also used as the layout stage of GLM-OCR (`method/glm-ocr`). [s7]
- The report gives no standalone layout accuracy for it (no mAP, no layout benchmark). [s5]

## Paradigm
- detection (RT-DETR, a DETR-family detector) with a mask head and a pairwise reading-order head; not generative. [s2]

## Inputs / outputs
- Input: a page image. [s2]
- Output per element: class label, box coordinates, pixel mask, and a position in the reading order; the report calls the region output "multi-point bounding boxes" (e.g. quadrilaterals or polygons). [s1] [s2]
- Released inference config: arch DETR, resize to 800 x 800 with `keep_ratio: false`. [s6]
- Released label list, 25 labels: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text, vision_footnote. [s6]
- The report lists the same 25 categories in its own wording for the training data. [s4]

## Key idea (≤5 lines)
- Built on RT-DETR; Figure 3 shows a PP-HGNetV2 backbone, transformer encoder/decoder, and parallel class, box, mask and order heads. [s2]
- Order head: refined decoder queries q are projected (W_q, W_k); S_ij = (f(q_i,q_j) - f(q_j,q_i)) / sqrt(d_h) with f(q_i,q_j) = (W_q q_i)^T (W_k q_j), so S is anti-symmetric and S_ij > 0 means i precedes j. [s2]
- Decoding ("voting-based ranking"): V_j = sum over i != j of sigmoid(S_ij); elements are sorted by ascending V_j. [s2]
- Trained end to end (detection, segmentation and order together), unlike the two-step training of PP-DocLayoutV2. [s3]
- Training: initialised from PP-DocLayout_plus-L; over 38k manually annotated samples; distortion-aware augmentation; AdamW, weight decay 0.0001, constant LR 2e-4, 150 epochs, batch size 32. [s3]

## Reported results
- None in the report as a standalone model; it is evaluated only inside the PaddleOCR-VL-1.5 pipeline (see `method/paddleocr-vl-1-5`). [s5]
- Our reproduced layout-only rows with this model (r-1381 to r-1388, r-1929 to r-1931) are filed under `method/paddleocr-vl-1-5`. [s8]

## Code / weights
- Weights: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3, licence apache-2.0 (model card metadata), not gated, `inference.pdiparams` 130,806,572 bytes. [s6]
- Code: `code/paddlepaddle-paddleocr` (repository named on the report title page). [s1]

## Compute
- Parameter count, speed and memory are not given in the report. [s5]
