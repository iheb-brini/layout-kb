---
type: tool
name: LayoutParser
license: Apache-2.0
language: Python
capabilities: [layout]
last_release: "0.3.4"
last_release_date: 2022-06
active: false
url: https://github.com/Layout-Parser/layout-parser
docker: false
status: drafted
last_updated: 2026-05-12
---

# LayoutParser

## TL;DR
Unified Python toolkit wrapping Detectron2 for document layout detection with a pre-trained model zoo covering PubLayNet, PRImA, HJDataset, and newspaper layouts; useful but showing its age since development slowed in 2022.

## What it is / what it does
LayoutParser, from the Harvard DELL group (Shen et al., 2021), provides a unified API for deep learning-based document image analysis. It wraps Detectron2 as its primary backend and PaddleDetection as an alternative, and integrates OCR engines (Tesseract, Google Cloud Vision) for full document understanding pipelines.

The key value proposition is its pre-trained model zoo: Faster R-CNN and Mask R-CNN models fine-tuned on PubLayNet (biomedical papers), PRImA (mixed documents), HJDataset (historical Japanese), newspaper layouts, and others are available for download and immediate use. The library also provides layout data structures and visualization utilities.

## When to use it
- Rapid prototyping of document layout detection using existing pre-trained models.
- Historical Japanese document analysis (HJDataset models are available).
- Research reproducing results from the LayoutParser paper or any work that used it as a baseline.
- When Detectron2 integration with layout-specific data structures is needed.

## When NOT to use it
- New research projects — use Detectron2 or YOLOv8 directly with more recent models.
- Production systems — dependency issues with newer library versions may arise; development has stalled.
- Historical handwritten documents — all pre-trained models target printed layouts.

## How it connects
- Used by: HJDataset (pre-trained models distributed through LayoutParser)
- Related: detectron2, yolov8, tesseract
- Datasets: PubLayNet, PRImA, HJDataset (models available)

## Notes
Key paper: Shen et al., "LayoutParser: A Unified Toolkit for Deep Learning Based Document Image Analysis," ICDAR 2021. The model zoo is the most valuable component, even if the codebase itself is aging. The HJDataset models are a practical starting point for historical East Asian printed document analysis.

## Sources
- Repo: https://github.com/Layout-Parser/layout-parser
- Paper: Shen et al., ICDAR 2021
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
