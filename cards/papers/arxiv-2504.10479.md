---
id: paper/arxiv-2504.10479
type: paper
title: "InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models"
aliases: ["InternVL3 technical report"]
blocks: [B6]
status: found
scope: unsure
sources:
  - url: https://arxiv.org/abs/2504.10479v3            # s1
    where: "Title, author list, affiliations, Code/Model/Data links and Abstract, p. 1; arXiv v3 dated 19 Apr 2025"
  - url: https://arxiv.org/abs/2504.10479v3            # s2
    where: "Sec. 2.1 Model Architecture and Table 1, pp. 3-4"
  - url: https://arxiv.org/abs/2504.10479v3            # s3
    where: "Sec. 2.2 Native Multimodal Pre-Training, pp. 4-6 (Eq. 5-8, Data paragraph)"
  - url: https://arxiv.org/abs/2504.10479v3            # s4
    where: "Sec. 2.3 Post-Training, p. 6; Sec. 2.4 Test-Time Scaling, p. 7"
  - url: https://arxiv.org/abs/2504.10479v3            # s5
    where: "Sec. 3 Experiments intro, p. 7; Sec. 3.3 and Table 3, pp. 8-10"
  - url: https://arxiv.org/abs/2504.10479v3            # s6
    where: "Sec. 3.8 Visual Grounding and Table 6, p. 13"
  - url: https://arxiv.org/abs/2504.10479v3            # s7
    where: "Sec. 3.11 GUI Grounding and Table 9, pp. 15-16"
  - url: https://arxiv.org/abs/2504.10479v3            # s8
    where: "Sec. 3.14 Ablation Study, Table 12 and the paragraph after it, pp. 17-19"
  - url: https://arxiv.org/abs/2504.10479v3            # s9
    where: "Full-text search of the v3 PDF (27 pages) for 'layout', 'OmniDocBench', 'detection', 'mAP', 'box', 'limitation' (2026-12-19)"
  - url: https://huggingface.co/OpenGVLab/InternVL3-8B/blob/853e3a797a661694b1b8ece0cb72dc2b23e3dac9/README.md   # s10
    where: "Model card at revision 853e3a79: front matter lines 2-4 (license apache-2.0, license_name qwen); architecture paragraph line 60 (448x448 tiles, dynamic resolution as InternVL 1.5); License section lines 669-671 (MIT, Qwen2.5 under Apache-2.0)"
  - url: https://arxiv.org/abs/2504.10479v3            # s11
    where: "Sec. 3.4 Multi-Image Understanding, p. 10 (MuirBench gap to Qwen2.5-VL); Sec. 3.7 Multimodal Hallucination Evaluation, p. 13 (declines on MMHal)"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/notes.md   # s12
    where: "This repository, E-B6-02 run notes: 'What was run' (InternVL3-8B @853e3a79, zero-shot grounding prompt on 400 OmniDocBench v1.5 pages) and 'Result' table"
links:
  - method/internvl3-8b
  - dataset/omnidocbench-v1-5
  - paper/arxiv-2412.05271
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report of InternVL3, a family of open multimodal LLMs (1B to 78B) from Shanghai AI Laboratory and partners. [s1]
- Main change from earlier InternVL versions: one "native multimodal pre-training" stage that mixes text-only and multimodal data, instead of adapting a text-only LLM afterwards. [s1] [s3]
- Also adds Variable Visual Position Encoding (V2PE), SFT plus Mixed Preference Optimization (MPO), and Best-of-N test-time scaling with VisualPRM-8B. [s1] [s4]
- Evaluates on general multimodal benchmarks (MMMU, DocVQA, OCRBench, RefCOCO, ScreenSpot, video, language); it reports no layout detection, reading order or OmniDocBench result. [s5] [s9]

## Task(s) addressed
- General vision-language model; not a layout model. [s1]
- B6 relevance: the knowledge base uses InternVL3-8B as a general VLM prompted for layout grounding in experiment E-B6-02 (see `method/internvl3-8b`). [s12]
- The paper itself evaluates grounding only on RefCOCO/RefCOCO+/RefCOCOg and GUI screenshots. [s6] [s7]
- `scope: unsure`: everything the paper measures is outside section 2 (document QA, OCR, natural-image grounding); the curator decides. [s5] [s6]

## Method
- Architecture "ViT-MLP-LLM": InternViT vision encoder, randomly initialised two-layer MLP, Qwen2.5 or InternLM3 base LLM. [s2]
- Pixel unshuffle cuts visual tokens to one quarter; each 448×448 image tile becomes 256 visual tokens. [s2]
- V2PE: visual tokens advance the position index by δ < 1, text tokens by 1; δ drawn from {1, 1/2, ..., 1/256} in training. [s2]
- All reported results except Table 12 use δ = 1. [s8]
- Pre-training: about 200 billion tokens, 50 billion language and 150 billion multimodal (1:3 ratio); loss on text tokens only, all parameters trained jointly. [s3]
- Post-training: SFT on 21.7M samples, then MPO on about 300K preference samples. [s4]
- Method card: `method/internvl3-8b` (the 8.1B member of the family). [s2]

## Datasets used
- Pre-training data includes OCR, knowledge grounding and document understanding data inherited from InternVL2.5; no dataset list or split is given. [s3]
- Evaluation sets (all outside section 2 scope): AI2D, ChartQA, TextVQA, DocVQA, InfoVQA, OCRBench, SEED-2-Plus, CharXiv, VCR (Table 3); RefCOCO, RefCOCO+, RefCOCOg (Table 6); ScreenSpot, ScreenSpot-V2 (Table 9). [s5] [s6] [s7]
- No layout dataset (DocLayNet, PubLayNet, OmniDocBench, etc.) is used. [s9]

## Reported results
- No in-scope result: no layout, table-structure or reading-order metric appears in the paper; the lead's results file held the header only, so `results/results.csv` has no row from this paper. [s9]
- For context only (not written as result rows, out of scope): InternVL3-8B DocVQA test 92.7 and OCRBench 880 (Table 3). [s5]
- For context only: InternVL3-8B RefCOCO val / testA / testB 92.5 / 94.6 / 88.0 and Table 6 "Overall" 89.6; the paper does not name the grounding metric or IoU threshold. [s6]
- For context only: InternVL3-8B ScreenSpot 79.5 and ScreenSpot-V2 81.4 (Table 9). [s7]

## Code and weights
- Code: https://github.com/OpenGVLab/InternVL ; model: https://huggingface.co/OpenGVLab/InternVL3-78B ; data: https://huggingface.co/datasets/OpenGVLab/InternVL-Data (links on p. 1). [s1]
- The InternVL3-8B model card at revision 853e3a79 states `license: apache-2.0` in its front matter but "released under the MIT License" in its License section. [s10]

## Limitations stated by authors
- Grounding gains plateau at large scale (InternVL3-78B 91.4 vs InternVL2.5-78B 92.3 overall); authors speculate the training data added no grounding-specific data. [s6]
- A gap to other MLLMs such as Qwen2.5-VL remains on some benchmarks (e.g. MuirBench); some declines on MMHal. [s11]

## Leads raised
- `leads/inbox/L-000203-1.json`: `check_code` for `code/opengvlab-internvl`. [s1]
- `leads/inbox/L-000203-2.json`: `read_paper` for InternVL2.5 (arXiv 2412.05271, reference [18]), whose recipes InternVL3 reuses. [s3]
