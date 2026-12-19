---
id: method/qwen2-5-vl-7b-instruct
type: method
title: Qwen2.5-VL-7B-Instruct
aliases: ["Qwen/Qwen2.5-VL-7B-Instruct", "Qwen2.5-VL-7B", "Qwen2.5-VL 7B"]
blocks: [B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2502.13923v1            # s1
    where: "Title, Abstract and project links, p. 1"
  - url: https://arxiv.org/abs/2502.13923v1            # s2
    where: "Sec. 2.1 Model Architecture, pp. 3-4; Table 1, p. 4, column 'Qwen2.5-VL-7B'; Sec. 2.1.1, pp. 4-5"
  - url: https://arxiv.org/abs/2502.13923v1            # s3
    where: "Sec. 2.1.2, p. 5; Sec. 2.2.1 'Grounding Data with Absolute Position Coordinates', p. 6; 'Document Omni-Parsing Data' and 'QwenVL HTML Format', pp. 6-7"
  - url: https://arxiv.org/abs/2502.13923v1            # s4
    where: "Table 2 and Sec. 2.2.2, p. 8; Sec. 2.3.1 and 2.3.4, pp. 9-11"
  - url: https://arxiv.org/abs/2502.13923v1            # s5
    where: "Sec. 3.3.2 and Table 5, pp. 12-13, column 'Qwen2.5-VL 7B', row 'OmniDocBench edit en/zh ↓'"
  - url: https://arxiv.org/abs/2502.13923v1            # s6
    where: "Full-text search of the v1 PDF for 'layout', 'mAP', 'GPU', 'memory', 'speed', 'throughput', 'Instruct' (2026-12-19)"
  - url: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct/blob/cc594898137f460bfe9f0759e9844b3ce807cfb5/README.md   # s7
    where: "Model card at revision cc594898: front matter line 3 (license apache-2.0); line 28 (bounding boxes or points, JSON outputs); line 49 (instruction-tuned 7B, GitHub link); lines 161-164 and 436-441 (min_pixels / max_pixels)"
  - url: https://huggingface.co/api/models/Qwen/Qwen2.5-VL-7B-Instruct   # s8
    where: "Hub API read 2026-12-19: sha cc594898137f460bfe9f0759e9844b3ce807cfb5 (= main), cardData.license apache-2.0, safetensors.total 8,292,166,656"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/notes.md   # s9
    where: "This repository, E-B6-02 run notes: 'What was run', 'Result (400 pages, %)', 'Diagnostics', 'Surprises / problems' (Qwen2.5-VL bullet), 'Verdict'"
  - url: https://github.com/QwenLM/Qwen3-VL            # s10
    where: "GitHub API read 2026-12-19: github.com/QwenLM/Qwen2.5-VL redirects (HTTP 301) here; licence Apache-2.0; pushed_at 2026-01-30"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/metrics.json   # s11
    where: "This repository, E-B6-02 metrics: models.qwen.layout.all coco-map and coco-map-50 (fractions); added by the curator in L-000455"
links:
  - paper/arxiv-2502.13923
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-5
  - metric/omnidocbench-overall-edit
  - metric/coco-map
  - metric/coco-ap50
  - code/qwenlm-qwen3-vl
  - method/qwen2-5-vl-72b
  - method/internvl3-8b
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Qwen2.5-VL-7B-Instruct is the instruction-tuned 7B member of the Qwen2.5-VL series (3B, 7B, 72B) from the Qwen Team, Alibaba Group. [s1] [s7]
- It is a general vision-language model, not a layout model; its paper reports no layout detection result. [s6]
- In this knowledge base it is used as a general VLM given a zero-shot layout grounding prompt (experiment E-B6-02). [s9]

## Paradigm
- generative/VLM: redesigned ViT (trained from scratch) + MLP merger + Qwen2.5 LLM decoder. [s2]

## Inputs / outputs
- Input: images (also video) plus a text prompt; images are resized to multiples of 28, cut into 14×14 patches, and 2×2 patch groups are merged into one token. [s2]
- Native dynamic resolution: the token count follows image size; the model card lets the user bound it with `min_pixels` / `max_pixels`. [s3] [s7]
- Output: generated text; boxes and points are written as text in absolute pixel coordinates of the resized input image, e.g. in JSON. [s3] [s7]
- Document parsing output format in training: "QwenVL HTML", with `data-bbox="x1 y1 x2 y2"` on each paragraph, table, chart, formula and image block. [s3]

## Key idea (≤5 lines)
- Window attention (112×112 windows) in 28 of 32 ViT layers keeps vision cost linear in the number of patches. [s2]
- Absolute coordinates instead of normalised ones, so the model learns scale. [s3]
- Synthesised document data puts layout boxes and reading order into one HTML target, so one model does layout, text, tables and charts. [s3]
- Pre-training on 4.1T tokens in three stages, then SFT (about 2M entries) and DPO with the ViT frozen. [s2] [s4]

## Reported results
- Paper (Table 5): OmniDocBench edit 0.308 (en) and 0.398 (zh), lower is better; OmniDocBench version, split, prompt and resolution unstated; the column is labelled "Qwen2.5-VL 7B", not "Instruct". Rows r-1953 (en) and r-1954 (zh) in `results/results.csv`. [s5]
- Paper: no layout detection, reading-order or table-structure metric for the 7B model. [s6]
- Reproduced (E-B6-02): r-0775, OmniDocBench v1.5 layout, fixed 400-page subset, COCO mAP 3.51 % (`metric/coco-map`). [s11]
- Reproduced (E-B6-02): r-0776, same pages, AP50 5.35 % (`metric/coco-ap50`). [s11]
- Conditions of r-0775/r-0776: weights @cc594898, bf16, greedy, max_new_tokens 4096, one zero-shot grounding prompt per page (10 OmniDocBench classes), all box scores 1.0, official OmniDocBench toolkit v1_5 detection_eval. [s9]
- On the same 400 pages the layout stages of four VLM parsers scored 37.1-48.5 mAP and InternVL3-8B 0.2 mAP. [s9]
- Run notes: 281/400 answers parsed whole, but 118/400 pages hit the 4,096-token cap, nearly all repetition loops; every newspaper page looped. [s9]
- Run notes: recall at IoU 0.5 was 0.128 with the same class and 0.194 ignoring the class; boxes were mostly text-line sized, while the ground truth is block level. [s9]

## Code / weights
- Weights: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct , revision cc594898 used in E-B6-02 (equal to `main` on 2026-12-19); model card `license: apache-2.0`. [s7] [s8] [s9]
- Code: the paper's https://github.com/QwenLM/Qwen2.5-VL now redirects to https://github.com/QwenLM/Qwen3-VL (Apache-2.0); `code/qwenlm-qwen3-vl` has no card yet; `check_code` proposed by L-000204, accepted in curation L-000455. [s1] [s10]

## Compute
- Parameters: the paper gives the configuration (Table 1) but no total count; Hub `safetensors.total` is 8,292,166,656. [s2] [s8]
- The paper states no inference GPU memory or speed. [s6]
- Measured in E-B6-02: 20,301 GPU-s (5.6 GPU-h) for 400 pages on one A100 40 GB, bf16, batch 1; the 20-page smoke test gave 32 s/page. [s9]

## Open questions
- Whether the paper's "Qwen2.5-VL 7B" column (Table 5) is the released Instruct checkpoint is not stated in the paper.
- Which OmniDocBench version and which edit metric (overall or text) the paper's Table 5 uses is not stated.
