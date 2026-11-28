---
type: tool
name: HI-SAM
license: unknown
language: Python
capabilities: [text_line, layout]
last_release: "unknown"
last_release_date: 2024-01
active: true
url: https://github.com/ymy-k/Hi-SAM
docker: false
status: drafted
last_updated: 2026-05-12
---

# HI-SAM

## TL;DR
Foundation-model adaptation of Meta's SAM with a hierarchical mask decoder for multi-level text segmentation (stroke, word, text line, paragraph); accepted at TPAMI, making it the highest-venue SAM-based text segmentation work to date.

## What it is / what it does
HI-SAM (Hierarchical Interactive Segment Anything Model) adapts Meta's Segment Anything Model for text segmentation at four granularities simultaneously: stroke, word, text line, and paragraph. A custom hierarchical mask decoder replaces SAM's standard decoder, enabling the model to output masks at different semantic scales from the same image embeddings.

The model supports both interactive (point or bounding box prompts) and automatic segmentation modes. The zero-shot capability is particularly notable: because it builds on SAM's broad pre-training, HI-SAM can generalize to unseen document types without fine-tuning.

Published by Ye et al. (2024) and accepted at IEEE Transactions on Pattern Analysis and Machine Intelligence (TPAMI), elevating it from a preprint to a top-tier venue result.

## When to use it
- When hierarchical text segmentation at multiple granularities is needed from one model.
- Interactive annotation workflows where human prompts guide segmentation.
- Zero-shot or few-shot settings on novel document types.
- Research baselines for foundation-model approaches to document text line detection.

## When NOT to use it
- Production historical document pipelines requiring PAGE XML output — HI-SAM outputs masks, not structured formats.
- When the primary task is HTR/OCR recognition rather than detection.
- Historical handwritten documents specifically — demonstrated mainly on modern/printed text; adaptation is an open research question.
- Resource-constrained environments — SAM backbone requires significant GPU memory.

## How it connects
- Improves on: sam (adds text-domain hierarchical decoding)
- Related: sam, dhsegment-torch, kraken
- Datasets: primarily evaluated on modern text datasets; historical adaptation open

## Notes
TPAMI acceptance (2024) makes this a strong baseline for the LTU project's text line detection work. The gap between its performance on modern printed text and historical handwritten manuscripts is an identified open research direction. Adaptation to Arabic or Gothic script historical documents has not been published.

## Sources
- Repo: https://github.com/ymy-k/Hi-SAM
- Paper: Ye et al., "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation," TPAMI 2024
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
