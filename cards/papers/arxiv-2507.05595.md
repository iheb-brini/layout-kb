---
id: paper/arxiv-2507.05595
type: paper
title: PaddleOCR 3.0 Technical Report
aliases: ["PaddleOCR 3.0"]
blocks: [B3, B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2507.05595v1            # s1
    where: "Title page, author list, Abstract, p. 1; arXiv API entry (published 2025-07-08, v1 only), read 2026-12-19"
  - url: https://arxiv.org/abs/2507.05595v1            # s2
    where: "Sec. 1 Introduction, 'PaddleOCR 1.x & 2.x' and 'PaddleOCR 3.0' paragraphs, p. 3"
  - url: https://arxiv.org/abs/2507.05595v1            # s3
    where: "Sec. 2.1 PP-OCRv5, first paragraph and Figure 3, p. 5"
  - url: https://arxiv.org/abs/2507.05595v1            # s4
    where: "Sec. 2.1, items 1-4 (preprocessing, text detection, text line orientation, recognition), p. 6"
  - url: https://arxiv.org/abs/2507.05595v1            # s5
    where: "Sec. 2.1, contributions 2-3 and the 17-scenario evaluation, Figure 7, pp. 7-8"
  - url: https://arxiv.org/abs/2507.05595v1            # s6
    where: "Sec. 2.2 PP-StructureV3, Figure 8 and items 1-3, p. 9"
  - url: https://arxiv.org/abs/2507.05595v1            # s7
    where: "Sec. 2.2 items 4-5 and the evaluation paragraph, pp. 10-11; Table 1 'Comprehensive evaluation of document parsing methods on OmniDocBench', p. 10"
  - url: https://arxiv.org/abs/2507.05595v1            # s8
    where: "Sec. 2.3 PP-ChatOCRv4, pp. 11-12; Sec. 3 Codebase and Figure 10, pp. 13-15; Sec. 4 Deployment, pp. 15-17"
  - url: https://arxiv.org/abs/2507.05595v1            # s9
    where: "Sec. 5 Conclusion, p. 17; full text of v1 PDF, pp. 1-24, read 2026-12-19 (no section on limitations)"
  - url: https://github.com/PaddlePaddle/PaddleOCR     # s10
    where: "repository named on the title page as 'Source Code'; GitHub API: licence Apache-2.0, read 2026-12-19"
  - url: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det   # s11
    where: "HF API (sha ca867c897ecbca8873081573a802ad70d499cb94): cardData.license apache-2.0, gated false; read 2026-12-19"
links:
  - method/pp-ocrv5-det
  - method/pp-doclayout
  - method/xy-cut
  - dataset/omnidocbench
  - code/paddlepaddle-paddleocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report of PaddleOCR 3.0, an Apache-licensed open-source OCR and document-parsing toolkit by the PaddlePaddle Team at Baidu (Cheng Cui, Ting Sun, … Yanjun Ma; 19 authors). [s1]
- It presents three solutions: PP-OCRv5 (multilingual text recognition), PP-StructureV3 (hierarchical document parsing) and PP-ChatOCRv4 (key information extraction). [s1]
- The authors state that these models have fewer than 100 million parameters. [s1]
- It also describes the codebase: training toolkit, inference library built on PaddleX 3.0, serving, on-device deployment and an MCP server. [s8]
- arXiv v1, 8 July 2025. [s1]

## Task(s) addressed
- B3: text-line detection, through the PP-OCRv5 detector (`method/pp-ocrv5-det`). [s4]
- B6: the layout stage of a pipeline parser (PP-StructureV3). Its components are layout detection (PP-DocLayout-plus), a layout region detection model for multi-article pages, and reading order via an improved X-Y Cut. [s6] [s7]
- Out of scope, noted only: text recognition (PP-OCRv5_rec), formula and chart recognition, seal recognition, and key information extraction (PP-ChatOCRv4). [s4] [s7] [s8]

## Method
- PP-OCRv5 pipeline: optional image preprocessing → text detection → text line orientation classification → text recognition. [s3]
- Optional preprocessing in PP-OCRv5: PP-LCNet orientation classifier and UVDoc-based unwarping. [s4]
- Server and mobile variants; the report means the server version unless it says otherwise. [s3]
- Text detection (`method/pp-ocrv5-det`): PP-HGNetV2 backbone with distillation from a GOT-OCR2.0 visual encoder. [s4]
- The detector adds new augmentations and hard-case mining, and keeps PFHead and DSR from PP-OCRv4. [s4]
- PP-StructureV3 has five modules: preprocessing, OCR (PP-OCRv5 with preprocessing disabled), layout analysis, document item recognition, and post-processing. [s6]
- PP-StructureV3 layout detection is PP-DocLayout-plus, an optimised version of PP-DocLayout (`method/pp-doclayout`). [s6]
- PP-StructureV3 reconstructs reading order with an improved X-Y Cut (`method/xy-cut`). [s7]

## Datasets used
- PP-OCRv5 is evaluated on a self-built set (Simplified and Traditional Chinese, Pinyin, English, Japanese) over 17 scenarios. The set is not released and its size is not given. [s5]
- PP-StructureV3 is evaluated on OmniDocBench (`dataset/omnidocbench`); Table 1 does not state the version or split. [s7]
- No training-data sizes are given for the detector. [s4] [s9]

## Reported results
- Table 1 (OmniDocBench, Overall Edit, lower is better): PP-StructureV3 scores EN 0.145 and ZH 0.206. Both rows are in `results/inbox/L-000186.csv`. [s7]
- Not recorded: the Table 1 rows for the other 18 systems, which are comparison baselines rather than this report's method. [s7]
- Not recorded: Figure 1/7 (end-to-end OCR, 1 − edit distance, out of scope) and Table 2 (key information extraction, out of scope). [s5] [s8]
- The report gives no detection-only accuracy for PP-OCRv5_det. [s9]

## Code and weights
- Code: https://github.com/PaddlePaddle/PaddleOCR (`code/paddlepaddle-paddleocr`), licence Apache-2.0. [s10]
- Weights, detector: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det, apache-2.0, not gated. [s11]
- Models and demo hub named on the title page: https://huggingface.co/PaddlePaddle. [s1]

## Limitations stated by authors
- None; the report has no limitations section. [s9]
- The only stated weakness of PP-OCRv5 is that it is slightly behind multimodal solutions on handwritten English recognition, which is out of scope here. [s5]

## Leads raised
- `leads/inbox/L-000186-1.json`: `read_paper` "Real-time Scene Text Detection with Differentiable Binarization" (arXiv 1911.08947). It defines the DB algorithm named in the official PP-OCRv5 detector config; the report does not cite it. [s4]
- Not proposed, already in leads/queue.jsonl: `check_code` for the repository (L-000349) and a B6 `read_paper` of this report (L-000355). [s10]
