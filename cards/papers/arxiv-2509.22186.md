---
id: paper/arxiv-2509.22186
type: paper
title: "MinerU2.5: A Decoupled Vision-Language Model for Efficient High-Resolution Document Parsing"
aliases: [MinerU2.5, "MinerU2.5 technical report"]
blocks: [B6, B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2509.22186v2
    where: "s1 — abstract page: title, author list, submission history (v1 26 Sep 2025, v2 29 Sep 2025), comment field"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s2 — p. 1 (affiliations, code and model links); Sec. 1, pp. 4-5; Sec. 2.1-2.3, pp. 5-6; Sec. 3.1-3.2 and Fig. 2, pp. 6-8"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s3 — Sec. 3.3 (training recipe), Table 1 p. 9, Table 2 p. 10, pp. 8-10"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s4 — Sec. 3.4 (deployment), Table 3, pp. 10-11"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s5 — Sec. 4.1 (data engine) and Fig. 3, pp. 11-13; Sec. 4.2.2-4.2.3, Fig. 5-6, pp. 15-17; Sec. 4.3 and Fig. 7, pp. 17-18"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s6 — Sec. 4.2.1 (layout analysis), pp. 13-15; Table 4, p. 14; Fig. 4, p. 15"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s7 — Sec. 5.1, 5.1.1, 5.1.2, pp. 20-22; Table 5 and Table 6, p. 19; Tables 7-8, p. 20"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s8 — Sec. 5.2.1 (layout analysis evaluation), pp. 22-23; Table 9, p. 22"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s9 — Appendix B.1 'Layout Detection' (numbered 8.1 in the arXiv HTML), p. 56; Appendix A figures 19-20, pp. 42-43"
  - url: https://github.com/opendatalab/MinerU/blob/master/LICENSE.md
    where: "s10 — whole file 'MinerU Open Source License' (read 2026-11-28 through api.github.com/repos/opendatalab/MinerU/license); repository metadata from api.github.com/repos/opendatalab/MinerU"
  - url: https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B
    where: "s11 — model card front matter (license, language, library_name), sections 'Introduction' and 'Quick Start'; model metadata from huggingface.co/api/models/opendatalab/MinerU2.5-2509-1.2B (read 2026-11-28)"
  - url: https://github.com/opendatalab/mineru-vl-utils
    where: "s12 — repository metadata and LICENSE.md (read 2026-11-28 through api.github.com/repos/opendatalab/mineru-vl-utils and /license)"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s13 — Contents, p. 2; Sec. 5.2.2-5.2.3 and Tables 10-11, pp. 23-24; Sec. 6 Conclusion, p. 25"
links:
  - method/mineru2-5
  - metric/pageiou
  - dataset/omnidocbench
  - dataset/d4la
  - dataset/doclaynet
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - metric/teds
  - method/mineru2-vlm
  - method/doclayout-yolo
  - method/pp-structurev3
  - method/layoutlmv3
  - concept/otsl
  - code/opendatalab-mineru
  - code/opendatalab-mineru-vl-utils
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)

- MinerU2.5 is a 1.2B-parameter document-parsing vision-language model; 61 authors, affiliations Shanghai Artificial Intelligence Laboratory, Peking University, Shanghai Jiao Tong University; arXiv v1 2025-09-26, v2 2025-09-29, comment "Technical Report". [s1] [s2]
- One model is used in two passes: Stage I layout analysis on the page resized to 1036 x 1036 px, then Stage II recognition of crops cut from the original image at native resolution. [s2]
- The layout pass outputs, per element, position, class, rotation and reading order in a single inference. [s6] [s9]
- Layout quality is reported only with a new page-level metric, PageIoU, zero-shot on OmniDocBench, D4LA and DocLayNet; the paper reports no COCO mAP (mAP is mentioned once, as the metric PageIoU is meant to replace). [s6] [s8]
- End to end, the paper reports Overall 90.67 on OmniDocBench (1,355 pages). [s7]

## Task(s) addressed

- B6, layout stage of a VLM parser: page-level layout detection by a generative VLM, and how the recognition stage consumes the detected regions. [s2]
- B4, reading order: predicted inside the layout pass instead of by a downstream module; evaluated with the Read Order Edit column of OmniDocBench. [s6] [s7]
- B5, tables (noted only): the layout pass gives table box and rotation, the crop is rotated to canonical orientation, the model emits OTSL, and OTSL is converted to HTML. [s5]
- Out of scope, noted only: text recognition, formula recognition (Atomic Decomposition and Recombination, which also starts from a layout pass that labels formulas as atomic or compound), and the OCR benchmarks Ocean-OCR and olmOCR-bench. [s5] [s7]

## Method

- Method card: `method/mineru2-5`. [s2]
- Architecture: Qwen2-VL-style model with a 0.5B Qwen2-Instruct language model, a 675M NaViT vision encoder initialised from Qwen2-VL with 2D-RoPE, and a patch merger that applies pixel-unshuffle to adjacent 2 x 2 vision tokens and contains a two-layer MLP. [s2] [s3]
- Stage I (layout): the input page is resized to a fixed 1036 x 1036 thumbnail; the paper says a fixed size gives more stable box localisation than a native-aspect-ratio thumbnail. [s2]
- Stage II (recognition): the detected regions are cropped from the original image and fed at native resolution, upper bound 2048 x 28 x 28 pixels. [s2]
- Layout prompt is "Layout Detection:"; each element is emitted as `<|box_start|>x1 y1 x2 y2<|box_end|><|ref_start|>class<|ref_end|><|rotate_up|>`, with rotation one of up, down, left, right, and elements "output in sequence". [s3] [s9]
- Label set (Table 4, MinerU2.5 column): text, title, phonetic, image_caption, image_footnote, table_caption, table_footnote, code, code_caption, algorithm, reference, list, image, table, equation, equation_block, header, footer, aside_text, page_number, page_footnote. [s6]
- Stage I output also steers decoding in Stage II: frequency_penalty and presence_penalty are set per detected layout type (higher for text paragraphs, lower for tables). [s4]
- Training: Stage 0 modality alignment (558K image-caption, 665K VQA samples), Stage 1 pre-training (6.9M samples per epoch, of which 2.3M layout, 2 epochs), Stage 2 fine-tuning (630K samples per epoch, of which 43K layout, 3 epochs). [s3]
- Augmentations are applied in Stages 1 and 2, but spatial transformations (scaling, grid distortion, rotation) are not applied to layout samples. [s3]
- Data engine: pre-training labels come from the MinerU2-pipeline and are refined by expert models; hard cases for fine-tuning are mined with IMIC (several stochastic inference runs per page, low pairwise PageIoU flags a hard layout case) and then corrected by human annotators. [s5]

## Datasets used

- Training data is in-house: a "large-scale internal document pool comprising publicly available web data and commercially procured documents", curated for layout, document-type, element and Chinese/English balance. [s5]
- Stage 1 uses "a large-scale mixture of model-labeled data and public datasets"; the public datasets are not named. [s3]
- `dataset/omnidocbench`: all 1,355 pages of "the latest version" (200 DPI notes and newspapers, 374 added pages, hybrid matching); used for end-to-end parsing (Tables 5-6), speed (Table 3) and layout (Table 9). [s4] [s7] [s8]
- `dataset/d4la`: test set, zero-shot; the paper describes it as 11,092 images, 27 categories, 8,868 train and 2,224 test. [s8]
- `dataset/doclaynet`: validation set, zero-shot; the paper describes it as 80,863 pages, 7 document types, 11 categories. [s8]
- Noted only (out of scope or table-only): Ocean-OCR bench, olmOCR-bench, PubTabNet, FinTabNet, CC-OCR, OCRBench v2, an in-house table benchmark of about 500 tables, UniMER-Test, LaTeX-80MM and in-house formula sets. [s7] [s13]

## Reported results

All rows are for MinerU2.5 (1.2B) and are written to `results/inbox/L-000013.csv`. Baseline rows were not copied. [s7] [s8]

| Dataset | Split | Metric | Value | Location | Source |
| --- | --- | --- | --- | --- | --- |
| OmniDocBench | 1,355 pages | Overall (higher is better) | 90.67 | Table 5, p. 19 | [s7] |
| OmniDocBench | 1,355 pages | Read Order Edit (lower is better) | 0.044 | Table 5, p. 19 | [s7] |
| OmniDocBench | layout annotations | Full Page Precision@PageIoU | 95.8 | Table 9, p. 22 | [s8] |
| OmniDocBench | layout annotations | Full Page Recall@PageIoU | 97.0 | Table 9, p. 22 | [s8] |
| OmniDocBench | layout annotations | Full Page F1-score@PageIoU | 95.9 | Table 9, p. 22 | [s8] |
| D4LA | test | Full Page Precision@PageIoU | 90.4 | Table 9, p. 22 | [s8] |
| D4LA | test | Full Page Recall@PageIoU | 92.5 | Table 9, p. 22 | [s8] |
| D4LA | test | Full Page F1-score@PageIoU | 90.2 | Table 9, p. 22 | [s8] |
| DocLayNet | validation | Full Page Precision@PageIoU | 92.8 | Table 9, p. 22 | [s8] |
| DocLayNet | validation | Full Page Recall@PageIoU | 97.7 | Table 9, p. 22 | [s8] |
| DocLayNet | validation | Full Page F1-score@PageIoU | 94.6 | Table 9, p. 22 | [s8] |

- Conditions for Table 9: no dataset-specific training for any model, all labels mapped to five broad categories (Textual, Image, Table, Equation, Page Margins), and the "Full Page" score ignores category labels. [s8]
- Overall is defined as ((1 - TextEdit) x 100 + TableTEDS + FormulaCDM) / 3. [s7]
- Table 9 also has per-category P/R/F1 for the five categories; Table 5 also has TextEdit, FormulaCDM, TableTEDS and TableTEDS-S; Tables 6-8, 10 and 11 hold text, table and formula results. None of these were recorded as rows (lead limit of 12 layout rows; text and formula are out of scope). [s7] [s8] [s13]

## Code and weights

- Code: https://github.com/opendatalab/MinerU, named on the title page and in the arXiv comment field. [s1] [s2]
- Code licence as stated in the repository's LICENSE.md ("MinerU Open Source License"): Apache License 2.0 plus additional terms: a separate commercial licence is required above 100 million monthly active users or USD 20 million total monthly revenue, and online services built on MinerU must state that MinerU is used. GitHub's API reports the licence as "Other" (NOASSERTION). [s10]
- Weights: https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B, named on the title page; model card front matter states `license: agpl-3.0`; the repository is not gated; safetensors metadata reports 1,156,026,624 parameters (BF16). [s2] [s11]
- The model card points to the client package https://github.com/opendatalab/mineru-vl-utils (`MinerUClient.two_step_extract`) for inference with the `transformers`, `vllm-engine` and `vllm-async-engine` backends; GitHub reports its licence as Apache License 2.0. [s11] [s12]
- The code repository licence (Apache 2.0 with additional terms) and the weights licence (AGPL-3.0) differ; both are recorded as stated on their own pages on 2026-11-28. [s10] [s11]
- No code card written by this lead; `check_code` leads proposed (see Leads raised). [s10]

## Limitations stated by authors

- The paper has no limitations or future-work section: the contents list Sections 1-6 and two appendices (qualitative examples, prompt details). [s13]
- Stated in the results text: on PubTabNet MinerU2.5 is second in TEDS and third in TEDS-S, and on CC-OCR tables it is third after Gemini-2.5 Pro and Qwen2.5-VL-72B. [s13]
- Stated in the results text: the layout model leads F1-score@PageIoU for "the majority of" element types, not all. [s8]

## Leads raised

- `leads/inbox/L-000013-1.json`: check_code `code/opendatalab-mineru`. [s10]
- `leads/inbox/L-000013-2.json`: check_code `code/opendatalab-mineru-vl-utils`. [s12]
- `leads/inbox/L-000013-3.json`: read_paper `paper/arxiv-2409.18839` (MinerU, ref. [46]). [s2]
- `leads/inbox/L-000013-4.json`: read_paper `paper/arxiv-2410.12628` (DocLayout-YOLO, ref. [59], layout baseline in Table 9). [s8]
- `leads/inbox/L-000013-5.json`: read_paper `paper/arxiv-2308.14978` (Vision Grid Transformer, ref. [9], cited for D4LA). [s8]
- `leads/inbox/L-000013-6.json`: read_paper `paper/arxiv-2305.03393` (OTSL, ref. [25]). [s5]
- `leads/inbox/L-000013-7.json`: read_paper `paper/arxiv-2108.11591` (LayoutReader, ref. [50]). [s2]

## Open questions

- How Precision@PageIoU, Recall@PageIoU and F1-score@PageIoU are computed from PageIoU is not defined (no formula, threshold or aggregation rule in Sec. 4.2.1 or 5.2.1). [s6] [s8]
- In Table 9 several MinerU2.5 cells have F1 above both P and R (OmniDocBench Table: P 96.0, R 98.1, F1 98.4; D4LA Equation: P 46.0, R 100.0, F1 91.0), so F1 is not the harmonic mean of the printed P and R; the paper does not explain the aggregation. [s8]
- The mapping from each dataset's labels (and each model's labels) to the five broad categories is not given. [s8]
- The OmniDocBench version number is not named; it is described only as "the latest version" with 1,355 pages. [s7]
- Sec. 4.2.1 says figures are sub-categorised into image, chart and chemical_structure, but Table 4 lists only `image` in the Image row for MinerU2.5. [s6]
- The range of the "relative coordinates" is not stated; the prompt example uses integers from 100 to 700. [s3] [s9]
- How reading order is encoded is not stated beyond "predicts ... Reading Order" and "each element will be output in sequence"; the output example has no order token. [s6] [s9]
- The 1036 x 1036 thumbnail size is said to come from "systematic analysis", but no ablation is shown. [s2]
- No evaluation code for PageIoU is cited in the paper. [s6] [s8]
- The paper gives DocLayNet "7 document types"; not checked here against the DocLayNet paper (lead L-000009). [s8]
