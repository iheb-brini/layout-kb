---
id: method/pp-ocrv5-det
type: method
title: PP-OCRv5 text detection (PP-OCRv5_server_det)
aliases: ["PP-OCRv5_det", "PP-OCRv5_server_det", "PP-OCRv5_mobile_det", "method/pp-ocrv5-det-quad", "PP-OCRv5 det"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2507.05595v1            # s1
    where: "Sec. 2.1 PP-OCRv5, first paragraph and Figure 3 (pipeline), p. 5"
  - url: https://arxiv.org/abs/2507.05595v1            # s2
    where: "Sec. 2.1, item '2. Text Detection Model', p. 6"
  - url: https://arxiv.org/abs/2507.05595v1            # s3
    where: "Sec. 2.2 PP-StructureV3, item '2. OCR', p. 9"
  - url: https://arxiv.org/abs/2507.05595v1            # s4
    where: "Sec. 4.1 High-Performance Inference, pp. 15-16"
  - url: https://arxiv.org/abs/2507.05595v1            # s5
    where: "Full text of v1 PDF, pp. 1-24, read 2026-12-19: no detection accuracy table, no parameter count for the detector, no limitations section"
  - url: https://github.com/PaddlePaddle/PaddleOCR/blob/7f159145bfc6856b3d54d6c8fad56ba1e149884b/configs/det/PP-OCRv5/PP-OCRv5_server_det.yml   # s6
    where: "lines 22-45 (Architecture: algorithm DB, Backbone PPHGNetV2_B4, Neck LKPAN, Head PFHeadLocal; Loss DBLoss), lines 59-64 (PostProcess DBPostProcess), lines 66-68 (Metric DetMetric, hmean); last commit touching the file 2025-06-01"
  - url: https://github.com/PaddlePaddle/PaddleOCR/blob/5cf92330404ea5860077b488557bdce2268e980e/ppocr/postprocess/db_postprocess.py   # s7
    where: "class DBPostProcess, __init__ default box_type='quad' (line 42); polygons_from_bitmap (line 59) and boxes_from_bitmap (line 109) on cv2.findContours of the binary map; get_mini_boxes uses cv2.minAreaRect (lines 168-169); box_type branches 'poly' / 'quad' (lines 244-253); read 2026-12-19"
  - url: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det   # s8
    where: "HF API (sha ca867c897ecbca8873081573a802ad70d499cb94, lastModified 2025-07-22): cardData.license apache-2.0, gated false, inference.pdiparams 87,932,887 bytes; inference.yml lines 22-53 (DetResizeForTest resize_long 960; DBPostProcess thresh 0.3, box_thresh 0.6, unclip_ratio 1.5); read 2026-12-19"
  - url: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det   # s9
    where: "README.md (model card) line 19 (Introduction) and lines 21-23 (per-scenario accuracy table, metric not named); read 2026-12-19"
  - url: http://www.paddleocr.ai/latest/en/version3.x/module_usage/text_detection.html   # s10
    where: "Sec. 2 'Supported Models List' table, rows PP-OCRv5_server_det and PP-OCRv5_mobile_det, and 'Testing Environment' notes below it; Sec. 3 output description of dt_polys; page read 2026-12-19 (redirected from paddlepaddle.github.io/PaddleOCR/...)"
  - url: results/results.csv                            # s11
    where: "rows r-0418..r-0425, r-0546, r-0551, r-0578 (method/pp-ocrv5-det) and r-0426..r-0433, r-0547, r-0552, r-0579 (method/pp-ocrv5-det-quad), kind reproduced, experiment E-B3-06; read 2026-12-19"
  - url: runs/20261211-experimenter-paddle-arams-zeroshot/config.yaml   # s12
    where: "keys method_description, weights (HF PaddlePaddle/PP-OCRv5_server_det@ca867c897ecb), paddle_limit_side_len 2048"
links:
  - paper/arxiv-2507.05595
  - code/paddlepaddle-paddleocr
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
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The text detection model of PP-OCRv5, the OCR pipeline introduced in the PaddleOCR 3.0 Technical Report (`paper/arxiv-2507.05595`); named PP-OCRv5_det in Figure 3. [s1]
- Released in a server version (for GPUs) and a mobile version (for CPU-only devices); the report means the server version unless it says otherwise. [s1]
- It finds text regions, which the pipeline then passes to a text-line orientation classifier and a recognizer. [s1]
- PP-StructureV3 uses PP-OCRv5 as its OCR module. [s3]
- Alias `method/pp-ocrv5-det-quad`: the same PP-OCRv5_server_det weights with the shipped quadrilateral post-processing. `method/pp-ocrv5-det` rows in this KB use `box_type poly` instead. [s7] [s11]

## Paradigm
- detection: segmentation-based text detection. The official config sets `algorithm: DB` with `DBLoss`. [s6]
- DB stands for Differentiable Binarization; the report does not name it or cite its paper. [s5] [s6]

## Inputs / outputs
- Input: an image. The released inference config resizes with `resize_long: 960`. [s8]
- Our runs override this with `limit_side_len 2048`. [s12]
- Output: one polygon per text region (`dt_polys`) and a score per region (`dt_scores`). [s10]
- Post-processing is `DBPostProcess` with thresh 0.3, box_thresh 0.6, unclip_ratio 1.5 in both the training config and the released inference config. [s6] [s8]
- `box_type` defaults to `quad`: a minimum-area rotated rectangle (4 points) per contour of the binary map. `poly` returns a polygon traced from the contour. [s7]
- The docs describe each output box as "four vertices", which matches the default `quad` mode. [s10]

## Key idea (≤5 lines)
- Builds on the PP-OCRv4 detector, changing three things: network architecture, distillation and data augmentation. [s2]
- Backbone PP-HGNetV2, replacing PP-HGNet. The config names `PPHGNetV2_B4` with neck `LKPAN` and head `PFHeadLocal`. [s2] [s6]
- Distillation: a visual encoder from GOT-OCR2.0 is the teacher, aligned at feature level with the PP-HGNetV2 student. [s2]
- Data: hard-case mining by comparison with ERNIE-4.5-VL-424B-A47B, plus text-line-based multilingual synthesis, rotation, blurring and geometric transforms. [s2]
- Kept from PP-OCRv4: the PFHead (Parallel Fusion Head) and the DSR (Dynamic Scale-aware Refinement) training strategy. [s2]
- Figure 3 lists the mobile detector's backbone as PP-LCNetV3. [s1]

## Reported results
- The report gives no accuracy for the detector alone. Its Figure 1/7 numbers are end-to-end OCR (1 − edit distance), which is out of scope. [s5]
- Official docs: Detection Hmean 83.8 % for PP-OCRv5_server_det (79.0 % for PP-OCRv5_mobile_det). [s10]
- The evaluation set for those Hmeans is the "PaddleOCR3.0 newly constructed multilingual dataset", 2677 images; it is not public. [s10]
- That Hmean row is in `results/inbox/L-000186.csv`. [s10]
- The HF model card gives per-scenario scores (average 0.827) without naming the metric. These are not recorded as result rows. [s9]
- Reproduced in this KB, zero-shot cBAD / line metrics on historical and Arabic-script pages, experiment E-B3-06. [s11]
- With `box_type poly` (`method/pp-ocrv5-det`): r-0418, r-0419, r-0420, r-0421, r-0422, r-0423, r-0424, r-0425, r-0546, r-0551, r-0578. [s11]
- With shipped `quad` output (`method/pp-ocrv5-det-quad`): r-0426, r-0427, r-0428, r-0429, r-0430, r-0431, r-0432, r-0433, r-0547, r-0552, r-0579. [s11]
- In all of these runs, baselines for cBAD scoring were derived from the predicted polygons by a lower-quarter rule, so the cBAD numbers also measure that rule. [s11]
- Weights used in these runs: HF PaddlePaddle/PP-OCRv5_server_det@ca867c897ecb, via PaddleOCR 3.7.0 `TextDetection`. [s12]

## Code / weights
- Code: `code/paddlepaddle-paddleocr`, with training config `configs/det/PP-OCRv5/PP-OCRv5_server_det.yml`. [s6]
- Weights: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det, licence apache-2.0 per the model card metadata, not gated; `inference.pdiparams` is 87,932,887 bytes. [s8]

## Compute
- Docs list model size 84.3 MB (server) and 4.7 MB (mobile). [s10]
- Docs list GPU inference time of 89.55 / 70.19 ms for the server model (standard / high-performance mode). [s10]
- Docs list CPU inference time of 383.15 / 383.15 ms for the server model. [s10]
- Docs test hardware: NVIDIA Tesla T4 and Intel Xeon Gold 6271C. The timings exclude pre- and post-processing. [s10]
- The report states that high-performance inference cuts PP-OCRv5_mobile_det single-model latency by 40.4 % on a Tesla T4. [s4]
- The report gives no parameter count for the detector alone. [s5]
