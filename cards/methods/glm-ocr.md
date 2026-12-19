---
id: method/glm-ocr
type: method
title: GLM-OCR
aliases: ["GLM-OCR SDK", "glmocr", "zai-org/GLM-OCR"]
blocks: [B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2603.10910v2            # s1
    where: "Abstract and Figure 1, p. 1; Sec. 1 Introduction, p. 3"
  - url: https://arxiv.org/abs/2603.10910v2            # s2
    where: "Sec. 2.1 Model Overview, Figure 2, pp. 4-5; Sec. 2.2, Table 1, p. 6"
  - url: https://arxiv.org/abs/2603.10910v2            # s3
    where: "Table 4 (OmniDocBench v1.5), p. 8, row 'GLM-OCR'"
  - url: https://arxiv.org/abs/2603.10910v2            # s4
    where: "Sec. 4.1, pp. 8-9, Table 6, p. 9"
  - url: https://arxiv.org/abs/2603.10910v2            # s5
    where: "Sec. 6.1 Two-Stage Architectural Constraints, p. 13; References [7], p. 15; full-text search of the v2 PDF for 'mAP', 'threshold', 'GPU', 'A100' (2026-11-28)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/glmocr/config.yaml   # s6
    where: "config.yaml at commit 0288f96: maas lines 24-38; max_workers line 109; task_prompt_mapping lines 132-135; pdf_dpi line 138; layout block lines 176-310 (model_dir 180, threshold 183, use_polygon 205-211, layout_nms 214, layout_unclip_ratio 215-217, layout_merge_bboxes_mode 221-246, label_task_mapping 252-282, id2label 285-310)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/glmocr/layout/layout_detector.py   # s7
    where: "layout_detector.py at commit 0288f96: imports lines 11-14; model loading lines 80-83; process() lines 289-418 (label-to-task mapping and 'abandon' filter 382-388, box normalisation 389-393, region dict 405-414)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/glmocr/utils/layout_postprocess_utils.py   # s8
    where: "layout_postprocess_utils.py at commit 0288f96: apply_layout_postprocess lines 179-345 (order_seq read at 217, NMS call at 238, sort by order at 331-333)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/glmocr/postprocess/result_formatter.py   # s9
    where: "result_formatter.py at commit 0288f96: process() lines 143-200 (sort by 'index' at line 168)"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/glmocr/pipeline/_workers.py   # s10
    where: "_workers.py at commit 0288f96: region cropping lines 283-308; 'skip' regions lines 355-368"
  - url: https://github.com/zai-org/GLM-OCR/blob/0288f96bb9e78cb439883eaa725eeae90bd177c5/README.md   # s11
    where: "README.md at commit 0288f96: 'Option 2: Self-host' line 103; 'Modular Architecture' lines 283-292; 'License' lines 331-337; maas.enabled false commented '(default)' line 190; glmocr/config.py line 119 (MaaSApiConfig.enabled default) in the same commit"
  - url: https://huggingface.co/zai-org/GLM-OCR         # s12
    where: "Model card front matter (license: mit); Hub API /api/models/zai-org/GLM-OCR fields safetensors.total, usedStorage, gated; read 2026-11-28"
links:
  - paper/arxiv-2603.10910
  - method/pp-doclayout
  - method/pp-doclayoutv3
  - dataset/omnidocbench
  - dataset/omnidocbench-v1-5
  - metric/omnidocbench-overall
  - metric/reading-order-edit-distance
  - metric/teds
  - metric/teds-s
  - paper/arxiv-2601.21957
  - code/zai-org-glm-ocr
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Lines tagged [s1]-[s5] come from the paper (arXiv v2). Lines tagged [s6]-[s11] describe the released SDK at commit 0288f96 (last push 2026-10-14), read as source text only; nothing was run, and the paper does not say that its reported numbers used these defaults. [s5]

## What it is (≤5 lines)
- GLM-OCR is a document parser from Zhipu AI and Tsinghua University: a layout detector followed by a 0.9B vision-language model that recognises each detected region. [s1]
- The layout stage is PP-DocLayout-V3, an existing detector that the paper cites to the PaddleOCR-VL-1.5 report (arXiv 2601.21957); GLM-OCR adds no layout model of its own. [s1] [s5]
- The VLM is a 0.4B CogViT vision encoder plus a 0.5B GLM language decoder with Multi-Token Prediction heads (recognition side, out of scope, noted only). [s1]
- Outputs are Markdown and JSON for document parsing; a second task, key information extraction, sends the whole page to the VLM without the layout stage. [s2]

## Paradigm
- Two-stage pipeline: detection (PP-DocLayout-V3) for layout, then generative/VLM recognition per cropped region; the VLM itself does not output boxes in this pipeline. [s2]

## Inputs / outputs
- Input: a document page image; the paper also reports PDF input (Table 6). [s2] [s4]
- Layout stage output per the paper: "Detected Regions (text / formula / table)" from a "Layout Detector" and a "Region Cropper" (Figure 2). [s2]
- Final output: recognised content per region, merged in reading order into Markdown and JSON. [s2]
- SDK: PDF pages are rendered at 200 dpi by default (`pdf_dpi: 200`). [s6]
- SDK: each kept region is a dict with `index`, `label`, `score`, `bbox_2d` (x1, y1, x2, y2 scaled to 0-1000 of page width and height), `polygon` and `task_type`. [s7]

## Key idea (≤5 lines)
- Put an explicit layout module before a small VLM, because small models are "highly susceptible to hallucinations and repetitive generation" on complex layouts (Sec. 2.1, Motivation 1). [s2]
- Split the page into independent regions so they can be recognised in parallel (Sec. 2.1). [s2]
- A "Merge & Post Process" module restores the reading order and writes the structured output; the paper gives no algorithm for it. [s2]

## Layout stage as implemented in the released SDK
- Detector weights: default `model_dir: PaddlePaddle/PP-DocLayoutV3_safetensors`, a Hugging Face model id; the config comment says the `*_safetensors` variant is for Transformers and `PaddlePaddle/PP-DocLayoutV3` is a PaddleOCR export. [s6]
- Loading: `PPDocLayoutV3ImageProcessor` and `PPDocLayoutV3ForObjectDetection` from the `transformers` package, `from_pretrained(model_dir)`; the detector runs in-process, not through PaddlePaddle. [s7]
- Classes (25, `id2label`): abstract, algorithm, aside_text, chart, content, display_formula, doc_title, figure_title, footer, footer_image, footnote, formula_number, header, header_image, image, inline_formula, number, paragraph_title, reference, reference_content, seal, table, text, vertical_text, vision_footnote. [s6]
- Score threshold: 0.3 by default, with an optional per-class override (`threshold_by_class`). [s6]
- Post-processing defaults: `layout_nms: true`, `layout_unclip_ratio: [1.0, 1.0]`, and a per-class merge mode for nested boxes that is `large` for every class except class 18 (`reference`), which is `small`. [s6]
- NMS is called with `iou_same=0.6, iou_diff=0.98`. [s8]
- Label to recogniser task (`label_task_mapping`), text prompt: abstract, algorithm, content, doc_title, figure_title, paragraph_title, reference_content, text, vertical_text, vision_footnote, seal, formula_number. [s6]
- Label to recogniser task, table prompt: table; formula prompt: display_formula, inline_formula. [s6]
- Label to recogniser task, `skip` (region kept, not recognised): chart, image. [s6]
- Label to recogniser task, `abandon` (region discarded): header, footer, number, footnote, aside_text, reference, footer_image, header_image. [s6]
- Prompts sent with each crop: "Text Recognition:", "Table Recognition:", "Formula Recognition:". [s6]
- Cropping: by bounding box by default (`use_polygon: false`); with `use_polygon: true` the polygon from the detector masks out content outside the region, recommended in the config comment for rotated or staggered layouts. [s6] [s10]
- Reading order: the detector's post-processed output carries an `order_seq` value per box; boxes are sorted by it, kept regions are numbered in that order (`index`), and the result formatter sorts regions by `index`. [s7] [s8] [s9]
- The SDK therefore takes reading order from the layout model's output, not from the VLM. [s8] [s9]
- Parallelism: `max_workers: 32` parallel workers for region recognition by default. [s6]
- Default mode: `pipeline.maas.enabled: true`, which sends documents to a hosted API (`https://open.bigmodel.cn/api/paas/v4/layout_parsing`) and ignores the local `layout` and `ocr_api` settings; the local detector runs only when it is set to false. [s6] [s11]
- The README code comment calls `maas.enabled: false` "(default)", while `config.yaml` line 35 and `config.py` line 119 set it to true in the same commit. [s11]

## Reported results
- Rows r-0067 to r-0070 in `results/results.csv`: OmniDocBench v1.5 Overall 94.62, Reading Order Edit 0.044, Table TEDS 93.96, Table TEDS-S 96.39 (Table 4, p. 8). [s3]
- One more row from the bar chart: OmniDocBench v1.5 Table TEDS 93.5 (Figure 1, p. 1; row r-0071), which differs from the 93.96 in Table 4. [s1] [s3]
- All are end-to-end pipeline scores; the paper reports no layout detection score for the layout stage. [s5]

## Code / weights
- Code: `code/zai-org-glm-ocr` (card not yet written; `check_code` proposed in `leads/inbox/L-000019-1.json`), https://github.com/zai-org/GLM-OCR , "The Code of this repo is under Apache License 2.0". [s11]
- Weights: https://huggingface.co/zai-org/GLM-OCR , model card `license: mit`, not gated. [s12]
- Layout weights used by the SDK: `PaddlePaddle/PP-DocLayoutV3_safetensors`; the GLM-OCR README states PP-DocLayoutV3 "is licensed under the Apache License 2.0" (that model page was not opened by this lead). [s6] [s11]

## Compute
- Parameters as stated in the paper: 0.9B in total (0.4B CogViT encoder + 0.5B GLM decoder); the layout detector's size is not stated. [s1]
- Parameters as counted by the Hugging Face Hub for `zai-org/GLM-OCR`: `safetensors.total` = 1,325,258,240 (BF16); the paper does not explain the difference from 0.9B. [s12]
- Weights size on the Hub: `usedStorage` = 2,650,754,336 bytes. [s12]
- Speed, whole pipeline (Table 6): 0.67 pages/s for image input, 1.86 pages/s for PDF input, "single replica, single concurrency", parsing and Markdown export. [s4]
- Hardware, test documents and GPU memory for Table 6 are not stated. [s5]
- Decoding (out of scope, noted): trained to predict ten tokens per step, 5.2 tokens per decoding step on average at inference, "approximately 50% throughput improvement" (Sec. 1, p. 3). [s1]

## Open questions
- Layout detection accuracy of PP-DocLayout-V3 inside this pipeline is not reported. [s5]
- Whether the paper's OmniDocBench v1.5 scores used the SDK defaults above (threshold 0.3, box crops, abandon list) is not stated. [s5]
- The `abandon` list drops headers, footers, page numbers, footnotes and reference blocks before recognition; the paper does not discuss how this interacts with benchmark scoring. [s6]
