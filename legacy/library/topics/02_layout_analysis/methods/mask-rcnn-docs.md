---
type: method
name: Mask R-CNN (Document Layout)
family: cnn
task: [layout, text_line]
year_introduced: 2017
authors: [He, Gkioxari, Dollar, Girshick]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# Mask R-CNN (Document Layout)

## TL;DR
The instance segmentation framework by He et al. (ICCV 2017) extended with document-specific training that directly produces individual region instances with polygon masks, avoiding the post-processing clustering step required by semantic segmentation approaches.

## What it is / what it does
Mask R-CNN extends Faster R-CNN by adding a parallel branch that predicts a binary segmentation mask for each detected region of interest (RoI). For document layout analysis, each page region (text, title, figure, table, etc.) or text line is predicted as a separate instance, eliminating the need for post-processing to separate touching instances.

Several works demonstrate Mask R-CNN fine-tuned specifically for historical documents (Prusty et al., ICDAR 2019; Droby et al., ICDAR 2021 workshop). The 2024 comparison study (MDPI Journal of Imaging) shows that Mask R-CNN outperforms ARU-Net, dhSegment, and Doc-UFCN for text line instance segmentation on historical documents — particularly because it natively produces separated instances without clustering.

LayoutParser wraps Detectron2-based Mask R-CNN with pre-trained models for PubLayNet (5 classes), PRImA, and historical collections, making it accessible without architecture expertise.

## When to use it
- Text line or region instance segmentation where separate instances are needed directly.
- Historical documents where the 2024 comparison showed outperformance over U-Net variants.
- When polygon-level region annotations are available for training.
- As a strong baseline for comparing newer transformer methods.

## When NOT to use it
- Pixel-level semantic segmentation without instance distinction (U-Net/dhSegment suffice and are simpler).
- Very small text regions where RoI-based detection misses fine detail.
- Real-time inference requirements (Mask R-CNN is slower than YOLO variants).
- When training data is very scarce (Mask R-CNN needs more data than U-Net).

## How it connects
- Improves on: unet, dhsegment (native instance separation; no post-processing clustering needed)
- Related: mask2former (transformer-based successor for instance segmentation)
- Used by: layout-parser (wraps Detectron2 Mask R-CNN)
- Datasets: PubLayNet, DocLayNet, cBAD, DIVA-HisDB

## Notes
The 2024 finding that Mask R-CNN outperforms U-Net variants for historical text line instance segmentation is a key result for the LTU project. It challenges the assumption that semantic segmentation + clustering is the best paradigm and suggests instance segmentation should be prioritised for text line work.

## Sources
- He, K., Gkioxari, G., Dollar, P., & Girshick, R. (2017). "Mask R-CNN." ICCV 2017, pp. 2961–2969.
- Prusty, A., Aitha, S., Trivedi, A., & Sarvadevabhatla, R.K. (2019). "A Trainable Approach for Historical Document Layout Analysis Using Mask R-CNN." ICDAR 2019 workshop.
- Journal of Imaging comparison study (2024): https://mdpi.com/2313-433X/10/3/65
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md`
