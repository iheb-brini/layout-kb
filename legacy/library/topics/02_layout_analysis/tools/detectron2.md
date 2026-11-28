---
type: tool
name: Detectron2
license: Apache-2.0
language: Python
capabilities: [layout]
last_release: "0.6"
last_release_date: 2022-06
active: false
url: https://github.com/facebookresearch/detectron2
docker: false
status: drafted
last_updated: 2026-05-12
---

# Detectron2

## TL;DR
Meta's modular object detection and segmentation framework (Faster/Mask R-CNN, RetinaNet, panoptic) that became the de facto backbone for document layout research despite not being document-specific.

## What it is / what it does
Detectron2 is an open-source detection and segmentation platform from Meta AI Research, implementing Faster R-CNN, Mask R-CNN, RetinaNet, panoptic segmentation, and related models on top of PyTorch. It is not document-specific but is used pervasively in document layout research because of its extensive model zoo, modular design, and wide adoption.

Fine-tuned Detectron2 models for PubLayNet, DocLayNet, PRImA datasets, and historical document collections (e.g., HJDataset) are available through LayoutParser's model zoo and other community sources. Meta has shifted focus to newer frameworks (SAM, Detectron2 is in maintenance mode) but the pre-trained weights remain highly valuable.

## When to use it
- Document layout detection when bounding boxes or instance masks are the target output.
- Transfer learning from PubLayNet or DocLayNet to historical document layouts.
- When LayoutParser is the integration layer (Detectron2 is its primary backend).
- Reproducing published document layout baselines that used Detectron2.

## When NOT to use it
- New projects — consider YOLOv8 (faster inference) or Mask2Former (higher accuracy) instead.
- Pixel-level semantic segmentation for historical documents — dhSegment-torch is more suitable.
- Environments where long-term support is critical — maintenance mode since ~2022.

## How it connects
- Used by: layoutparser (primary backend)
- Improves on: earlier detection frameworks (Caffe2 Detectron)
- Datasets: PubLayNet, DocLayNet, HJDataset, PRImA
- Related: layoutparser, yolov8, sam

## Notes
The HJDataset pre-trained models via LayoutParser are a practical starting point for historical Japanese and potentially other historical printed document layouts. Being gradually displaced by faster one-stage detectors and transformer-based methods for new research, but the existing model zoo remains the largest for document layout.

## Sources
- Repo: https://github.com/facebookresearch/detectron2
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
