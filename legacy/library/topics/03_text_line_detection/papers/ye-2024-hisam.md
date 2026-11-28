---
type: paper
key: ye-2024-hisam
title: "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation"
authors: [Ye, Zhang, Zhao, Liu, Liu, Du, Tao]
year: 2024
venue: "IEEE Transactions on Pattern Analysis and Machine Intelligence"
doi: ""
arxiv: "2401.17904"
topics: [text_line, layout_analysis]
introduces: [hi-sam-method]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Ye et al. (2024) — HI-SAM

## TL;DR
Adapts Meta's SAM for hierarchical text segmentation at stroke, word, text-line, and paragraph levels in a single forward pass, accepted at TPAMI (Nov 2024) with +4.73% PQ and +5.39% F1 at text-line level, 20x fewer training epochs than specialists.

## What it is / what it does
HI-SAM replaces SAM's standard mask decoder with a hierarchical mask decoder that produces multi-granularity masks simultaneously: stroke, word, text line, and paragraph. The architecture preserves SAM's ViT image encoder and prompt encoder. Both automatic (zero-shot, grid-prompted) and interactive (point/box prompt) modes are supported.

The model is fine-tuned from SAM weights on text segmentation datasets (HierText, TextSeg, Total-Text). Results on HierText benchmark: +4.73% PQ and +5.39% F1 at the text-line level versus prior methods, achieved with 20× fewer training epochs than specialist models. Accepted at TPAMI November 2024, elevating it from arXiv preprint to a top venue.

Code: `https://github.com/ymy-k/Hi-SAM`

## When to use it
- When hierarchical text segmentation at multiple granularities is needed in one pass.
- Strong baseline for text-line detection on modern/printed/scene text.
- Interactive mode for annotation workflows (point/box prompt to segment lines).
- Starting point for fine-tuning on historical document collections.

## When NOT to use it
- Historical handwritten documents without fine-tuning (primarily demonstrated on modern/scene text).
- Computationally constrained environments (ViT-H encoder is large).
- When only a single granularity level is needed (specialist models may be faster).

## How it connects
- Improves on: dhsegment, gruning-2019-arunet (on modern text benchmarks)
- Related: SAM (Kirillov et al. ICCV 2023), CHSAM (ICDAR 2025 Conv2d-Adapter variant)
- Key opportunity for LTU project: fine-tuning HI-SAM on historical manuscript datasets

## Notes
TPAMI acceptance (Nov 2024) elevates this from preprint status. The paper is the core architecture motivation for the LTU postdoc research proposal. The hierarchical approach aligns well with the multi-level analysis needed for complex manuscripts with glosses and marginalia. Primarily demonstrated on modern/scene text; adaptation to degraded historical handwritten manuscripts remains open.

## Sources
- arXiv: 2401.17904
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md` §SAM-Based, `docs/01_original_prompt/literature_study.md` §2.6
- Last checked: 2026-05-12
