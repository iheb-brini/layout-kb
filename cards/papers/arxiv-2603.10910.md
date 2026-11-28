---
id: paper/arxiv-2603.10910
type: paper
title: "GLM-OCR Technical Report"
aliases: [GLM-OCR, "GLM-OCR technical report"]
blocks: [B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2603.10910v2            # s1
    where: "arXiv abstract page: title, author list (23 names), submission history (v1 11 Mar 2026, v2 16 Mar 2026), primary class cs.CL, licence link CC BY 4.0; PDF title page p. 1 (affiliations, code/model/demo links)"
  - url: https://arxiv.org/abs/2603.10910v2            # s2
    where: "Abstract and Figure 1, p. 1; Sec. 1 Introduction, pp. 3-4 (incl. footnotes 1-7)"
  - url: https://arxiv.org/abs/2603.10910v2            # s3
    where: "Sec. 2 and 2.1 Model Overview, Figure 2, pp. 4-5"
  - url: https://arxiv.org/abs/2603.10910v2            # s4
    where: "Sec. 2.2 Training Recipe, Table 1 and Table 2, p. 6"
  - url: https://arxiv.org/abs/2603.10910v2            # s5
    where: "Sec. 3 and 3.1 Public Benchmarks, Table 3, p. 7"
  - url: https://arxiv.org/abs/2603.10910v2            # s6
    where: "Table 4 (OmniDocBench v1.5), p. 8, row 'GLM-OCR'; text of Sec. 3.1 'OmniDocBench v1.5 Analysis', p. 7"
  - url: https://arxiv.org/abs/2603.10910v2            # s7
    where: "Sec. 3.2 In-House Benchmarks, pp. 7-8, Table 5, p. 8"
  - url: https://arxiv.org/abs/2603.10910v2            # s8
    where: "Sec. 4.1-4.3, pp. 8-9, Table 6, p. 9"
  - url: https://arxiv.org/abs/2603.10910v2            # s9
    where: "Sec. 6 Limitations (6.1-6.4), pp. 13-14; Sec. 7 Conclusion, p. 14"
  - url: https://arxiv.org/abs/2603.10910v2            # s10
    where: "References, pp. 14-17: entries [5], [6], [7], [21], [24], [27], [36]"
  - url: https://arxiv.org/abs/2603.10910v2            # s11
    where: "Full text of the v2 PDF, pp. 1-17: text search for 'mAP', 'IoU', 'DocLayNet', 'PubLayNet', 'threshold', 'ablation', 'A100', 'GPU' and reading of Tables 1-6 (2026-11-28)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/README.md   # s12
    where: "README.md at commit 0288f96: 'Model Introduction' line 18, 'Download Model' lines 36-40, 'Modular Architecture' lines 283-292, 'License' lines 331-337"
  - url: https://api.github.com/repos/zai-org/GLM-OCR   # s13
    where: "GitHub API fields license.spdx_id, default_branch, pushed_at, language; /commits?per_page=1 for the head commit; read 2026-11-28"
  - url: https://huggingface.co/zai-org/GLM-OCR         # s14
    where: "Model card README.md at revision 2e85a62: front matter line 2 (license), 'Official SDK' lines 68-73, 'License' lines 130-134; Hub API /api/models/zai-org/GLM-OCR fields gated, cardData.license; read 2026-11-28"
links:
  - method/glm-ocr
  - method/pp-doclayout
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-5
  - dataset/pubtabnet
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/teds-s
  - paper/arxiv-2601.21957
  - paper/arxiv-2412.07626
  - code/zai-org-glm-ocr
created_by: scout
updated: 2026-11-28
dead_reason: null
---

Read from arXiv version v2 (16 Mar 2026), PDF of 17 pages; page numbers below are the printed page numbers, which equal the PDF page index. [s1]

## Summary (≤5 lines)
- Technical report by 23 authors from Zhipu AI and Tsinghua University (first author Shuaiqi Duan, last author Jie Tang); arXiv preprint cs.CL, first submitted 11 Mar 2026, no venue stated. [s1]
- GLM-OCR is a two-stage document parser: PP-DocLayout-V3 does layout analysis, then a 0.9B vision-language model (0.4B CogViT encoder + 0.5B GLM decoder) recognises each detected region in parallel. [s2]
- The layout stage is an external, separate detector (PP-DocLayout-V3, cited to the PaddleOCR-VL-1.5 report); the paper introduces no layout model of its own. [s2] [s10]
- Reported page-level scores on OmniDocBench v1.5: Overall 94.62, Reading Order Edit 0.044, Table TEDS 93.96, Table TEDS-S 96.39. [s6]
- The paper reports no layout detection score and no ablation of the layout stage; layout quality appears only inside the end-to-end scores. [s11]

## Task(s) addressed
- B6 (layout inside VLM parsers): page parsing with a dedicated layout detector in front of a compact VLM that recognises cropped regions. [s3]
- B4 (reading order), as a component: a "Merge & Post Process" module "restores the reading order" of the recognised regions; the paper does not say how. [s3]
- B5 (tables), touched only through recognition: the VLM recognises table regions with the prompt "Table Recognition:"; table detection is done by the layout model (Sec. 5.3.2, p. 10, and Figure 2). [s3]
- Out of scope, noted only: text recognition, formula recognition, key information extraction (KIE), Multi-Token Prediction decoding, the training recipe of the VLM. [s3] [s4]

## Method
- Card: `method/glm-ocr` (the whole parser). The layout stage is `method/pp-doclayout` in version V3; this lead does not card it. [s2]
- Motivation given for a separate layout module: the authors observe that small models are "highly susceptible to hallucinations and repetitive generation" on documents with complex layouts (Sec. 2.1, Motivation 1, p. 4). [s3]
- Stated effect of the layout module: it splits a complex page into simpler sub-problems, and independent regions can be recognised in parallel, which the authors say improves stability and inference efficiency; no measurement accompanies this claim. [s3]
- Pipeline for document parsing (Task 1): PPDocLayoutV3 "decomposes the document into semantically coherent regions (e.g., paragraphs, tables, formulas)"; each region is processed independently by the GLM-OCR core (Sec. 2.1, p. 5). [s3]
- Figure 2 draws the layout block as "PPDocLayoutV3" containing a "Layout Detector" and a "Region Cropper", with output "Detected Regions (text / formula / table)" passed to the VLM. [s3]
- After recognition, a "Merge & Post Process" module aggregates the regional outputs, restores the reading order and writes Markdown and JSON (Sec. 2.1, p. 5). [s3]
- The paper names the detector only as "PP-DocLayout-V3" / "PPDocLayoutV3" and cites reference [7] for it, which is the PaddleOCR-VL-1.5 report (arXiv 2601.21957). [s2] [s10]
- Not stated in the paper: the detector's class list, score threshold, input size, whether its weights were changed, and how reading order is computed. [s11]
- KIE (Task 2) bypasses the layout stage: the full page image and a JSON-schema prompt go straight to the VLM (Sec. 2.1, p. 5). [s3]
- VLM (out of scope, noted): CogViT vision encoder (about 400M parameters), GLM language decoder (about 500M), projected visual features used as prefix tokens, plus k shared-parameter Multi-Token Prediction heads. [s3]
- VLM training (out of scope, noted): four stages; "Grounding" data appear in Stage 1 and Stage 2, while Stage 3 (SFT) and Stage 4 (RL with GRPO) use text, formula and table recognition and KIE data only (Table 1). [s4]
- The official SDK README describes the same split: `PPDocLayoutDetector` for layout detection, `OCRClient` for the model service, `ResultFormatter` for post-processing. [s12]

## Datasets used
- `dataset/omnidocbench-v1-5` (evaluation only): called "OmniDocBench v1.5" and cited to the OmniDocBench paper [24] (arXiv 2412.07626); page count, split and toolkit version are not stated in this paper. [s5] [s10]
- `dataset/pubtabnet` (evaluation only, table recognition): cited as [36]; split and metric are not named in Table 3. [s5] [s10]
- TEDS_TEST (evaluation only, table recognition): given by URL only, https://modelscope.cn/datasets/jockerK/TEDS_TEST (footnote 1, p. 3); no card id assigned by this lead. [s2]
- Out of scope, noted only: OCRBench (Text), UniMERNet, Nanonets-KIE, Handwritten-KIE (called "Handwritten-Forms" in Sec. 1). [s2] [s5]
- In-house benchmark with six scenarios (code documents, real-world tables, handwritten text, multilingual text, seal recognition, receipt KIE); sizes, metrics and availability are not stated. [s7]
- Training data for the VLM are described by type only (image-text pairs, document parsing, grounding, VQA, recognition, KIE); no dataset names or sizes except "tens of billions of image-text pairs" for the vision encoder. [s4]
- No training or fine-tuning data for the layout detector are mentioned. [s11]

## Reported results
Rows written to `results/inbox/L-000019.csv` (GLM-OCR only; all are end-to-end pipeline scores). [s6]

| Benchmark | Split | Metric | Value | Where |
| --- | --- | --- | --- | --- |
| OmniDocBench v1.5 | not stated | Overall (higher is better) | 94.62 | Table 4, p. 8 [s6] |
| OmniDocBench v1.5 | not stated | Reading Order Edit (lower is better) | 0.044 | Table 4, p. 8 [s6] |
| OmniDocBench v1.5 | not stated | Table TEDS (higher is better) | 93.96 | Table 4, p. 8 [s6] |
| OmniDocBench v1.5 | not stated | Table TEDS-S (higher is better) | 96.39 | Table 4, p. 8 [s6] |
| OmniDocBench v1.5 | not stated | Table TEDS, as drawn in the bar chart | 93.5 | Figure 1, p. 1 [s2] |

- Table 4 lists GLM-OCR under "Specialized VLMs" with "0.9B" parameters; the paper does not say which baseline rows were re-run and which were copied from other reports. [s6]
- Table 4 does not define "Overall" and gives no evaluation settings (toolkit version, layout threshold, serving framework, image resolution). [s11]
- Internal disagreement: for GLM-OCR, Figure 1 shows Table TEDS 93.5 and Formula Score 94.3, while Table 4 prints Table TEDS 93.96 and Formula CDM 93.90; the overall value is 94.6 in Figure 1 and Table 3 and 94.62 in Table 4. [s2] [s6]
- Figure 1 shows a "Reading Order Score" of 95.6 for GLM-OCR, below the 95.8 shown for PaddleOCR-VL-1.5; the paper does not define this score (Table 4 prints Reading Order Edit 0.044 for GLM-OCR). [s2] [s6]
- Sec. 1 says "Figure 2 shows that GLM-OCR achieves 94.6 on OmniDocBench v1.5"; the chart with that number is Figure 1 (Figure 2 is the architecture diagram). [s2] [s3]
- Not recorded as rows (out of scope; same table): OmniDocBench v1.5 Text Edit 0.040, Formula CDM 93.90. [s6]
- Not recorded as rows (metric not named in Table 3): PubTabNet 85.2, TEDS_TEST 86.0. [s5]
- Not recorded as rows (out of scope, Table 3): OCRBench (Text) 94.0, UniMERNet 96.5, Nanonets-KIE 93.7, Handwritten-KIE 86.1. [s5]
- Not recorded as rows (in-house data, metric not named, Table 5): Real-world Table 91.5, Code Document 84.7, Handwritten Text 87.0, Multilingual Text 69.3, Seal Recognition 90.5, Receipt KIE 94.5. [s7]
- Not recorded as rows (speed, Table 6): 0.67 pages/s for image input and 1.86 pages/s for PDF input, "single replica, single concurrency", parsing plus Markdown export; hardware and test set are not named. [s8]
- No layout detection result exists in the paper: the words "mAP", "IoU", "DocLayNet" and "PubLayNet" do not occur in the v2 text. [s11]

## Code and weights
- URLs on the title page: code https://github.com/zai-org/GLM-OCR , model https://huggingface.co/zai-org/GLM-OCR , demo https://ocr.z.ai/ . [s1]
- GitHub repository zai-org/GLM-OCR: licence Apache-2.0 as stated by the repository (GitHub API `license.spdx_id`; README "The Code of this repo is under Apache License 2.0"), default branch `main`, last push 2026-10-14, head commit 0288f96. [s12] [s13]
- Weights: https://huggingface.co/zai-org/GLM-OCR , model card `license: mit` ("The GLM-OCR model is released under the MIT License"), not gated. [s14]
- Both the repository README and the model card state that the complete pipeline integrates PP-DocLayoutV3 (https://huggingface.co/PaddlePaddle/PP-DocLayoutV3), "licensed under the Apache License 2.0", and that users should comply with both licences. [s12] [s14]
- The model card says the SDK "integrates PP-DocLayoutV3" and is "designed for document parsing tasks only"; KIE is run with the model directly. [s14]
- A second weights mirror is named in the README: https://modelscope.cn/models/ZhipuAI/GLM-OCR (not opened by this lead). [s12]
- Fine-tuning tutorial (LLaMA-Factory): https://github.com/zai-org/GLM-OCR/blob/main/examples/finetune/README.md (Sec. 4.3, p. 9). [s8]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000019-1.json` (target `code/zai-org-glm-ocr`). [s13]

## Limitations stated by authors
- Sec. 6.1: the two-stage pipeline "may introduce error propagation"; with inaccurate layout detection, downstream recognition may degrade. [s9]
- Sec. 6.1: "complex layouts involving cross-page dependencies or irregular multi-column structures may lead to imperfect reading order reconstruction". [s9]
- Sec. 6.2: degradation may occur on extremely low-resolution or heavily distorted documents, highly complex mathematical expressions, dense or irregular tables, and under-represented languages. [s9]
- Sec. 6.3: as a generative model, output formatting (line breaks, whitespace) can vary; strict formatting guarantees "cannot be fully ensured". [s9]
- Sec. 6.4 (out of scope, noted): KIE accuracy depends on prompt and schema clarity. [s9]
- Sec. 7 names "robustness under extreme layout complexity" as future work. [s9]

## Leads raised
- `leads/inbox/L-000019-1.json`: `check_code` for `code/zai-org-glm-ocr`. [s13]
- `leads/inbox/L-000019-2.json`: `read_paper` for `paper/arxiv-2601.21957` (PaddleOCR-VL-1.5, the reference this paper cites for PP-DocLayout-V3). [s10]
- `leads/inbox/L-000019-3.json`: `chase_refs` for `paper/arxiv-2603.10910` (section-12 seed). [s10]

## Open questions
- Layout detection accuracy of the layout stage as used by GLM-OCR (mAP on any public set) is not reported. [s11]
- How reading order is restored in the "Merge & Post Process" module is not described in the paper; the released SDK shows one implementation (see `method/glm-ocr`). [s3]
- Whether the OmniDocBench v1.5 numbers were produced with the released SDK defaults (layout threshold, bounding-box crops) or with the hosted service is not stated. [s11]
- No ablation separates the contribution of the layout stage from the VLM in the end-to-end scores. [s11]
- Hardware, test set and layout-model device for the throughput numbers in Table 6 are not stated. [s8]
- Figure 1 and Table 4 give different GLM-OCR values for Table TEDS (93.5 vs 93.96) and formula score (94.3 vs 93.90); the paper does not explain the difference. [s2] [s6]
