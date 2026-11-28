---
type: tool
name: YOLOv8
license: AGPL-3.0
language: Python
capabilities: [layout]
last_release: "8.x"
last_release_date: 2024-12
active: true
url: https://github.com/ultralytics/ultralytics
docker: false
status: drafted
last_updated: 2026-05-12
---

# YOLOv8

## TL;DR
Ultralytics' single-stage detector with an instance segmentation variant (YOLOv8-seg); fast inference and easy fine-tuning make it popular for document layout region detection, though AGPL-3.0 limits commercial use.

## What it is / what it does
YOLOv8 is Ultralytics' flagship object detection architecture, featuring an anchor-free detection head and a streamlined training API. It supports detection, instance segmentation, classification, and pose estimation from a single framework. The `YOLOv8-seg` variant produces instance segmentation masks, which partially addresses the limitation of bounding-box-only layout detection for complex historical layouts.

Document-specific applications include fine-tuning on DocLayNet and PubLayNet for layout region detection, where YOLOv8 achieves competitive mAP while offering substantially faster inference than Detectron2 or DiT-based models. Several papers apply YOLO variants (YOLOv5, YOLOv8) to historical document layout analysis.

The broader Ultralytics ecosystem (YOLO11, etc.) follows the same API conventions, making migration between versions straightforward.

## When to use it
- Large-scale layout detection where inference speed is a priority.
- When bounding-box (or instance-mask) layout region detection suffices.
- Deployments requiring ONNX, TensorRT, or CoreML export for edge/server inference.
- Prototyping document layout detection quickly with minimal setup.

## When NOT to use it
- Commercial products without a commercial Ultralytics license — AGPL-3.0 requires source disclosure.
- Complex polygon segmentation for historical layouts where pixel-level masks are needed — dhSegment-torch is more appropriate.
- When reproducibility with non-Ultralytics frameworks is required.

## How it connects
- Improves on: YOLOv5, YOLOv7 (prior YOLO generations)
- Datasets: DocLayNet, PubLayNet (common fine-tuning targets)
- Related: detectron2, layoutparser, dhsegment-torch

## Notes
AGPL-3.0 is the key licensing risk for research-to-production transfer. Ultralytics offers a commercial license for proprietary deployments. The YOLOv8-seg variant is the most relevant for document layout because it produces polygon masks rather than pure bounding boxes.

## Sources
- Repo: https://github.com/ultralytics/ultralytics
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
