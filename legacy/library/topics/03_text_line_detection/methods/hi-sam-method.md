---
type: method
name: HI-SAM (Hierarchical Interactive SAM)
family: foundation
task: [text_line, layout]
year_introduced: 2024
authors: [Ye, Zhang, Zhao, Liu, Liu, Du, Tao]
key_paper: ye-2024-hisam
code: []
status: drafted
last_updated: 2026-05-12
---

# HI-SAM (Hierarchical Interactive SAM)

## TL;DR
Adapts Meta's Segment Anything Model for hierarchical text segmentation at four granularity levels (stroke, word, text line, paragraph) in a single forward pass; accepted at TPAMI (Nov 2024), with +4.73% PQ and +5.39% F1 at text-line level over prior methods.

## What it is / what it does
HI-SAM (Ye et al., 2024) fine-tunes SAM's architecture with a hierarchical mask decoder that produces segmentation outputs at multiple granularities simultaneously: stroke, word, text line, and paragraph. Both automatic (zero-shot grid prompts) and interactive (point/box prompts) modes are supported.

Fine-tuning is performed on text segmentation datasets including HierText, TextSeg, and Total-Text. The hierarchical design allows HI-SAM to output a multi-scale representation in a single forward pass rather than requiring separate models for each level. SAM's large ViT image encoder provides rich visual features that transfer well to text segmentation.

Published results: +4.73% Panoptic Quality (PQ) and +5.39% F1 at text-line level vs. prior specialists on HierText benchmark. Requires 20× fewer training epochs than specialised methods. TPAMI acceptance (November 2024) elevates it from arXiv preprint to top-tier venue.

Limitation: primarily demonstrated on modern printed and scene text; adaptation to degraded historical handwritten manuscripts is an open question and a key opportunity for the LTU project.

## When to use it
- Multi-level text segmentation (word, line, paragraph) in a single model.
- Transfer learning baseline for historical document adaptation.
- Interactive annotation workflows where point/box prompts guide segmentation.
- When SAM's large pre-trained encoder is desirable.

## When NOT to use it
- Historical manuscripts without fine-tuning (zero-shot SAM performance on degraded docs is weak).
- Resource-constrained environments (SAM ViT-H encoder is large).
- When only one granularity level is needed (specialised models may be faster).

## How it connects
- Improves on: unet, dhsegment, arunet (stronger encoder from SAM foundation, fewer training epochs)
- Related: chsam (convolutional adapter variant), mask2former (another universal segmentation framework)
- Datasets: HierText, TextSeg, Total-Text; cBAD / historical manuscript application is open

## Notes
HI-SAM is the primary foundation model baseline for the LTU project. The TPAMI acceptance makes it a strong reference. Fine-tuning on cBAD, DIVA-HisDB, or Arabic manuscript data is a key planned experiment. CHSAM (ICDAR 2025) is a related convolutional adapter approach.

## Sources
- Ye, M., Zhang, J., Zhao, S., Liu, J., Liu, T., Du, B., & Tao, D. (2024). "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation." arXiv:2401.17904. Accepted at TPAMI, November 2024.
- Code: https://github.com/ymy-k/Hi-SAM
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md`
