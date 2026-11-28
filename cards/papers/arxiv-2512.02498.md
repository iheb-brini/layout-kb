---
id: paper/arxiv-2512.02498
type: paper
title: "dots.ocr: Multilingual Document Layout Parsing in a Single Vision-Language Model"
aliases: [dots.ocr, "dots.ocr paper"]
blocks: [B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2512.02498v4            # s1
    where: "arXiv abstract page: title, author list, submission history (v1 2 Dec 2025, v4 17 Dec 2025); PDF title block and Abstract, p. 1"
  - url: https://arxiv.org/abs/2512.02498v4            # s2
    where: "Sec. 1 Introduction and contribution list, pp. 1-2; Figure 1, p. 2"
  - url: https://arxiv.org/abs/2512.02498v4            # s3
    where: "Sec. 2.2 and 2.3 Related work, pp. 2-3"
  - url: https://arxiv.org/abs/2512.02498v4            # s4
    where: "Sec. 3 (opening) and Sec. 3.1 Unified Task Formulation, Eq. (1), p. 3"
  - url: https://arxiv.org/abs/2512.02498v4            # s5
    where: "Sec. 3.2 Model Architecture for Unified Parsing, pp. 3-4; Figure 2, p. 4"
  - url: https://arxiv.org/abs/2512.02498v4            # s6
    where: "Sec. 3.3 Data Engine for Unified Multilingual Parsing, pp. 4-5"
  - url: https://arxiv.org/abs/2512.02498v4            # s7
    where: "Sec. 4.1 Experimental Setting, p. 5"
  - url: https://arxiv.org/abs/2512.02498v4            # s8
    where: "Sec. 4.2 Main Results on OmniDocBench, p. 5; Table 1, p. 6"
  - url: https://arxiv.org/abs/2512.02498v4            # s9
    where: "Sec. 4.3 Multilingual Evaluation on XDocParse, pp. 5-6; Table 2, p. 6"
  - url: https://arxiv.org/abs/2512.02498v4            # s10
    where: "Sec. 5.1 The Synergy of Joint Task Learning, pp. 6-7; Table 3, p. 7"
  - url: https://arxiv.org/abs/2512.02498v4            # s11
    where: "Sec. 5.2 Superiority of the Unified Paradigm, pp. 7-8; Table 4, p. 8"
  - url: https://arxiv.org/abs/2512.02498v4            # s12
    where: "Sec. 5.3 Effectiveness of the Holistic Data Engine, p. 8; Table 5, p. 8"
  - url: https://arxiv.org/abs/2512.02498v4            # s13
    where: "Supplementary Sec. 8 Layout Detection Metric, Algorithm 1, pp. 12-13"
  - url: https://arxiv.org/abs/2512.02498v4            # s14
    where: "Supplementary Sec. 7, Table 6, p. 12; Supplementary Sec. 9, Figures 3-8, pp. 13-17; Sec. 6 Conclusion, pp. 8-9"
  - url: https://github.com/studio-dots-ai/dots.ocr     # s15
    where: "Repository page (https://github.com/rednote-hilab/dots.ocr answers HTTP 301 to this URL); GitHub API repo record: license MIT, pushed_at 2026-03-24, default branch master; LICENSE file; README.md 'News' and 'Citation' at commit 36d7248; file tree at commit 36d7248; read 2026-11-28"
  - url: https://huggingface.co/dots-studio/dots.ocr    # s16
    where: "Model page (https://huggingface.co/rednote-hilab/dots.ocr answers HTTP 307 to this URL); README.md front matter (license: mit), sections 'Usage with transformers', 'Benchmark Results' 1 and 2, '3. Document Parse', 'Acknowledgments', 'Limitation & Future Work'; file list; Hub API record (gated: false, private: false); read 2026-11-28"
  - url: https://huggingface.co/dots-studio/dots.ocr/blob/main/dots.ocr%20LICENSE%20AGREEMENT   # s17
    where: "Preamble, clauses 1.3, 1.6, 2.1, 3.3; read 2026-11-28"
  - url: https://arxiv.org/abs/2603.13032                # s18
    where: "arXiv API record (export.arxiv.org/api/query?id_list=2603.13032): title, authors, published 2026-03-13; read 2026-11-28"
  - url: https://huggingface.co/api/datasets?search=XDocParse   # s19
    where: "Hugging Face dataset search for 'XDocParse': empty result list on 2026-11-28"
links:
  - method/dots-ocr
  - dataset/xdocparse
  - metric/dots-ocr-layout-f1
  - dataset/omnidocbench
  - dataset/olmocr-bench
  - dataset/dots-ocr-bench
  - metric/omnidocbench-overall-edit
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/layout-f1-iou-50-95
  - metric/coco-map
  - method/monkeyocr
  - method/dolphin
  - code/studio-dots-ai-dots-ocr
  - paper/arxiv-2412.07626
  - paper/arxiv-2603.13032
created_by: scout
updated: 2026-11-28
dead_reason: null
---

Read from arXiv version v4 (17 Dec 2025), PDF of 19 pages; page numbers below are the printed page numbers, which equal the PDF page index. [s1]

## Summary (≤5 lines)
- Preprint by Yumeng Li, Guang Yang, Hao Liu, Bowen Wang and Colin Zhang (hi lab, Xiaohongshu Inc); first submitted to arXiv 2 Dec 2025; no venue stated. [s1]
- dots.ocr is one vision-language model that, in a single autoregressive pass over a page image, outputs for every block a bounding box, a category and its text, with the blocks emitted in reading order. [s4]
- The model has a 1.2B-parameter vision encoder trained from scratch and a 1.7B-parameter language decoder built from the Qwen2.5-1.5B base model. [s5]
- Reported on OmniDocBench: OverallEdit 0.125 (EN) and 0.160 (ZH), Reading Order Edit 0.040 (EN) and 0.067 (ZH); layout Detection F1 0.849 with the paper's own F1 metric. [s8] [s12]
- Introduces XDocParse, a benchmark of real-world documents in 126 languages (Overall Edit 0.177 for dots.ocr), and an F1-based layout detection metric that needs no confidence scores. [s9] [s13]

## Task(s) addressed
- B6 (layout inside VLM parsers): layout detection, text recognition and "relational understanding" are produced by one model in one pass; relational understanding is operationalised as reading order generation. [s4]
- B4 (reading order): reading order is not a separate prediction; it is the order in which the model emits the blocks. [s4]
- B5 (tables): table blocks are detected as layout elements and their content is generated as markup; the paper says LaTeX. [s4]
- Evaluation method for layout detection by generative models: the paper argues COCO-style mAP does not suit autoregressive models and defines an F1 metric instead. [s10] [s13]
- Out of scope here and only noted: text recognition quality (TextEdit), formula recognition (FormulaEdit) and the use of the model as a data engine for VLM training. [s8] [s14]

## Method
- Card: `method/dots-ocr`. [s4]
- Output sequence S = [(B_1, c_1, t_1), ..., (B_K, c_K, t_K)], with B_k = (x1, y1, x2, y2) the box, c_k the block category and t_k the recognised text; K is the number of detected blocks. [s4]
- Categories are given only by example in the paper ("e.g., title, header, table, figure"); the full class list is not stated in the paper. [s4]
- The released prompt lists 11 categories: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title. [s16]
- Architecture: "ViT-LLM", described as inspired by Qwen2-VL; vision encoder accepts native-resolution inputs of up to 11 million pixels. [s5]
- Training data come from a three-stage data engine: (1) a Qwen2.5-VL-72B teacher re-renders labelled English documents into other languages while keeping the layout, and a Qwen2.5-VL-7B student is fine-tuned on that seed corpus; (2) the student auto-labels a stratified sample of internal PDFs for pre-training; (3) a human-in-the-loop correction cycle yields over 15,000 corrected samples. [s6]
- Fine-tuning: about 300k samples, AdamW, peak learning rate 5e-5, cosine decay; the model is initialised from an "OCR-specialized base model". [s7]
- Compared designs named by the authors: MonkeyOCR (explicit multi-stage pipeline), olmOCR (no layout detection), Dolphin (single model, two-stage "analyze-then-parse"). [s3]

## Datasets used
- `dataset/omnidocbench`: end-to-end evaluation "following its official protocol"; EN and ZH columns; the benchmark version is not stated. [s7] [s8]
- `dataset/xdocparse` (introduced here): end-to-end evaluation, one score per metric over the whole benchmark; split and size not stated. [s9]
- `dataset/olmocr-bench`: supporting end-to-end results in the supplement (Table 6: per-category percentages and an Overall percentage); no row taken, no layout detection score in that table. [s14]
- Training data: internal documents labelled by the data engine; no public layout dataset is named as training data in the paper. [s6]
- The paper calls M6Doc, D4LA and DocLayNet "English-centric" training datasets and CDLA a one-other-language resource, without saying they were used. [s3]
- The model page thanks DocLayNet, M6Doc, CDLA and D4LA "for providing valuable datasets" without saying how they were used. [s16]
- Ablation training set: 116K document images, same images for every configuration with different target annotations. [s10]

## Reported results
Rows 1-10 of `results/inbox/L-000018.csv` are taken from the paper; rows 11-12 from the official model page. [s8] [s16]

| # | Benchmark | Metric | Value | Source |
| --- | --- | --- | --- | --- |
| 1 | OmniDocBench, EN | OverallEdit (lower is better) | 0.125 | Table 1 [s8] |
| 2 | OmniDocBench, ZH | OverallEdit (lower is better) | 0.160 | Table 1 [s8] |
| 3 | OmniDocBench, EN | Reading Order Edit (lower is better) | 0.040 | Table 1 [s8] |
| 4 | OmniDocBench, ZH | Reading Order Edit (lower is better) | 0.067 | Table 1 [s8] |
| 5 | OmniDocBench, EN | TableTEDS (higher is better) | 88.6 | Table 1 [s8] |
| 6 | OmniDocBench, ZH | TableTEDS (higher is better) | 89.0 | Table 1 [s8] |
| 7 | OmniDocBench | Detection F1, paper's own metric (higher is better) | 0.849 | Table 5, row "dots.ocr (Full)" [s12] |
| 8 | XDocParse | Overall Edit (lower is better) | 0.177 | Table 2 [s9] |
| 9 | XDocParse | Reading Order Edit (lower is better) | 0.152 | Table 2 [s9] |
| 10 | XDocParse | Table TEDS (higher is better) | 79.20 | Table 2 [s9] |
| 11 | dots.ocr-bench (model page) | Layout F1@IoU=.50:.05:.95, Overall, prompt "parse all" | 0.831 | Model page, "Layout Detection" table [s16] |
| 12 | dots.ocr-bench (model page) | Layout F1@IoU=.50:.05:.95, Overall, prompt "detection only" | 0.845 | Model page, "Layout Detection" table [s16] |

### Notes on the rows
- Row 7: Sec. 5.1 says the ablation models are evaluated on OmniDocBench and that layout detection uses the paper's F1 metric; Sec. 5.3 does not restate the dataset, and the other four values of the "dots.ocr (Full)" row equal the dots.ocr row of Table 1. [s10] [s12]
- Row 7: the IoU threshold is given only as "e.g., 0.5", and the mode (category-aware or category-agnostic) used for the tables is not stated. [s13]
- Rows 11-12: the model page describes dots.ocr-bench as "an inhouse benchmark which contain 1493 pdf images with 100 languages" and does not define how F1 is matched. [s16]
- Rows 11-12: the end-to-end table for dots.ocr-bench on the model page has the same values for all five methods as Table 2 (XDocParse) of the paper; neither source says the two benchmarks are the same. [s9] [s16]
- Sec. 1 and Figure 1 quote 87.5 (EN), 84.0 (ZH) on OmniDocBench and 82.3 on XDocParse without naming the scale; Tables 1 and 2 give 0.125, 0.160 and 0.177 as OverallEdit. [s2] [s8]
- The abstract states "approximately 10% relative improvement" on XDocParse; Sec. 4.3 states a 29.5% relative reduction in Overall Edit against Gemini-2.5-Pro (0.251). [s1] [s9]

### Layout-relevant ablations (not written to results/inbox; the lead limits rows to headline numbers)
- Table 3, 116K training images: "Unified (ours)" Detection F1 0.822; without recognition targets (M-Rec) 0.832; with heuristic instead of ground-truth reading order 0.827 (horizontal), 0.825 (vertical), 0.738 (random). [s10]
- Table 3: training without detection targets (M-Det) changes Reading Order Edit from 0.043 to 0.058 (EN) and from 0.086 to 0.108 (ZH). [s10]
- Table 4: Detection F1 0.820 (unified training, unified inference), 0.829 (unified training, single-task inference), 0.832 (single-task training and inference). [s11]
- Table 5: removing the correction data lowers Detection F1 from 0.849 to 0.788; removing the multilingual data gives 0.811; removing the structured data gives 0.820. [s12]

## Code and weights
- Code URL printed in the paper: https://github.com/rednote-hilab/dots.ocr. [s1]
- That URL answers HTTP 301 to https://github.com/studio-dots-ai/dots.ocr (checked 2026-11-28). [s15]
- Code licence as stated on the repository: MIT License (LICENSE file, "Copyright (c) 2025 rednote-hilab"); the repository also holds a file named "dots.ocr LICENSE AGREEMENT". [s15]
- Weights: https://huggingface.co/rednote-hilab/dots.ocr answers HTTP 307 to https://huggingface.co/dots-studio/dots.ocr; public, not gated; weights are two safetensors files. [s16]
- Weights licence as stated on the model page: `license: mit`; the model repository also contains "dots.ocr LICENSE AGREEMENT". [s16]
- That agreement (effective 8 August 2025, Xingyin Information Technology (Shanghai) Co., Ltd) covers model weights, code, training datasets and evaluation scripts, says the MIT License prevails on conflict and the agreement applies where MIT is silent, and lists prohibited uses, among them "unauthorized digitization of publications/document scanning or bulk scraping of content". [s17]
- The repository head is no longer specific to this paper's model: a README news entry dated 2026.03.19 says dots.ocr-1.5 was rebranded as dots.mocr, and the README's install and citation sections refer to dots.mocr and arXiv 2603.13032; latest commit 36d7248 is dated 2026-03-24. [s15]
- arXiv 2603.13032 is "Multimodal OCR: Parse Anything from Documents" (published 13 March 2026). [s18]
- No layout F1 evaluation script was found in the repository: `tools/` holds only `download_model.py`, `elo_score_prompt.py` and `eval_omnidocbench.md`. [s15]
- No code card written; `check_code` lead proposed in `leads/inbox/L-000018-1.json` for `code/studio-dots-ai-dots-ocr`. [s15]

## Limitations stated by authors
- The paper has no limitations section. [s14]
- Standard mAP cannot be computed for the model because autoregressive models do not natively produce confidence scores. [s10]
- A model trained only for detection scores slightly higher on isolated Detection F1 than the unified model (0.832 against 0.822 in Table 3; 0.832 against 0.829 and 0.820 in Table 4). [s10] [s11]
- FormulaEdit on OmniDocBench (0.329 EN, 0.416 ZH) is not the lowest value in Table 1. [s8]
- Model page: not yet reliable on high-complexity tables and formulas; pictures are not parsed. [s16]
- Model page: parsing can fail when the character-to-pixel ratio is very high; the model works best on images under 11289600 pixels. [s16]
- Model page: runs of special characters such as ellipses and underscores can make the output repeat endlessly. [s16]
- Model page: not optimised for high-throughput processing of large PDF volumes. [s16]

## Open questions
- Which OmniDocBench version was used; the paper cites the CVPR 2025 OmniDocBench paper and gives no version. [s7]
- Whether XDocParse and the model page's dots.ocr-bench are the same benchmark (126 languages in the paper; 1493 images and 100 languages on the model page; identical end-to-end values). [s9] [s16]
- XDocParse is announced as "will release"; no public copy was located on 2026-11-28. [s2] [s19]
- Table 3 "Unified (ours)" (Overall Edit 0.142 EN / 0.201 ZH, F1 0.822) and Table 4 "U → U" (0.143 / 0.187, F1 0.820) both describe a jointly trained and jointly evaluated model but differ; Table 4 calls U → U "our full dots.ocr model" while Table 5 gives the full model 0.125 / 0.160 and F1 0.849. The paper does not explain the differences. [s10] [s11] [s12]
- The paper says tables are encoded in LaTeX; the released prompt asks for tables in HTML. [s4] [s16]
- The coordinate frame of the output boxes (original pixels or resized input) is not stated in the paper. [s4]
- GPU memory and inference speed are not reported in the paper. [s7]

## Leads raised
- `leads/inbox/L-000018-1.json`: `check_code` for `code/studio-dots-ai-dots-ocr`. [s15]
- `leads/inbox/L-000018-2.json`: `download_dataset` for `dataset/xdocparse` (priority 3; no public release located). [s19]
- `leads/inbox/L-000018-3.json`: `read_paper` for `paper/arxiv-2603.13032` (successor model dots.mocr). [s18]
- `leads/inbox/L-000018-4.json`: `chase_refs` for this paper (it introduces a benchmark). [s9]
