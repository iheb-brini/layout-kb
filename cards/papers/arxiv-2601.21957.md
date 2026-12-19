---
id: paper/arxiv-2601.21957
type: paper
title: "PaddleOCR-VL-1.5: Towards a Multi-Task 0.9B VLM for Robust In-the-Wild Document Parsing"
aliases: ["PaddleOCR-VL-1.5 technical report"]
blocks: [B6, B8]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2601.21957v2            # s1
    where: "Title page and Abstract, p. 1; arXiv abs page submission history (v1 2026-01-29, v2 2026-04-03), read 2026-12-19"
  - url: https://arxiv.org/abs/2601.21957v2            # s2
    where: "Sec. 1 Introduction, pp. 3-4"
  - url: https://arxiv.org/abs/2601.21957v2            # s3
    where: "Sec. 2.1 Architecture and 2.1.1 PP-DocLayoutV3, Figure 2 and Figure 3, Eq. (1)-(2), pp. 4-6"
  - url: https://arxiv.org/abs/2601.21957v2            # s4
    where: "Sec. 2.1.2 and 2.2.2, Table 1, Eq. (3), pp. 6-8"
  - url: https://arxiv.org/abs/2601.21957v2            # s5
    where: "Sec. 2.2.1 Layout Analysis (training), p. 7"
  - url: https://arxiv.org/abs/2601.21957v2            # s6
    where: "Sec. 3.1 Layout Analysis (dataset), p. 9"
  - url: https://arxiv.org/abs/2601.21957v2            # s7
    where: "Sec. 4.1 'OmniDocBench v1.5', pp. 11-12, Table 2 p. 12 and its caption"
  - url: https://arxiv.org/abs/2601.21957v2            # s8
    where: "Sec. 4.1 'Real5-OmniDocBench', pp. 12-13, Figure 4 and Table 3 p. 13"
  - url: https://arxiv.org/abs/2601.21957v2            # s9
    where: "Appendix B, Tables A2-A6, pp. 20-22"
  - url: https://arxiv.org/abs/2601.21957v2            # s10
    where: "Sec. 4.2 Tables 4-5 p. 14; Sec. 4.3 Table 6 p. 15; Appendix D Table A8 p. 24"
  - url: https://arxiv.org/abs/2601.21957v2            # s11
    where: "Appendix A Table A1 p. 19; Appendix E.2 Figures A6-A10 pp. 31-35"
  - url: https://arxiv.org/abs/2601.21957v2            # s12
    where: "Full text of v2 PDF, pp. 1-46, read page by page on 2026-12-19 (no section titled Limitations; no mAP table for the layout model)"
  - url: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5   # s13
    where: "HF API models/PaddlePaddle/PaddleOCR-VL-1.5 (sha c58f4eb0888f3eef2be7a5e9b093476b27f4af51): cardData.license apache-2.0, gated false, model.safetensors 1,917,255,968 bytes; read 2026-12-19"
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3     # s14
    where: "HF API models/PaddlePaddle/PP-DocLayoutV3 (sha 241f8bdfc77a7c7bee915a5057aaee58c235a8d3): cardData.license apache-2.0, gated false, inference.pdiparams 130,806,572 bytes; read 2026-12-19"
  - url: https://arxiv.org/abs/2601.21957v2            # s15
    where: "References [2], [9], [13], [14], [16], [36], pp. 16-18"
links:
  - method/paddleocr-vl-1-5
  - method/pp-doclayoutv3
  - method/paddleocr-vl
  - method/pp-doclayoutv2
  - method/pp-doclayout
  - method/rt-detr
  - dataset/omnidocbench-v1-5
  - dataset/real5-omnidocbench
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/teds-s
  - code/paddlepaddle-paddleocr
  - paper/arxiv-2510.14528
  - paper/arxiv-2603.04205
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report of PaddleOCR-VL-1.5, PaddlePaddle Team, Baidu Inc.; arXiv v1 2026-01-29, v2 2026-04-03 (v2 read here). [s1]
- Successor of PaddleOCR-VL: same two-stage design, with the layout model upgraded from PP-DocLayoutV2 to PP-DocLayoutV3 and the 0.9B VLM retrained. [s2] [s3]
- PP-DocLayoutV3 predicts multi-point (mask/polygon) regions and reading order in one forward pass, aimed at skewed, warped and photographed pages. [s2] [s3]
- Introduces Real5-OmniDocBench, a re-capture of OmniDocBench v1.5 under five physical conditions. [s2] [s8]
- Reports OmniDocBench v1.5 Overall 94.50 and Real5-OmniDocBench Overall 92.05. [s7] [s8]

## Task(s) addressed
- B6: layout stage inside a VLM document parser (layout detection, classification and reading order), plus end-to-end page parsing to Markdown/JSON. [s3]
- B8: robustness of document parsing to scanning, warping, screen photography, illumination and skew. [s8]
- Out of scope, noted only: element recognition (text, tables, formulas, charts), seal recognition and text spotting by the VLM. [s4] [s10]

## Method
- `method/paddleocr-vl-1-5`: the whole two-stage parser. [s3]
- `method/pp-doclayoutv3`: the layout stage, RT-DETR-based with a mask head and a reading-order head in the decoder. [s3]
- Predecessors: `method/paddleocr-vl` and `method/pp-doclayoutv2` (reference [9]); PP-DocLayoutV3 is initialised from PP-DocLayout_plus-L (reference [13], `method/pp-doclayout`). [s5] [s15]

## Datasets used
- `dataset/omnidocbench-v1-5` (evaluation only): described as v1.0 plus 374 new documents, 1,355 pages in total; formulas scored with CDM; Overall is "a weighted combination of the metrics for text, formulas, and tables". [s7]
- `dataset/real5-omnidocbench` (evaluation only, introduced here): five scenarios built from OmniDocBench v1.5 with one-to-one correspondence to its ground truth. [s8]
- Layout training data (in-house, not released as far as the report says): over 38k manually annotated document images, 25 categories, element boxes and reading order. [s5] [s6]
- In-house test sets (text spotting, 9 dimensions; 300-image seal set) are not public as far as the report says. [s10]

## Reported results
| Dataset | Split | Metric | Value | Source |
| --- | --- | --- | --- | --- |
| OmniDocBench v1.5 | all (1,355 pages) | Overall (higher is better) | 94.50 | Table 2, p. 12 [s7] |
| OmniDocBench v1.5 | all (1,355 pages) | Table TEDS | 92.76 | Table 2, p. 12 [s7] |
| OmniDocBench v1.5 | all (1,355 pages) | Table TEDS-S | 95.79 | Table 2, p. 12 [s7] |
| OmniDocBench v1.5 | all (1,355 pages) | Reading Order Edit (lower is better) | 0.042 | Table 2, p. 12 [s7] |
| Real5-OmniDocBench | all five scenarios | Overall | 92.05 | Table 3, p. 13 [s8] |
| Real5-OmniDocBench | Scanning / Warping / Screen Photography / Illumination / Skew | Overall | 93.43 / 91.25 / 91.76 / 92.16 / 91.66 | Table 3, p. 13 [s8] |
| Real5-OmniDocBench | Scanning / Warping / Screen Photography / Illumination / Skew | Reading Order Edit | 0.045 / 0.063 / 0.059 / 0.051 / 0.061 | Tables A2-A6, pp. 20-22 [s9] |
| Real5-OmniDocBench | Scanning / Warping / Screen Photography / Illumination / Skew | Table TEDS | 90.97 / 88.10 / 89.38 / 89.33 / 88.69 | Tables A2-A6, pp. 20-22 [s9] |
- PaddleOCR-VL (v1) on Real5-OmniDocBench, same Table 3: Overall 85.54; Scanning 92.11, Warping 85.97, Screen Photography 82.54, Illumination 89.61, Skew 77.47; also written as rows. [s8]
- Not recorded as rows (out of scope): OmniDocBench v1.5 Text Edit 0.035 and Formula CDM 94.21; Real5 Text Edit and Formula CDM per scenario; text spotting Overall 0.8621 (in-house, Table 4); seal NED 0.138 (in-house, Table 5). [s7] [s9] [s10]
- Table 2 caption: other rows are copied from the official OmniDocBench leaderboard, while Gemini-3 Pro, GPT-5.2, Qwen3-VL-235B-A22B-Instruct and PaddleOCR-VL-1.5 "were evaluated independently". [s7]
- The report has no standalone layout-detection score (no mAP) for PP-DocLayoutV3 and no ablation of the layout stage. [s12]

## Code and weights
- Code: https://github.com/PaddlePaddle/PaddleOCR, named on the title page (`code/paddlepaddle-paddleocr`). [s1]
- VLM weights: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5, licence apache-2.0 in the model card metadata, not gated. [s13]
- Layout weights: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3, licence apache-2.0 in the model card metadata, not gated. [s14]

## Limitations stated by authors
- No limitations section; Appendix D says the hardware throughput figures were measured without extensive tuning and "should be regarded as conservative". [s10] [s12]
- Table A1 rates the v1.5 layout analysis 4 of 5 stars and heading hierarchy 3 of 5, and says the stars show only relative performance between versions, not absolute accuracy. [s11]

## Notes
- Text of Sec. 4.1 cites OmniDocBench v1.5 as [2] (the MinerU2.5 paper), while Sec. 1 and the Table 2 caption cite [14] (the OmniDocBench paper); the evaluation code version is not stated. [s7] [s15]
- Sec. 4.1 says the gain over PaddleOCR-VL in reading order is "0.1%"; Table 2 prints Reading Order Edit 0.043 for PaddleOCR-VL and 0.042 for PaddleOCR-VL-1.5. [s7]
- Appendix B footnote gives the dataset location https://huggingface.co/datasets/PaddlePaddle/Real5-OmniDocBench; reference [36] is the separate Real5-OmniDocBench paper, arXiv 2603.04205. [s9] [s15]
- Appendix E.2 shows qualitative layout outputs on warped, screen-photographed, skewed and badly lit pages, and on CAD drawings, comics and a stamped form (Figure A10); no scores are attached. [s11]

## Leads raised
- `leads/inbox/L-000348-1.json`: `chase_refs` for `paper/arxiv-2601.21957`. [s15]
- `leads/inbox/L-000348-2.json`: `read_paper` HunyuanOCR technical report, arXiv 2511.19575 (reference [12]). [s15]
- Not proposed (already in the queue): `check_code` `code/paddlepaddle-paddleocr` (L-000349), `read_paper` Real5-OmniDocBench `paper/arxiv-2603.04205` (L-000403). [s15]
