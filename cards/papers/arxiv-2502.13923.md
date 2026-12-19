---
id: paper/arxiv-2502.13923
type: paper
title: "Qwen2.5-VL Technical Report"
aliases: ["Qwen2.5-VL", "Qwen2.5-VL technical report"]
blocks: [B6]
status: found
scope: unsure
sources:
  - url: https://arxiv.org/abs/2502.13923v1            # s1
    where: "Title, author line 'Qwen Team, Alibaba Group', project links and Abstract, p. 1; arXiv v1 dated 19 Feb 2025 (PDF header dated March 5, 2025)"
  - url: https://arxiv.org/abs/2502.13923v1            # s2
    where: "Sec. 1 Introduction, contributions list and feature bullets, p. 2"
  - url: https://arxiv.org/abs/2502.13923v1            # s3
    where: "Sec. 2.1 Model Architecture, pp. 3-4; Table 1, p. 4; Sec. 2.1.1, pp. 4-5"
  - url: https://arxiv.org/abs/2502.13923v1            # s4
    where: "Sec. 2.1.2 Native Dynamic Resolution and Frame Rate, p. 5; Sec. 2.2.1 'Grounding Data with Absolute Position Coordinates', p. 6"
  - url: https://arxiv.org/abs/2502.13923v1            # s5
    where: "Sec. 2.2.1 'Document Omni-Parsing Data', pp. 6-7, incl. the 'QwenVL HTML Format' box, p. 7; 'OCR Data', p. 7"
  - url: https://arxiv.org/abs/2502.13923v1            # s6
    where: "Sec. 2.2.1 first paragraph, p. 5; Table 2 and Sec. 2.2.2 Training Recipe, p. 8"
  - url: https://arxiv.org/abs/2502.13923v1            # s7
    where: "Sec. 2.3 Post-training, 2.3.1-2.3.4, pp. 8-11"
  - url: https://arxiv.org/abs/2502.13923v1            # s8
    where: "Sec. 3.3.2 Document Understanding and OCR and Table 5, pp. 12-13, row 'OmniDocBench edit en/zh ↓'"
  - url: https://arxiv.org/abs/2502.13923v1            # s9
    where: "Sec. 3.3.3 Spatial Understanding, p. 13; Table 6, p. 14"
  - url: https://arxiv.org/abs/2502.13923v1            # s10
    where: "References, p. 20 (Ouyang et al., 2024, OmniDocBench, arXiv 2412.07626) and p. 21 (Wang et al., 2024e, Qwen2-VL, arXiv 2409.12191)"
  - url: https://arxiv.org/abs/2502.13923v1            # s11
    where: "Full-text search of the v1 PDF (23 pages) for 'layout', 'limitation', 'mAP', 'GPU', 'memory', 'throughput', 'OmniDocBench' (2026-12-19)"
  - url: https://arxiv.org/abs/2502.13923v1            # s12
    where: "Sec. 2.3.3 Rejection Sampling, last paragraph but one, p. 10"
  - url: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/blob/cc594898137f460bfe9f0759e9844b3ce807cfb5/README.md   # s13
    where: "Model card at revision cc594898: front matter line 3 (license apache-2.0); line 49 (7B instruction-tuned model; GitHub link); Citation section lines 502-528"
  - url: https://github.com/QwenLM/Qwen3-VL            # s14
    where: "GitHub API read 2026-12-19: github.com/QwenLM/Qwen2.5-VL (link on p. 1) redirects (HTTP 301) to repository QwenLM/Qwen3-VL; licence Apache-2.0; pushed_at 2026-01-30"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/notes.md   # s15
    where: "This repository, E-B6-02 run notes: 'What was run' and 'Result (400 pages, %)' table"
links:
  - method/qwen2-5-vl-7b-instruct
  - method/qwen2-5-vl-72b
  - dataset/omnidocbench
  - metric/omnidocbench-overall-edit
  - paper/arxiv-2412.07626
  - paper/arxiv-2409.12191
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report of Qwen2.5-VL, a vision-language model series from the Qwen Team (Alibaba Group) in three sizes: 3B, 7B and 72B. [s1] [s3]
- Main changes from Qwen2-VL: window attention in a ViT trained from scratch, dynamic FPS sampling for video, MRoPE aligned to absolute time, and pre-training data scaled from 1.2T to 4.1T tokens. [s2]
- Boxes and points are output in absolute pixel coordinates of the (resized) input image, not normalised coordinates. [s4]
- Document data is synthesised in a "QwenVL HTML" format that carries a `data-bbox` box for each paragraph, table, chart, formula and image. [s5]
- Evaluated on general VQA, OCR/document benchmarks (incl. OmniDocBench edit distance), grounding, video and GUI agents; no layout detection mAP is reported. [s8] [s9] [s11]

## Task(s) addressed
- General vision-language model; not a layout model. [s1]
- B6 relevance: the paper names "layout analysis" as one of the tasks its document omni-parsing data covers in one general model, and reports OmniDocBench end-to-end edit distance. [s5] [s8]
- The knowledge base uses Qwen2.5-VL-7B-Instruct as a general VLM prompted for layout grounding in experiment E-B6-02 (see `method/qwen2-5-vl-7b-instruct`). [s15]
- `scope: unsure`: most of what the paper measures (VQA, OCR, natural-image grounding, video, agents) is outside section 2; the curator decides. [s8] [s9]

## Method
- Three parts: Qwen2.5 LLM (initialised from pre-trained Qwen2.5), a redesigned ViT, and an MLP merger that concatenates 2×2 adjacent patch features and projects them with a two-layer MLP. [s3]
- Input images are resized to multiples of 28 and split into 14×14 patches. [s3]
- ViT (all sizes): 32 layers, hidden size 1280, window size 112 (8×8 patches); full attention only in blocks 7, 15, 23, 31; 2D RoPE, RMSNorm, SwiGLU. [s3]
- 7B LLM: 28 layers, hidden size 3,584, 4 KV heads, vocabulary 151,646; all sizes trained on 4.1T tokens (Table 1). [s3]
- Grounding training data uses coordinates based on the actual input image size, formats XML, JSON and custom, over 10,000 object categories. [s4]
- Document data: synthesised documents with tables, charts, equations, images, music sheets, chemical formulas; layout boxes and reading order put into HTML tags with `data-bbox="x1 y1 x2 y2"`. [s5]
- Pre-training in three stages (1.5T ViT only, 2T ViT and LLM, 0.6T long-context at sequence length 32,768). [s6]
- Post-training: SFT on about 2 million entries (50 % text, 50 % multimodal), then DPO; ViT frozen in both. [s7]
- Method card: `method/qwen2-5-vl-7b-instruct`. [s15]

## Datasets used
- Pre-training data (about 4T tokens) includes OCR, localization and document parsing data; no dataset list or split is given. [s6]
- Table data: 6 million real-world samples labelled by an offline table recognition model, then filtered. [s5]
- In-scope evaluation: OmniDocBench (cited as Ouyang et al., 2024, arXiv 2412.07626); version, page count and split are not stated. [s8] [s10]
- Other evaluation sets (out of scope): CC-OCR, AI2D, TextVQA, DocVQA, InfoVQA, ChartQA, CharXiv, SEED-Bench-2-Plus, OCRBench, VCR, OCRBench_v2 (Table 5); RefCOCO/+/g, ODinW, point grounding (Table 6). [s8] [s9]

## Reported results
- OmniDocBench edit, lower is better, en / zh (Table 5): Qwen2.5-VL-72B 0.226 / 0.324; 7B 0.308 / 0.398; 3B 0.409 / 0.543. Rows r-1953 to r-1958 in `results/results.csv` (7B en/zh r-1953/r-1954, 72B r-1955/r-1956, 3B r-1957/r-1958). [s8]
- The paper names the column only "OmniDocBench edit"; which OmniDocBench edit metric (overall, text) is not stated. [s8]
- For context only (out of scope, no rows written): Qwen2.5-VL-7B DocVQA test 95.7, OCRBench 864, CC-OCR 77.8 (Table 5). [s8]
- For context only: Qwen2.5-VL-7B RefCOCO val 90.0, ODinW 37.3 (Table 6); the text gives 43.1 mAP on ODinW-13 for the 72B model. [s9]

## Code and weights
- Links on p. 1: https://github.com/QwenLM/Qwen2.5-VL , https://huggingface.co/Qwen , https://modelscope.cn/organization/qwen . [s1]
- The GitHub link now redirects to https://github.com/QwenLM/Qwen3-VL (licence Apache-2.0). [s14]
- Weights for the 7B instruct model: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct , `license: apache-2.0` on the model card at revision cc594898. [s13]
- The model card at cc594898 cites the Qwen2.5-VL blog and the Qwen2-VL / Qwen-VL papers, not this report. [s13]

## Limitations stated by authors
- "achieving optimal modality alignment remains an ongoing challenge" for chain-of-thought reasoning that mixes visual and textual steps. [s12]
- No other limitations section; the paper states no inference memory or speed. [s11]

## Leads raised
- `leads/inbox/L-000204-1.json`: `check_code` for `code/qwenlm-qwen3-vl` (official repo; the Qwen2.5-VL URL redirects there). [s14]
- `leads/inbox/L-000204-2.json`: `read_paper` for Qwen2-VL (arXiv 2409.12191), whose MRoPE and dynamic resolution Qwen2.5-VL extends. [s3] [s10]
