---
id: method/surya
type: method
title: "Surya text-line detector (surya-ocr DetectionPredictor)"
aliases: ["Surya", "surya-ocr", "surya_detect", "DetectionPredictor", "Surya text detection"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s1
    where: "README at tag v0.17.1 (commit 411fb189, release 2026-01-31), lines 1-12 (task list) and 588-599 (Citation: @misc, GitHub repository); read 2026-12-19"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s2
    where: "README v0.17.1, section 'Text line detection', lines 149-175 (surya_detect output: bbox, polygon of 4 points, confidence, vertical_lines; DETECTOR_BATCH_SIZE 440MB per item, default 36 ~16GB)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s3
    where: "README v0.17.1, section 'Training', line 552 (detector trained from scratch, modified EfficientViT for semantic segmentation, 4x A6000 for 3 days); section 'Thanks', lines 579-584 (Segformer, EfficientViT, CRAFT)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s4
    where: "README v0.17.1, section 'Benchmarks > Text line detection', lines 394-420 (table: surya time per page 0.094452 s, precision 0.835857, recall 0.960807; A10 GPU; coverage methodology, match at coverage >= 0.5)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s5
    where: "README v0.17.1, section 'Limitations', lines 339-344, and 'Troubleshooting', lines 348-352 (DETECTOR_BLANK_THRESHOLD / DETECTOR_TEXT_THRESHOLD, 2048px width advice)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s6
    where: "README v0.17.1, section 'Compilation', lines 321-337 (A10: detection 0.108808 s/page, compiled 0.10521 s/page)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/README.md   # s7
    where: "README v0.17.1, section 'Commercial usage', line 62 (weights: modified AI Pubs Open Rail-M; code: GPL)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/surya/settings.py   # s8
    where: "lines 54-76: DETECTOR_MODEL_CHECKPOINT 's3://text_detection/2025_05_07', DETECTOR_IMAGE_CHUNK_HEIGHT 1400, DETECTOR_TEXT_THRESHOLD 0.6, DETECTOR_BLANK_THRESHOLD 0.35, DETECTOR_BOX_Y_EXPAND_MARGIN 0.05; line 20 S3_BASE_URL https://models.datalab.to; line 55 comment 'Defaults to 2 for CPU/MPS, 32 otherwise'"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/surya/detection/model/config.py   # s9
    where: "class EfficientViTConfig, lines 6-53 (model_type 'efficientvit', num_classes 2, widths (32,64,128,256,512), depths (1,1,1,6,6), decoder_hidden_size 512)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/surya/detection/heatmap.py   # s10
    where: "get_dynamic_thresholds lines 13-23; detect_boxes lines 26-110 (comment 'From CRAFT ... Modified'; connectedComponentsWithStats on map > low_text, component kept if its max > text_threshold, dilation, cv2.minAreaRect, 4-point clockwise box, confidence normalised by page max); parallel_get_boxes lines 142-160 (heatmap and affinity map; boxes expanded vertically unless height >= 3x width)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/surya/detection/__init__.py   # s11
    where: "DetectionPredictor.prepare_image lines 50-62 (thumbnail then resize to processor size); batch_detection lines 64-151 (images split into vertical chunks of processor height, heatmaps stacked back)"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/MODEL_LICENSE   # s12
    where: "lines 1-4: 'AI PUBS OPEN RAIL-M LICENSE (MODIFIED) Version 0.1, March 2, 2023 (Modified)'; LICENSE at the same commit is GNU GPL v3"
  - url: https://github.com/datalab-to/surya/blob/2b5782bf7b671eaf745283e76bb1b8524a52e1ea/README.md   # s13
    where: "README on master at commit 2b5782bf (2026-12-17), section 'License', lines 282-295: code Apache 2.0, weights modified OpenRAIL-M on Hugging Face datalab-to/surya-ocr-2.5; read 2026-12-19"
  - url: results/results.csv   # s14
    where: "rows r-0434..r-0441, r-0544, r-0549, r-0576 (method/surya, kind reproduced, experiment E-B3-06); read 2026-12-19"
  - url: runs/20261211-experimenter-surya-arams-zeroshot/config.yaml   # s15
    where: "keys method_description (surya-ocr 0.17.1 DetectionPredictor), weights (s3://text_detection/2025_05_07, models.datalab.to), surya_detector_batch_size 36"
  - url: https://github.com/datalab-to/surya/blob/411fb1895a02ed629928d5ae59df96f44ac9dc41/CITATION.cff   # s16
    where: "whole file: title 'Surya: A lightweight framework for analyzing documents and PDFs at scale', authors Vikas Paruchuri and Datalab Team, date-released 2025-05-13, version 0.14.0"
links:
  - code/datalab-to-surya
  - metric/cbad-f-value
  - metric/line-iou
  - metric/line-f-measure
  - dataset/arams-28k
  - dataset/badam
  - dataset/muharaf
  - dataset/vml-ahte
  - dataset/rasm-2018
  - dataset/vml-moc
  - dataset/agapet
  - dataset/transcriboquest-2025
  - dataset/openiti-makhzan
  - dataset/doclaynet
  - dataset/publaynet
  - dataset/fintabnet
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Surya is an open document OCR toolkit by Datalab: OCR, line-level text detection, layout analysis, reading order, table recognition and LaTeX OCR. [s1]
- This card covers its line-level text detector (`surya_detect`, Python class `DetectionPredictor`), the part used by every `method/surya` row in this KB. [s2] [s14]
- No paper introduces Surya; the authors ask users to cite the GitHub repository (@misc, "GitHub repository"). [s1]
- CITATION.cff at v0.17.1 gives authors Vikas Paruchuri and Datalab Team, date-released 2025-05-13, version 0.14.0. [s16]
- The repository's own README also lists layout, reading-order and table models; this card records their README benchmarks but does not describe them. [s1]

## Paradigm
- detection: segmentation-based (per-pixel heatmap, then connected components to boxes). [s3] [s10]
- The README says the detector was "trained from scratch using a modified efficientvit architecture for semantic segmentation". [s3]
- The box extraction code is marked as taken from CRAFT and modified. [s10]

## Inputs / outputs
- Input: a page image or a PDF (CLI accepts an image, PDF or folder). [s2]
- The image is thumbnailed and resized to the processor size; tall images are split into vertical chunks of the processor height and the heatmaps stacked back. [s11]
- The processor's input size comes from the checkpoint; it was not read for this card (see Open questions). [s11]
- Output per page: `bboxes`, each with an axis-aligned `bbox`, a 4-point `polygon` clockwise from top-left, and a `confidence` in 0-1; plus `vertical_lines`. [s2]
- README limitations: built for document images, not photos; for printed text, not handwriting ("though it may work on some handwriting"); the detector "has trained itself to ignore advertisements". [s5]
- Lines are returned as quadrilaterals, not baselines; cBAD scores in this KB derive baselines from these polygons (lower-quarter rule). [s2] [s14]

## Key idea (≤5 lines)
- Model: EfficientViT config, 2 output maps (`num_classes` 2), encoder widths (32, 64, 128, 256, 512), depths (1, 1, 1, 6, 6), decoder hidden size 512. [s9]
- The two maps are a text heatmap and an affinity map; boxes come from the heatmap only. [s10]
- Post-processing: threshold at `low_text` (blank threshold, default 0.35), connected components (4-connectivity), keep components whose max exceeds the text threshold (default 0.6), dilate, take a minimum-area rotated rectangle. [s8] [s10]
- Both thresholds are scaled per page by the mean of the top 10 % heatmap pixels; boxes are then expanded vertically by 5 % unless they are tall and narrow. [s8] [s10]
- Detection weights default to checkpoint `s3://text_detection/2025_05_07`, served from models.datalab.to. [s8]

## Reported results
- README benchmark (A10 GPU, `vikp/doclaynet_bench` sample): precision 0.835857, recall 0.960807, 0.094452 s per page; Tesseract 0.631498 / 0.997694. [s4]
- These are coverage-based, not IoU: a box matches at coverage ≥ 0.5, with a penalty for double coverage. [s4]
- The README does not say which detector checkpoint produced these numbers. [s4]
- Rows are in `results/inbox/L-000187.csv` together with the README layout, reading-order and table numbers. [s4]
- Reproduced in this KB, zero-shot cBAD / line metrics on historical and Arabic-script pages, experiment E-B3-06: r-0434, r-0435, r-0436, r-0437, r-0438, r-0439, r-0440, r-0441, r-0544, r-0549, r-0576. [s14]
- In all of these runs baselines for cBAD were derived from the predicted polygons by a lower-quarter rule, so the cBAD numbers also measure that rule. [s14]
- Runs used surya-ocr 0.17.1 `DetectionPredictor` with checkpoint `s3://text_detection/2025_05_07` and batch size 36. [s15]

## Code / weights
- Code: https://github.com/datalab-to/surya (formerly VikParuchuri/surya), PyPI `surya-ocr`; code card `code/datalab-to-surya` not yet written. [s1] [s2]
- Licence at v0.17.1: code GNU GPL v3; weights "AI Pubs Open RAIL-M License (Modified)". [s7] [s12]
- The v0.17.1 README states the weights are free for research, personal use and startups under $2M funding/revenue. [s7]
- On master (2026-12-17) the code licence is Apache 2.0 and the weights limit is $5M; that README describes a newer model release (Hugging Face datalab-to/surya-ocr-2.5). [s13]
- Weights download automatically on first use from models.datalab.to. [s8]

## Compute
- Training (README): 4x A6000 for 3 days. [s3]
- Inference (README, A10): 0.108808 s per page, 0.10521 s compiled; the benchmark table gives 0.094452 s per page. [s4] [s6]
- GPU memory (README): 440 MB per batch item, default batch 36 uses about 16 GB. [s2]
- `settings.py` comment gives a different default batch size: 32 on GPU, 2 on CPU/MPS. [s8]
- The README gives no parameter count. [s1]

## Open questions
- Processor input size and parameter count of checkpoint text_detection/2025_05_07 (needs the checkpoint's config files; not downloaded).
- Training data of the detector: the README says only "a diverse set of images".
- Which checkpoint the README benchmark was run with.
- No paper card: no paper, report or DOI for Surya was found (arXiv search, OpenAlex); Semantic Scholar returned HTTP 429 twice and was not checked.
