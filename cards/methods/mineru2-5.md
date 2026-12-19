---
id: method/mineru2-5
type: method
title: MinerU2.5
aliases: ["MinerU 2.5", "MinerU2.5-2509-1.2B", "MinerU2.5 layout stage"]
blocks: [B6, B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s1 — Sec. 3.1-3.2 and Fig. 2, pp. 6-8; Sec. 1, pp. 4-5; Sec. 2.3 'Multi-Stage Approaches', p. 6"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s2 — Sec. 3.3 (training recipe), Table 1 p. 9, Table 2 p. 10, pp. 8-10"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s3 — Sec. 3.4 (deployment), Table 3, pp. 10-11"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s4 — Sec. 4.2.1 (layout analysis), pp. 13-15; Table 4, p. 14"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s5 — Sec. 4.1, pp. 11-13; Sec. 4.2.2-4.2.3 and Fig. 5-6, pp. 15-17; Sec. 4.3 and Fig. 7, pp. 17-18"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s6 — Sec. 5.1 and Table 5, pp. 19-22; Sec. 5.2.1 and Table 9, pp. 22-23"
  - url: https://arxiv.org/pdf/2509.22186v2
    where: "s7 — Appendix B.1-B.4 'Prompt Details' (numbered 8.1-8.4 in the arXiv HTML), pp. 56-57"
  - url: https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B
    where: "s8 — model card front matter and 'Quick Start'; model metadata from huggingface.co/api/models/opendatalab/MinerU2.5-2509-1.2B (read 2026-11-28)"
  - url: https://github.com/opendatalab/MinerU/blob/master/LICENSE.md
    where: "s9 — whole file 'MinerU Open Source License' (read 2026-11-28)"
links:
  - paper/arxiv-2509.22186
  - metric/pageiou
  - dataset/omnidocbench
  - dataset/d4la
  - dataset/doclaynet
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - concept/otsl
  - code/opendatalab-mineru
  - code/opendatalab-mineru-vl-utils
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A 1.2B-parameter vision-language model for document parsing, introduced in `paper/arxiv-2509.22186`. [s1]
- The same model is prompted twice: once on a downsampled page for layout analysis (Stage I), then on native-resolution crops of the detected regions for text, formula and table recognition (Stage II). [s1]
- The layout pass returns box, class, rotation and reading order for every element in one generation. [s4] [s7]
- The paper positions it against end-to-end native-resolution parsers ("an enormous number of visual tokens with O(N^2) complexity", Sec. 3.1 p. 8; also Sec. 2.3 p. 6) and against multi-stage systems that need several models (MonkeyOCR) or a fixed-resolution encoder (Dolphin). [s1]

## Paradigm

- generative/VLM, two-stage (layout detection by text generation, then crop-wise recognition) with a single set of weights. [s1]

## Inputs / outputs

- Input: one page image ("the input image", Sec. 3.2); the paper describes no use of a PDF text layer or vector data. [s1]
- Stage I input: the page resized to a fixed 1036 x 1036 pixel thumbnail, prompt "Layout Detection:". [s1] [s2] [s7]
- Stage I output: a token sequence, one element after another, of the form `<|box_start|>x1 y1 x2 y2<|box_end|><|ref_start|>class<|ref_end|><|rotate_up|>`; boxes are given as x1, y1, x2, y2 in relative coordinates; rotation is one of up, down, left, right. [s7]
- Stage I classes (Table 4): text, title, phonetic, image_caption, image_footnote, table_caption, table_footnote, code, code_caption, algorithm, reference, list, image, table, equation, equation_block, header, footer, aside_text, page_number, page_footnote. [s4]
- Stage II input: each detected region cropped from the original image at native resolution, 4 to 2048 image tokens (upper bound 2048 x 28 x 28 pixels), with prompt "Text Recognition:", "Formula Recognition:" or "Table Recognition:". [s1] [s2] [s7]
- Stage II output: plain text, LaTeX for formulas, OTSL for tables (converted to HTML afterwards). [s5] [s7]

## Key idea (≤5 lines)

- Decouple global layout from local recognition so the full page is only ever seen at low resolution and high resolution is spent only on detected regions. [s1]
- Use a fixed square thumbnail for layout, which the paper says gives more stable box localisation and more efficient training than a native-aspect-ratio thumbnail. [s1]
- Treat layout as a multi-task problem: position, class, rotation angle and reading order are predicted together, instead of leaving rotation and reading order to later modules. [s4]
- Let the layout result drive Stage II: crop selection, rotation correction of tables, splitting of compound formulas into atomic lines, and per-type sampling penalties. [s3] [s5]
- Mine hard layout pages for annotation by running stochastic inference several times and flagging pages whose pairwise PageIoU between runs is low (IMIC). [s5]

## Reported results

- Layout, zero-shot, Full Page P/R/F1@PageIoU on OmniDocBench, D4LA test and DocLayNet validation: r-0010 to r-0018 of `results/results.csv`, the Full Page P/R/F1 columns (Table 9, p. 22). [s6]
- End-to-end OmniDocBench Overall and Read Order Edit: r-0008 (Overall 90.67) and r-0009 (Read Order Edit 0.044) of `results/results.csv` (Table 5, p. 19). [s6]
- No COCO mAP or other IoU-threshold detection score is reported for this model in the paper. [s4] [s6]

## Code / weights

- Code: `code/opendatalab-mineru` (https://github.com/opendatalab/MinerU); licence stated in LICENSE.md as Apache License 2.0 with additional terms (commercial licence above 100 million MAU or USD 20 million monthly revenue; attribution for online services). Card not yet written; `check_code` lead proposed in `leads/inbox/L-000013-1.json`. [s9]
- Weights: https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B, model card states `license: agpl-3.0`, not gated, loaded as `Qwen2VLForConditionalGeneration` in the card's example. [s8]
- Client package named by the model card: `code/opendatalab-mineru-vl-utils` (https://github.com/opendatalab/mineru-vl-utils); lead proposed in `leads/inbox/L-000013-2.json`. [s8]

## Compute

- Parameters: 1.2B in total as stated by the paper; 0.5B language model (Qwen2-Instruct) and 675M vision encoder (NaViT initialised from Qwen2-VL). [s1]
- Parameters as reported by the weights repository: 1,156,026,624 (BF16 safetensors). [s8]
- Speed on OmniDocBench (1,355 pages), vLLM backend, end to end over both stages: 2.12 pages/s and 2337.25 tokens/s on A100 80G; 1.70 pages/s and 1875.82 tokens/s on "RTX 4090 48G"; 4.47 pages/s and 4938.31 tokens/s on "H200 141G" (Table 3). [s3]
- Without deployment optimisations the paper states 0.95 pages/s and 1045.14 tokens/s; the hardware for this figure is not stated. [s3]
- Tokens/s counts only valid Stage II output tokens divided by the total time of both stages (footnote 3). [s3]
- Training (Table 1): Stage 1 batch size 256, 2 epochs, sequence length 8192; Stage 2 batch size 256, 3 epochs, sequence length 16384; learning rates 4e-6 (vision encoder) and 4e-5 (MLP and language model) in both stages. [s2]
- GPU memory at inference, training hardware and training time are not stated in the paper. [s2] [s3]
