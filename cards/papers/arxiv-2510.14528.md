---
id: paper/arxiv-2510.14528
type: paper
title: "PaddleOCR-VL: Boosting Multilingual Document Parsing via a 0.9B Ultra-Compact Vision-Language Model"
aliases: [PaddleOCR-VL, "PaddleOCR-VL technical report"]
blocks: [B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2510.14528v4            # s1
    where: "arXiv abstract page: title, author list, submission history (v1 16 Oct 2025, v4 25 Nov 2025), abstract; PDF title page p. 1"
  - url: https://arxiv.org/abs/2510.14528v4            # s2
    where: "Sec. 1 Introduction, pp. 3-4"
  - url: https://arxiv.org/abs/2510.14528v4            # s3
    where: "Sec. 2.1 and 2.1.1 Layout Analysis, Figure 2 and Figure 3, pp. 4-6"
  - url: https://arxiv.org/abs/2510.14528v4            # s4
    where: "Sec. 2.2.1 Layout Analysis (training recipe), p. 7"
  - url: https://arxiv.org/abs/2510.14528v4            # s5
    where: "Sec. 4.1 'OmniDocBench v1.5', Table 2, p. 11"
  - url: https://arxiv.org/abs/2510.14528v4            # s6
    where: "Sec. 4.1 'OmniDocBench v1.0', Table 3, pp. 11-12"
  - url: https://arxiv.org/abs/2510.14528v4            # s7
    where: "Sec. 4.1 'olmOCR-Bench', Table 4, pp. 12-13"
  - url: https://arxiv.org/abs/2510.14528v4            # s8
    where: "Sec. 4.3 Inference Performance, Table 13, pp. 17-18; Appendix C, Table A2, p. 31"
  - url: https://arxiv.org/abs/2510.14528v4            # s9
    where: "Sec. 2.1.2 and 2.2.2, Table 1, pp. 6-8; Sec. 3 Dataset, pp. 9-10; Sec. 4.2 Element-level Evaluation, Tables 5-12, pp. 13-17"
  - url: https://arxiv.org/abs/2510.14528v4            # s10
    where: "Appendix D.2 Figures A9-A11 pp. 37-39; D.3 Figures A12-A13 pp. 40-41; Appendix E.1 Figures A30-A31 pp. 59-60"
  - url: https://arxiv.org/abs/2510.14528v4            # s11
    where: "Full text of v4 PDF, pp. 1-71: text search for 'mAP', 'DocLayNet', 'D4LA', 'M6Doc', 'PubLayNet', 'DocStructBench', 'limitation' (2026-11-28)"
  - url: https://github.com/PaddlePaddle/PaddleOCR     # s12
    where: "Repository page; GitHub API repos/PaddlePaddle/PaddleOCR fields license (Apache-2.0), pushed_at, default_branch; read 2026-11-28"
  - url: https://huggingface.co/PaddlePaddle/PaddleOCR-VL   # s13
    where: "Model card metadata (license: apache-2.0, base_model, new_version) and file list (PP-DocLayoutV2/ subfolder, LICENSE); read 2026-11-28"
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayoutV2  # s14
    where: "Model card metadata (license: apache-2.0), README.md lines 17-25, file list; read 2026-11-28"
  - url: "https://export.arxiv.org/api/query?search_query=ti:%22PaddleOCR-VL%22&max_results=10"   # s15
    where: "arXiv API title search, entries 2601.21957v2 (PaddleOCR-VL-1.5, published 2026-01-29) and 2606.03264v1 (PaddleOCR-VL-1.6, published 2026-06-02); read 2026-11-28"
links:
  - method/paddleocr-vl
  - method/pp-doclayoutv2
  - method/rt-detr
  - method/relation-detr
  - method/pp-doclayout
  - method/layoutreader
  - method/pp-structurev3
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-5
  - dataset/omnidocbench-v1-0
  - dataset/olmocr-bench
  - metric/omnidocbench-overall
  - metric/omnidocbench-overall-edit
  - metric/reading-order-edit-distance
  - paper/arxiv-2503.17213
  - paper/arxiv-2412.07626
  - code/paddlepaddle-paddleocr
created_by: scout
updated: 2026-11-28
dead_reason: null
---

Read from arXiv version v4 (25 Nov 2025), PDF of 71 pages; page numbers below are the printed page numbers, which equal the PDF page index. [s1]

## Summary (≤5 lines)
- Technical report by 18 authors of the PaddlePaddle Team, Baidu Inc. (first author Cheng Cui, last author Yanjun Ma); arXiv preprint, first submitted 16 Oct 2025, no venue stated. [s1]
- PaddleOCR-VL is a two-stage document parser: stage 1 PP-DocLayoutV2 does layout detection and reading order, stage 2 the PaddleOCR-VL-0.9B vision-language model recognises the content of each cropped element; a post-processing module writes Markdown and JSON. [s3]
- The layout stage is a separate non-generative model (RT-DETR detector plus a pointer network), not grounding output from the VLM. [s3]
- Reported page-level scores: OmniDocBench v1.5 Overall 92.86 and Reading Order Edit 0.043; OmniDocBench v1.0 average Overall Edit 0.115. [s5] [s6]
- The paper reports no layout detection mAP and no layout-only benchmark; layout quality is shown only through end-to-end scores and qualitative figures. [s11]

## Task(s) addressed
- B6 (layout inside VLM parsers): end-to-end page parsing with a dedicated layout model in front of a 0.9B VLM. [s3]
- B2 (region detection), as a component: layout element localisation and classification with an RT-DETR-based detector. [s3]
- B4 (reading order), as a component: reading order of detected elements predicted by a pointer network on top of the detector. [s3]
- B5 (tables), touched only through recognition: the VLM outputs table structure in OTSL format (Sec. 2.2.2); tables are among the elements whose positions the layout stage provides (Sec. 1). [s2] [s9]
- Out of scope, noted only: text recognition in 109 languages, formula recognition, chart recognition (Sec. 2.1.2, 2.2.2, 4.2). [s9]

## Method
- Card: `method/paddleocr-vl` (the whole parser) and `method/pp-doclayoutv2` (the layout stage). [s3]
- Motivation given for a separate layout model: end-to-end VLM parsers rely on long autoregressive sequences, which the authors say cause high latency and memory use, unstable layout analysis and hallucinations, most in multi-column or mixed text-graphic pages. [s3]
- Claimed advantages over parsers that use grounding and sequence output (MinerU2.5 and Dolphin are named): faster inference, lower training cost, easier extension to new layout categories; no measurement is given with this claim in Sec. 1. [s2]
- PP-DocLayoutV2 = RT-DETR detector for element localisation and classification, followed by a pointer network with six transformer layers that predicts reading order. [s3]
- Ordering network input: detections that pass per-class thresholds, embedded with absolute 2D positional encodings and class label embeddings. [s3]
- Ordering network encoder attention uses a geometric bias mechanism taken from Relation-DETR to model pairwise geometry between elements. [s3]
- Ordering head: element features are linearly projected to query and key vectors; bilinear similarities give an N x N matrix of pairwise order logits; a deterministic "win-accumulation" decoding turns the matrix into one consistent order. [s3]
- Figure 3 shows the same flow: RT-DETR boxes (M) -> coordinate embedding + class label embedding -> hidden features (N, hidden size) -> "Transformer Layer x 6" -> head (Q projection, K projection, dot product, N x N logits) -> post-process (sigmoid, complete, sum, argsort) -> boxes with order. [s3]
- Training, stage 1 (detector): RT-DETR training strategy, initialised from PP-DocLayout_Plus-L weights, 100 epochs on a self-constructed dataset of "over 20,000 high-quality samples". [s4]
- Training, stage 2 (ordering): detector frozen; pointer network trained on the pairwise order matrix with Generalized Cross Entropy loss, constant learning rate 2e-4, AdamW, 200 epochs. [s4]
- How the parser uses the layout: elements are cropped at their predicted positions and fed to PaddleOCR-VL-0.9B, which is trained with four task instructions (OCR, table recognition, formula recognition, chart recognition); a post-processing module then aggregates the outputs of both stages into Markdown and JSON. [s2] [s3] [s9]
- The paper cites reference [18] (Relation-DETR) both for the "pointer network" and for the geometric bias; no separate pointer-network reference is given. [s3]
- Comparison with LayoutReader is stated in words only ("higher performance with fewer parameters"); no numbers are given. [s3]
- VLM (out of scope, noted): NaViT-style dynamic-resolution vision encoder initialised from Keye-VL, 2-layer MLP projector, ERNIE-4.5-0.3B language model; trained in two stages on 29M and 2.7M samples. [s9]

## Datasets used
- Layout detector training: self-constructed dataset, "over 20,000 high-quality samples"; classes, sources, splits and release status are not stated. [s4]
- Reading-order training data: not described beyond the remark that pre-annotated data are mixed in. [s4]
- `dataset/omnidocbench-v1-5` (evaluation only): described as 1,355 document pages, v1.0 plus 374 new documents; formulas scored with CDM; Overall is "a weighted combination of the metrics for text, formulas, and tables". [s5]
- `dataset/omnidocbench-v1-0` (evaluation only): described as 981 PDF pages, 9 document types, 4 layout styles, 3 language categories. [s6]
- `dataset/olmocr-bench` (evaluation only): described as 1,402 PDF documents and 7,010 unit-test cases. [s7]
- VLM training data (out of scope, noted): over 30 million samples from public, synthetic, web and in-house sources, pseudo-labelled with PP-StructureV3 and refined with ERNIE-4.5-VL and Qwen2.5-VL. [s2] [s9]
- Element-level test sets (out of scope, noted): OmniDocBench-OCR-block (17,148 text blocks cropped from OmniDocBench v1.5 using its layout labels), Ocean-OCR-Bench, OmniDocBench-Table-block, OmniDocBench v1.5 Formula-block, and in-house OCR, table, formula and chart sets. [s9]

## Reported results
Rows written to `results/inbox/L-000012.csv` (PaddleOCR-VL only; all are end-to-end pipeline scores). [s5]

| Benchmark | Split | Metric | Value | Where |
| --- | --- | --- | --- | --- |
| OmniDocBench v1.5 | all (1,355 pages) | Overall (higher is better) | 92.86 | Table 2, p. 11 [s5] |
| OmniDocBench v1.5 | all (1,355 pages) | Reading Order Edit (lower is better) | 0.043 | Table 2, p. 11 [s5] |
| OmniDocBench v1.0 | EN+ZH average | Avg Overall Edit (lower is better) | 0.115 | Table 3, p. 12 [s6] |
| OmniDocBench v1.0 | EN | Overall Edit | 0.105 | Table 3, p. 12 [s6] |
| OmniDocBench v1.0 | ZH | Overall Edit | 0.126 | Table 3, p. 12 [s6] |
| OmniDocBench v1.0 | EN | Reading Order Edit | 0.045 | Table 3, p. 12 [s6] |
| OmniDocBench v1.0 | ZH | Reading Order Edit | 0.063 | Table 3, p. 12 [s6] |

- Table 2 lists PaddleOCR-VL with "0.9B" parameters; the caption says other rows are "reported by OmniDocBench [16] unless Ours". [s5]
- Table 3 caption: rows are "reported by OmniDocBench [16] unless MinerU2.5 and Ours". [s6]
- Not recorded as rows (outside the layout rows asked for; same tables): OmniDocBench v1.5 Text Edit 0.035, Formula CDM 91.22, Table TEDS 90.89, Table TEDS-S 94.76. [s5]
- Not recorded as rows: olmOCR-Bench overall unit-test pass rate 80.0 +/- 1.0, with "Multi column" 79.9 and "Headers and Footers" 97.0. [s7]
- Not recorded as rows: end-to-end speed on OmniDocBench v1.0, single NVIDIA A100, batches of 512 PDF files: 1.6184 pages/s with FastDeploy v2.3, 1.3453 pages/s with vLLM v0.10.2, 1.1115 pages/s with SGLang v0.5.2. [s8]
- No layout detection result exists in the paper: the words "mAP", "DocLayNet", "D4LA", "M6Doc", "PubLayNet" and "DocStructBench" do not occur in the v4 text. [s11]
- Layout detection and reading order are shown qualitatively only (Figures A9-A13), plus two side-by-side comparisons of layout detection with MinerU2.5 and dots.ocr (Figures A30-A31). [s10]

## Code and weights
- Source code URL given on the title page: https://github.com/PaddlePaddle/PaddleOCR . [s1]
- GitHub repository PaddlePaddle/PaddleOCR: licence Apache-2.0 as stated by the repository (GitHub API `license.spdx_id`), default branch `main`, last push 2026-09-16. [s12]
- Weights, VLM: https://huggingface.co/PaddlePaddle/PaddleOCR-VL , model card `license: apache-2.0`, not gated; the repository also contains a `PP-DocLayoutV2/` subfolder with the layout model. [s13]
- Weights, layout model alone: https://huggingface.co/PaddlePaddle/PP-DocLayoutV2 , model card `license: apache-2.0`, not gated. [s14]
- The Hugging Face model card of PaddleOCR-VL names a newer version (`new_version: PaddlePaddle/PaddleOCR-VL-1.6`). [s13]
- No code card written by this lead; `check_code` proposed in `leads/inbox/L-000012-1.json` (target `code/paddlepaddle-paddleocr`). [s12]

## Limitations stated by authors
- The paper has no limitations section and the word "limitation" is not used about the method itself. [s11]
- The authors attribute the lower English Table TEDS on OmniDocBench v1.0 (88.0) to "typo-related annotation errors in OmniDocBench v1.0". [s6]
- Chart recognition is evaluated on an in-house set only, because the authors judge public chart test sets too small, imbalanced and poorly annotated. [s9]

## Open questions
- Layout detection accuracy of PP-DocLayoutV2 in isolation (mAP on any public set) is not reported. [s11]
- The layout class list, detector backbone/size, input resolution and parameter count of PP-DocLayoutV2 are not stated in the paper. [s3] [s4]
- The composition and availability of the 20,000-sample layout training set are not stated. [s4]
- No ablation separates the contribution of the layout stage from the VLM in the end-to-end scores. [s11]
- How a predicted layout class is mapped to one of the four VLM task instructions, and how the reading order is used when the Markdown is assembled, is not described. [s3]
- Sec. 4.1 cites OmniDocBench v1.5 as reference [2] (the MinerU2.5 paper) while the Table 2 caption cites [16] (the OmniDocBench paper); which evaluation code version produced the PaddleOCR-VL row is not stated. [s5]

## Leads raised
- `leads/inbox/L-000012-1.json`: `check_code` code/paddlepaddle-paddleocr. [s12]
- `leads/inbox/L-000012-2.json`: `chase_refs` paper/arxiv-2510.14528 (section-12 seed for B6). [s1]
- `leads/inbox/L-000012-3.json`: `read_paper` PaddleOCR-VL-1.5, arXiv 2601.21957 (found by arXiv API title search; not read). [s15]
- `leads/inbox/L-000012-4.json`: `read_paper` PaddleOCR-VL-1.6, arXiv 2606.03264 (the `new_version` on the model card; found by arXiv API title search; not read). [s13] [s15]
- `leads/inbox/L-000012-5.json`: `read_paper` LayoutReader, reference [19], the reading-order model the paper compares itself to in words. [s3]
- `leads/inbox/L-000012-6.json`: `read_paper` Relation DETR, reference [18], source of the geometric bias in the ordering network. [s3]
- `leads/inbox/L-000012-7.json`: `read_paper` olmOCR, reference [12], source of olmOCR-Bench. [s7]
