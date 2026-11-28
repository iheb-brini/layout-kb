---
type: method
name: dhSegment
family: cnn
task: [layout, text_line]
year_introduced: 2018
authors: [Ares Oliveira, Seguin, Kaplan]
key_paper: ares-oliveira-2018-dhsegment
code: [dhsegment]
status: drafted
last_updated: 2026-05-12
---

# dhSegment

## TL;DR
A flexible CNN architecture (ResNet-50 encoder + U-Net-style decoder) from EPFL's DHLAB that frames any historical document processing task as pixel-level classification, achieving strong results on DIVA-HisDB and cBAD 2017 with minimal task-specific engineering.

## What it is / what it does
dhSegment (Ares Oliveira, Seguin & Kaplan, ICFHR 2018) uses a pretrained ResNet-50 encoder whose ImageNet weights provide strong visual features even for historical documents (distant domain but effective). A U-Net-style decoder with skip connections produces pixel-level class probability maps at the original image resolution.

The key design insight is task-agnostic flexibility: by simply relabelling the pixel ground truth, the same architecture handles text line detection, region segmentation, ornament detection, page border extraction, and any other pixelwise labelling task. This generalisation makes it one of the most widely deployed tools in digital humanities document analysis (EPFL, University of Rouen, National Library of France, and others).

Results: pixel IoU ~85–93% on DIVA-HisDB (class-dependent); competitive with ARU-Net on cBAD 2017 baselines; pixel-level F1 above 0.90 for main text regions.

## When to use it
- Historical document analysis where any pixel-classification task needs a strong pre-trained backbone.
- Digital humanities projects requiring quick deployment without architecture design.
- When ImageNet transfer learning is acceptable (no document-specific pre-training needed).
- Baseline for comparing specialised architectures.

## When NOT to use it
- Instance-level text line separation without post-processing clustering.
- Tasks requiring text/OCR features alongside visual features.
- Very large images (patch-based inference required).
- Scenarios requiring the latest SOTA (newer transformer methods may outperform it).

## How it connects
- Improves on: unet (adds ImageNet pre-training through ResNet-50 encoder)
- Related: arunet (attention + residual variant), doc-ufcn (fully convolutional alternative), p2pala-method (multi-task variant)
- Datasets: DIVA-HisDB, cBAD 2017, cBAD 2019

## Notes
dhSegment is the most-used CNN tool in the European digital humanities community. The PyTorch rewrite (dhSegment-torch) is actively maintained and uses PyTorch Lightning. The 2024 comparison study showed Mask-RCNN outperforms dhSegment for text line instance segmentation on historical documents, suggesting that instance segmentation approaches may supersede it for that task.

## Sources
- Ares Oliveira, S., Seguin, B., & Kaplan, F. (2018). "dhSegment: A Deep Learning Approach to Historical Document Processing." ICFHR 2018, pp. 434–439.
- Code: https://github.com/dhlab-epfl/dhSegment-torch (GPL-3.0)
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
