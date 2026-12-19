---
id: method/pp-doclayoutv2
type: method
title: PP-DocLayoutV2
aliases: ["PP-DocLayoutV2 (layout stage of PaddleOCR-VL)"]
blocks: [B6, B2, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2510.14528v4            # s1
    where: "Sec. 2.1 and 2.1.1 Layout Analysis, Figure 2 and Figure 3, pp. 4-6"
  - url: https://arxiv.org/abs/2510.14528v4            # s2
    where: "Sec. 2.2.1 Layout Analysis (training recipe), p. 7"
  - url: https://arxiv.org/abs/2510.14528v4            # s3
    where: "Sec. 4.1, Table 2 p. 11 and Table 3 p. 12 (Reading Order Edit columns)"
  - url: https://arxiv.org/abs/2510.14528v4            # s4
    where: "Sec. 4.3, p. 17 (pipeline threads); Appendix D.2-D.3 Figures A9-A13 pp. 37-41; Appendix E.1 Figures A30-A31 pp. 59-60"
  - url: https://arxiv.org/abs/2510.14528v4            # s5
    where: "Full text of v4 PDF, pp. 1-71: text search for 'mAP', 'DocLayNet', 'D4LA', 'M6Doc', 'PubLayNet', 'DocStructBench', 'parameters' (2026-11-28)"
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayoutV2  # s6
    where: "Model card metadata (license: apache-2.0); README.md lines 17-60; file inference.yml lines 9-15 (Preprocess) and 27-52 (label_list); API file tree (sizes); read 2026-11-28; re-checked 2026-12-19 at revision b73668227b14316a38f8b345d6b474e4f1f0b84d"
  - url: https://github.com/PaddlePaddle/PaddleOCR     # s7
    where: "Repository page; GitHub API repos/PaddlePaddle/PaddleOCR field license (Apache-2.0); read 2026-11-28"
links:
  - paper/arxiv-2510.14528
  - method/paddleocr-vl
  - method/rt-detr
  - method/relation-detr
  - method/pp-doclayout
  - method/layoutreader
  - dataset/omnidocbench-v1-5
  - dataset/omnidocbench-v1-0
  - metric/reading-order-edit-distance
  - code/paddlepaddle-paddleocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The layout analysis model introduced in the PaddleOCR-VL report: it localises and classifies layout elements and predicts their reading order. [s1]
- Two networks connected in sequence: an RT-DETR-based detector, then a pointer network with six transformer layers that orders the detected elements. [s1]
- It is stage 1 of the PaddleOCR-VL parser: the VLM stage recognises the content of the regions it predicts, and a post-processing module aggregates the outputs of both stages. [s1]
- The paper gives no standalone layout accuracy for it (no mAP, no layout benchmark). [s5]

## Paradigm
- detection (RT-DETR, a DETR-family detector) plus a pairwise-relation head for reading order; not generative. [s1]

## Inputs / outputs
- Input: a page image (the paper describes an image detector only; text tokens or PDF vector data as input are not mentioned). [s1]
- Output: bounding boxes with class labels, and a reading-order index for each kept box. [s1]
- Input size is not stated in the paper; the released inference config resizes to 800 x 800 with `keep_ratio: false`. [s6]
- Class list is not stated in the paper; the released inference config lists 25 labels: abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text, vision_footnote. [s6]

## Key idea (≤5 lines)
- Keep layout out of the VLM: a small vision model does detection, classification and ordering, which the authors say avoids the latency, instability and hallucination of long autoregressive layout output. [s1]
- Ordering input: detections kept by per-class thresholds, embedded with absolute 2D positional encodings plus class label embeddings; encoder attention carries a geometric bias taken from Relation-DETR. [s1]
- Ordering head: linear projections to query and key vectors, bilinear similarity, giving an N x N matrix of pairwise "which comes first" logits. [s1]
- Decoding: a deterministic "win-accumulation" step turns the pairwise matrix into one topologically consistent order (Figure 3: sigmoid, complete the matrix, sum, argsort). [s1]
- Training in two steps: detector first (initialised from PP-DocLayout_Plus-L, 100 epochs, self-built set of over 20,000 samples); then detector frozen and the pointer network trained with Generalized Cross Entropy loss, constant learning rate 2e-4, AdamW, 200 epochs. [s2]

## Reported results
- No layout detection result is reported: the paper contains no mAP value and does not mention DocLayNet, D4LA, M6Doc, PubLayNet or DocStructBench. [s5]
- Reading order is measured only through the whole parser: Reading Order Edit 0.043 on OmniDocBench v1.5 (Table 2), and 0.045 (EN) / 0.063 (ZH) on OmniDocBench v1.0 (Table 3). [s3]
- Those rows are r-0002, r-0006 and r-0007 in `results/results.csv` under `method/paddleocr-vl`, because they are end-to-end scores of the two-stage pipeline, not of this model alone. [s3]
- Claim without numbers: "higher performance with fewer parameters" than LayoutReader. [s1]
- Qualitative evidence only: layout detection examples (Figures A9-A11), reading order examples (Figures A12-A13), comparison images against MinerU2.5 and dots.ocr (Figures A30-A31). [s4]

## Code / weights
- Code: `code/paddlepaddle-paddleocr` (https://github.com/PaddlePaddle/PaddleOCR), licence Apache-2.0 as stated by the repository; not run by this lead. [s7]
- Weights: https://huggingface.co/PaddlePaddle/PP-DocLayoutV2 , model card `license: apache-2.0`, not gated; Paddle inference format (`inference.pdiparams`, `inference.json`, `inference.yml`). [s6]
- The model card describes the model in the same words as the paper and names `LayoutDetection(model_name="PP-DocLayoutV2")` in the `paddleocr` package as the entry point. [s6]

## Compute
- Parameter count: not stated in the paper; it says only that the vision model "contains significantly fewer parameters" than end-to-end VLM approaches. [s1] [s5]
- Released weight file `inference.pdiparams`: 212,170,944 bytes (Hugging Face file tree). [s6]
- GPU memory and speed of the layout stage alone: not reported; the paper times only the whole pipeline, in which layout model processing runs in its own thread between data loading and VLM inference. [s4]

## Open questions
- Detector variant and backbone (the paper says "RT-DETR-based" and names PP-DocLayout_Plus-L as initial weights, nothing more). [s2]
- Content, class taxonomy, sources and availability of the layout training set of over 20,000 samples. [s2]
- Training data and label source for reading order; the paper says only that pre-annotated data are mixed in. [s2]
- Whether the 25 labels of the released config are the classes used in the paper's experiments; the paper does not list classes. [s5] [s6]
- The "pointer network" is cited to reference [18], which is the Relation-DETR paper; no separate pointer-network reference is given. [s1]
