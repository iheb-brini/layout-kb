---
id: method/dots-ocr
type: method
title: dots.ocr
aliases: ["dots.ocr", DotsOCR, "rednote-hilab/dots.ocr"]
blocks: [B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2512.02498v4            # s1
    where: "Sec. 3 (opening) and Sec. 3.1 Unified Task Formulation, Eq. (1), p. 3"
  - url: https://arxiv.org/abs/2512.02498v4            # s2
    where: "Sec. 3.2 Model Architecture for Unified Parsing, pp. 3-4; Figure 2, p. 4"
  - url: https://arxiv.org/abs/2512.02498v4            # s3
    where: "Sec. 3.3 Data Engine for Unified Multilingual Parsing, pp. 4-5"
  - url: https://arxiv.org/abs/2512.02498v4            # s4
    where: "Sec. 4.1 Experimental Setting, p. 5"
  - url: https://arxiv.org/abs/2512.02498v4            # s5
    where: "Sec. 4.2, p. 5; Table 1 and Table 2, p. 6"
  - url: https://arxiv.org/abs/2512.02498v4            # s6
    where: "Sec. 5.1, pp. 6-7; Table 3, p. 7; Supplementary Sec. 9, Figures 3-8, pp. 13-17"
  - url: https://arxiv.org/abs/2512.02498v4            # s7
    where: "Sec. 5.2 and 5.3, pp. 7-8; Table 4 and Table 5, p. 8"
  - url: https://arxiv.org/abs/2512.02498v4            # s8
    where: "Supplementary Sec. 8 Layout Detection Metric, Algorithm 1, pp. 12-13"
  - url: https://huggingface.co/dots-studio/dots.ocr    # s9
    where: "Model page README.md: front matter (license: mit), 'Usage with transformers' prompt, 'Benchmark Results' 2 'Layout Detection' table and notes, '3. Document Parse', 'Limitation & Future Work'; read 2026-11-28"
  - url: https://github.com/studio-dots-ai/dots.ocr     # s10
    where: "LICENSE (MIT License); dots_ocr/utils/prompts.py lines 1-29 and dots_ocr/utils/consts.py lines 1-3 at commit 36d7248; README.md 'News'; read 2026-11-28"
links:
  - paper/arxiv-2512.02498
  - dataset/omnidocbench
  - dataset/xdocparse
  - dataset/dots-ocr-bench
  - metric/dots-ocr-layout-f1
  - metric/omnidocbench-overall-edit
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/layout-f1-iou-50-95
  - code/studio-dots-ai-dots-ocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A single vision-language model for document parsing, from hi lab, Xiaohongshu Inc, introduced in arXiv 2512.02498. [s1]
- One forward (autoregressive) pass over a page image yields layout boxes, block categories, block text and reading order together; there is no separate layout detector or ordering model. [s1]
- Vision encoder of 1.2B parameters plus language decoder of 1.7B parameters. [s2]

## Paradigm
- generative/VLM: layout is produced as generated text (grounding output), not by a detection head. [s1]

## Inputs / outputs
- Input: one document page image; the vision encoder takes native-resolution inputs of up to 11 million pixels. [s2]
- The released code sets MIN_PIXELS=3136, MAX_PIXELS=11289600 and IMAGE_FACTOR=28. [s10]
- Output: a structured sequence S = [(B_1, c_1, t_1), ..., (B_K, c_K, t_K)], one tuple per semantic block. [s1]
- Boxes: axis-aligned rectangles B_k = (x1, y1, x2, y2); no polygons. [s1]
- Classes: c_k is a block category; the paper gives examples only ("title, header, table, figure"). [s1]
- Classes in the released prompt (11): Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title. [s9]
- Text: t_k is plain text for unstructured blocks; for tables the paper says LaTeX. [s1]
- Text formats in the released prompt: Formula as LaTeX, Table as HTML, all other categories as Markdown, Picture with no text field. [s9]
- Reading order: implicit; the tuples are generated "in an order that aligns with human reading progression", so the position of a block in the sequence is its reading-order rank. [s1]
- The released prompt states the same constraint: "All layout elements must be sorted according to human reading order", with the whole output as one JSON object. [s9]
- No confidence score per box: the paper notes autoregressive models do not natively produce confidence scores. [s6]
- Prompt modes in the release: `prompt_layout_all_en` (boxes, categories and text), `prompt_layout_only_en` (boxes and categories, no text), `prompt_ocr` (text only, without Page-header and Page-footer), `prompt_grounding_ocr` (text inside a given box). [s9]
- The release writes three files per page: a JSON with boxes, categories and text; a Markdown file built by concatenating the cell texts (a second version drops page headers and footers); an image with the boxes drawn. [s9]

## Key idea (≤5 lines)
- Train detection, recognition and reading order jointly as one generation task so each task regularises the others, instead of chaining separate stages. [s1]
- Vision encoder trained from scratch for documents; decoder initialised from the Qwen2.5-1.5B base model (chosen over a model already specialised for conversation), with tied word embeddings. [s2]
- A three-stage data engine supplies the training data: multilingual synthesis by teacher-student distillation (Qwen2.5-VL-72B teacher, Qwen2.5-VL-7B student), auto-labelling of a stratified sample of internal PDFs, then human-in-the-loop correction of over 15,000 samples. [s3]
- Ablation finding on layout: replacing the ground-truth reading order of the training targets by a random order lowers Detection F1 from 0.827 (horizontal sort) to 0.738; dropping recognition targets gives 0.832 against 0.822 for the unified model. [s6]
- Qualitative ablation finding: without recognition targets the model splits tables and diagrams into many small boxes; without reading-order supervision it merged four separate tables into one box in the example shown. [s6]

## Reported results
- Rows r-0055 to r-0066 of `results/results.csv` (paper Tables 1, 2 and 5, and the model page). [s5] [s7] [s9]
- OmniDocBench end-to-end, Table 1: OverallEdit 0.125 (EN) / 0.160 (ZH); Reading Order Edit 0.040 (EN) / 0.067 (ZH); TableTEDS 88.6 (EN) / 89.0 (ZH). [s5]
- OmniDocBench layout Detection F1 (paper's metric `metric/dots-ocr-layout-f1`), Table 5, full model: 0.849. [s7]
- XDocParse end-to-end, Table 2: Overall Edit 0.177; Reading Order Edit 0.152; Table TEDS 79.20. [s5]
- Model page, dots.ocr-bench "Layout Detection" table, Overall F1@IoU=.50:.05:.95: 0.831 with the "parse all" prompt and 0.845 with the "detection only" prompt. [s9]
- No COCO mAP is reported for this method; the paper states mAP is ill-suited to autoregressive models. [s6]

## Code / weights
- Code: https://github.com/studio-dots-ai/dots.ocr (the paper prints https://github.com/rednote-hilab/dots.ocr, which redirects there); licence stated on the repository: MIT License. [s10]
- Weights: https://huggingface.co/dots-studio/dots.ocr; licence stated on the model page: `license: mit`, with an additional "dots.ocr LICENSE AGREEMENT" file in the model repository. [s9]
- The repository README now documents the successor dots.mocr; its news entry dated 2026.03.19 says dots.ocr-1.5 was rebranded as dots.mocr. [s10]
- Code card not written yet; see proposed lead `leads/inbox/L-000018-1.json` for `code/studio-dots-ai-dots-ocr`. [s10]

## Compute
- Parameters: vision encoder 1.2B, language decoder 1.7B. [s2]
- Fine-tuning: about 300k samples, AdamW, peak learning rate 5e-5, cosine decay; initialised from an OCR-specialised base model. [s4]
- Pre-training corpus size: "millions of raw PDFs", no exact count given. [s3]
- GPU memory, training hardware and inference speed: not stated in the paper. [s4]
- Model page: "not yet optimized for high-throughput processing of large PDF volumes"; recommends a PDF rendering DPI of 200 and images under 11289600 pixels. [s9]

## Open questions
- Full category set used in training is not listed in the paper; the 11 names above come from the released prompt. [s1] [s9]
- Coordinate frame of the output boxes is not stated in the paper. [s1]
- Table markup: LaTeX in the paper, HTML in the released prompt. [s1] [s9]
- IoU threshold and category mode behind the Detection F1 values in Tables 3-5 are not fixed in the text. [s8]
