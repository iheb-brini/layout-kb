---
id: method/paddleocr-vl-1-5
type: method
title: PaddleOCR-VL-1.5
aliases: ["PaddleOCR-VL 1.5", "PaddleOCR-VL-1.5-0.9B (name of the VLM stage alone)"]
blocks: [B6, B8]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2601.21957v2            # s1
    where: "Abstract p. 1; Sec. 1 Introduction, pp. 3-4"
  - url: https://arxiv.org/abs/2601.21957v2            # s2
    where: "Sec. 2.1 Architecture, Figure 2, pp. 4-5"
  - url: https://arxiv.org/abs/2601.21957v2            # s3
    where: "Sec. 2.1.2 and 2.2.2, Table 1, Eq. (3), pp. 6-8"
  - url: https://arxiv.org/abs/2601.21957v2            # s4
    where: "Sec. 4.1, Table 2, p. 12"
  - url: https://arxiv.org/abs/2601.21957v2            # s5
    where: "Sec. 4.1, Table 3, p. 13; Appendix B Tables A2-A6, pp. 20-22"
  - url: https://arxiv.org/abs/2601.21957v2            # s6
    where: "Sec. 4.3 Inference Performance, Table 6, pp. 14-15"
  - url: https://arxiv.org/abs/2601.21957v2            # s7
    where: "Appendix D, Table A8, p. 24"
  - url: https://arxiv.org/abs/2601.21957v2            # s8
    where: "Full text of v2 PDF, pp. 1-46, read 2026-12-19 (no mAP or standalone layout score; no layout-stage ablation)"
  - url: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5   # s9
    where: "HF API models/PaddlePaddle/PaddleOCR-VL-1.5 (sha c58f4eb0888f3eef2be7a5e9b093476b27f4af51): cardData.license apache-2.0, gated false, model.safetensors 1,917,255,968 bytes; read 2026-12-19"
  - url: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3     # s10
    where: "HF API models/PaddlePaddle/PP-DocLayoutV3 (sha 241f8bdfc77a7c7bee915a5057aaee58c235a8d3): cardData.license apache-2.0, gated false, inference.pdiparams 130,806,572 bytes; read 2026-12-19"
  - url: https://arxiv.org/abs/2601.21957v2            # s11
    where: "Title page, p. 1 (Source Code and Models links)"
  - url: results/results.csv                            # s12
    where: "s12: rows with method = method/paddleocr-vl-1-5, read 2026-12-19: reproduced r-1381..r-1388 (runs/20261219-experimenter-paddleocr-vl-1-5-textbite-subset150-zeroshot, -textbite-zeroshot-full, -horae-lsv2-zeroshot, -omnidocbench-layout) and r-1929..r-1931 (runs/20261219-experimenter-paddleocr-vl-1-5-doclaynet-zeroshot); reported from this report r-1903..r-1922; secondary reported r-0905..r-0908 (survey arXiv 2410.21169 Table 2) and r-1584 (OmniDocBench README); merged by curator L-000414"
links:
  - paper/arxiv-2601.21957
  - method/paddleocr-vl
  - method/pp-doclayoutv3
  - method/pp-doclayoutv2
  - dataset/omnidocbench-v1-5
  - dataset/real5-omnidocbench
  - dataset/textbite
  - dataset/horae-lsv2
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/teds-s
  - metric/coco-map
  - metric/coco-ap50
  - code/paddlepaddle-paddleocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A two-stage document parser from the PaddlePaddle Team (Baidu), successor of PaddleOCR-VL (`method/paddleocr-vl`). [s1] [s2]
- Stage 1, PP-DocLayoutV3 (`method/pp-doclayoutv3`): layout analysis with multi-point regions and reading order. [s2]
- Stage 2, PaddleOCR-VL-1.5-0.9B: recognition of each localised element (text, tables, formulas, charts, seals; out of scope here, noted only). [s2] [s3]
- A post-processing step assembles the outputs into Markdown and JSON, with cross-page table merging and heading hierarchy refinement. [s2]
- A second mode, text spotting, runs the VLM alone on the page to output text with 4-point locations. [s2] [s3]

## Paradigm
- generative/VLM for element recognition, with a separate detection model (RT-DETR-based) for layout and reading order; a pipeline of two models. [s2]

## Inputs / outputs
- Input: document page image; for PDFs the pipeline first converts pages to images. [s6]
- Layout stage output: class label, box, pixel mask / multi-point region, and reading order per element. [s2]
- VLM stage input: the regions from stage 1; Figure 2 shows them cropped and "fill to box" before recognition. [s2]
- Final output: Markdown and JSON. [s2]

## Key idea (≤5 lines)
- What changed from PaddleOCR-VL: the layout model moves from rectangular detection plus a separate pointer network (PP-DocLayoutV2) to one model that outputs masks and order together (PP-DocLayoutV3). [s1] [s2]
- Aim stated by the authors: robustness to skew, warping, screen photography and uneven lighting, where earlier parsers trained on clean or digital-born pages fail. [s1]
- The VLM keeps the PaddleOCR-VL-0.9B design (NaViT-style encoder, MLP connector, ERNIE-4.5-0.3B); pre-training data grows from 29M to 46M image-text pairs; post-training adds seal recognition and text spotting, then a GRPO reinforcement-learning stage. [s3]
- Text spotting encodes each text instance as text followed by eight location tokens from a vocabulary `<LOC_0>` to `<LOC_1000>`. [s3]

## Reported results
- Rows from the report (all `kind: reported`, whole pipeline) are r-1903 to r-1922 in `results/results.csv` (r-1923 to r-1928 are the PaddleOCR-VL rows of Table 3). [s4] [s5] [s12]
- OmniDocBench v1.5, 1,355 pages: Overall 94.50; Table TEDS 92.76; Table TEDS-S 95.79; Reading Order Edit 0.042 (Table 2). [s4]
- Real5-OmniDocBench: Overall 92.05; Scanning 93.43, Warping 91.25, Screen Photography 91.76, Illumination 92.16, Skew 91.66 (Table 3). [s5]
- Same benchmark, PaddleOCR-VL: Overall 85.54, Skew 77.47 (Table 3). [s5]
- The report gives no standalone layout score (mAP) for the layout stage and no ablation that swaps it. [s8]
- Our reproduced rows, layout stage only (PP-DocLayoutV3 boxes, VLM not run): r-1381 to r-1388 (TextBite, HORAE-LSv2, OmniDocBench v1.5; COCO mAP and AP50) and r-1929 to r-1931 (DocLayNet test, mapped and class-agnostic) in `results/results.csv`; see those rows for runs and conditions. [s12]
- Secondary copies of the OmniDocBench v1.5 numbers: r-0905 to r-0908 (survey arXiv 2410.21169) and r-1584 (OmniDocBench README leaderboard). [s12]

## Code / weights
- Code: https://github.com/PaddlePaddle/PaddleOCR, linked from the report title page (`code/paddlepaddle-paddleocr`). [s11]
- VLM weights: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5, licence apache-2.0 (model card metadata), not gated, `model.safetensors` 1,917,255,968 bytes. [s9]
- Layout weights: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3, licence apache-2.0 (model card metadata), not gated. [s10]

## Compute
- Parameters: "0.9B" as listed in Table 2 (whole model as named; the layout model's own parameter count is not given). [s4] [s8]
- End-to-end, OmniDocBench v1.5, one NVIDIA A100, PDFs in batches of 512, PDF rendering included: 1.4335 pages/s and 944.4 s total (FastDeploy v2.3); 1.1433 pages/s (vLLM v0.10.2); 1.0091 pages/s (SGLang v0.5.2). [s6]
- Appendix D (pages rendered at 72 DPI, dataset not restated): A100 FastDeploy 2.0160 pages/s at 62.1 GB average VRAM; RTX 3060 vLLM 0.5351 pages/s at 11.8 GB. [s7]
- The Table 6 and Table A8 A100 FastDeploy figures differ (1.4335 vs 2.0160 pages/s); the report does not explain the difference. [s6] [s7]
- Speed and memory of the layout stage alone are not reported. [s8]
