---
id: method/internvl3-8b
type: method
title: InternVL3-8B
aliases: ["OpenGVLab/InternVL3-8B", "InternVL3 8B"]
blocks: [B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2504.10479v3            # s1
    where: "Abstract and Code/Model/Data links, p. 1"
  - url: https://arxiv.org/abs/2504.10479v3            # s2
    where: "Sec. 2.1 Model Architecture, p. 3; Table 1, p. 4, row 'InternVL3-8B'"
  - url: https://arxiv.org/abs/2504.10479v3            # s3
    where: "Sec. 2.2, pp. 4-6; Sec. 2.3, p. 6"
  - url: https://arxiv.org/abs/2504.10479v3            # s4
    where: "Sec. 3.8 Visual Grounding and Table 6, p. 13, row 'InternVL3-8B'; Sec. 3.14, p. 19 (δ = 1 for all results outside Table 12)"
  - url: https://arxiv.org/abs/2504.10479v3            # s5
    where: "Full-text search of the v3 PDF for 'layout', 'OmniDocBench', 'mAP', 'GPU', 'memory', 'speed', 'throughput' (2026-12-19)"
  - url: https://huggingface.co/OpenGVLab/InternVL3-8B/blob/853e3a797a661694b1b8ece0cb72dc2b23e3dac9/README.md   # s6
    where: "Model card at revision 853e3a79: front matter lines 2-4 (license apache-2.0, license_name qwen); line 60 (448x448 tiles, dynamic resolution); dynamic_preprocess / load_image lines 295-336 (max_num=12 default, thumbnail tile); bf16 loading lines 180-202; License section lines 669-671 (MIT)"
  - url: https://huggingface.co/api/models/OpenGVLab/InternVL3-8B   # s7
    where: "Hub API read 2026-12-19: sha 853e3a797a661694b1b8ece0cb72dc2b23e3dac9, cardData.license apache-2.0, safetensors.total 7,944,373,760"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/notes.md   # s8
    where: "This repository, E-B6-02 run notes: 'What was run', 'Result (400 pages, %)' table, 'Diagnostics' table, 'Surprises / problems' (InternVL3-8B bullet), 'Verdict'"
  - url: https://github.com/OpenGVLab/InternVL   # s9
    where: "GitHub API /repos/OpenGVLab/InternVL read 2026-12-19: license MIT, default branch main, pushed_at 2025-09-22"
  - url: runs/20261217-experimenter-vlm-grounding-omnidocbench/metrics.json   # s10
    where: "This repository, E-B6-02 metrics: models.internvl.layout.all coco-map and coco-map-50 (fractions); added by the curator in L-000455"
links:
  - paper/arxiv-2504.10479
  - dataset/omnidocbench-v1-5
  - metric/coco-map
  - metric/coco-ap50
  - code/opengvlab-internvl
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- InternVL3-8B is the 8.1B-parameter member of the InternVL3 family of open multimodal LLMs from Shanghai AI Laboratory and partners. [s1] [s2]
- It is a general vision-language model, not a layout model; its paper reports no layout result. [s5]
- In this knowledge base it is used as a general VLM given a zero-shot layout grounding prompt (experiment E-B6-02). [s8]

## Paradigm
- generative/VLM: "ViT-MLP-LLM" with InternViT-300M-448px-V2.5 as vision encoder, a randomly initialised two-layer MLP, and the Qwen2.5-7B base model as LLM. [s2]

## Inputs / outputs
- Input: images (also multi-image and video) plus a text prompt; images are cut into 448×448 tiles with a dynamic-resolution scheme, each tile becomes 256 visual tokens after pixel unshuffle. [s2] [s6]
- The model card's example loader uses at most 12 tiles plus a thumbnail tile by default (`max_num=12`, `use_thumbnail=True`). [s6]
- Output: generated text; boxes appear only as text in the answer. [s4] [s8]
- The paper does not state the box coordinate format used for grounding. [s5]

## Key idea (≤5 lines)
- One "native multimodal pre-training" stage on mixed text-only and multimodal data (~200B tokens, language:multimodal 1:3), loss on text tokens only, all parameters trained jointly. [s3]
- Variable Visual Position Encoding (V2PE): visual tokens advance the position index by δ < 1; reported results use δ = 1. [s2] [s4]
- Post-training by SFT (21.7M samples) then Mixed Preference Optimization (about 300K samples). [s3]

## Reported results
- Paper: no layout, reading-order or table-structure result for InternVL3-8B; no row written to results. [s5]
- Paper, out of scope, context only: RefCOCO val 92.5, testA 94.6, testB 88.0; Table 6 "Overall" 89.6 (metric not named in the paper). [s4]
- Reproduced (E-B6-02): r-0777, OmniDocBench v1.5 layout, fixed 400-page subset, COCO mAP 0.25 % (`metric/coco-map`). [s10]
- Reproduced (E-B6-02): r-0778, same pages, AP50 0.77 % (`metric/coco-ap50`). [s10]
- Conditions of r-0777/r-0778: weights @853e3a79, bf16, greedy, max_new_tokens 4096, one grounding prompt per page, all box scores 1.0, official OmniDocBench toolkit v1_5 detection_eval. [s8]
- On the same 400 pages the layout stages of four VLM parsers scored 37.1-48.5 mAP and Qwen2.5-VL-7B 3.5 mAP. [s8]
- Run notes: the model did not follow its `<ref>`/`<box>` answer format for this prompt; 7/400 pages parsed whole, 335 via a `label: [box]` salvage, 58 unparsable. [s8]
- Run notes: only 2.9 % of ground-truth blocks were hit at IoU 0.5 even ignoring the class (recall 0.029). [s8]

## Code / weights
- Code: https://github.com/OpenGVLab/InternVL (`code/opengvlab-internvl`, card not yet written; `check_code` proposed by L-000203, accepted in curation L-000455); licence MIT per GitHub API. [s1] [s9]
- Weights: https://huggingface.co/OpenGVLab/InternVL3-8B , revision 853e3a79 used in E-B6-02. [s7] [s8]
- Weights licence is inconsistent on the model card: front matter `license: apache-2.0` (with `license_name: qwen`), License section "released under the MIT License", Qwen2.5 component under Apache-2.0. [s6]

## Compute
- Parameters: 8.1B (paper, Table 1); Hub `safetensors.total` 7,944,373,760. [s2] [s7]
- The paper states no inference GPU memory or speed. [s5]
- Measured in E-B6-02: 9,377 GPU-s (2.6 GPU-h) for 400 pages on one A100 40 GB, bf16, batch 1. [s8]

## Open questions
- Which box coordinate convention the model was trained with (the run used 0-1000) is not stated in the paper.
- Licence of the weights: Apache-2.0 vs MIT on the same model card; the owner or curator should decide which applies.
