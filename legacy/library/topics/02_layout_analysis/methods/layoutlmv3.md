---
type: method
name: LayoutLMv3
family: transformer
task: [layout]
year_introduced: 2022
authors: [Huang, Lv, Cui, Lu, Wei]
key_paper: huang-2022-layoutlmv3
code: []
status: drafted
last_updated: 2026-05-12
---

# LayoutLMv3

## TL;DR
Microsoft's third-generation document AI transformer (Huang et al., ACM MM 2022) that jointly processes text tokens, layout coordinates, and image patches in a single unified architecture, reaching mAP ~95% on PubLayNet without a separate CNN image encoder.

## What it is / what it does
LayoutLMv3 unifies three modalities — text (OCR tokens), layout (2D bounding box coordinates), and image (ViT-style patches) — into a single transformer. Unlike LayoutLMv2 (which uses a CNN image encoder), LayoutLMv3 processes image patches directly as tokens, enabling end-to-end self-attention across all modalities.

Pre-training tasks include masked language modelling (text), masked image modelling (image patches), and word-patch alignment (cross-modal). Results: FUNSD F1 ~92%, PubLayNet mAP ~95%, DocVQA SOTA at time of publication.

The critical limitation for historical documents is the OCR dependency: text tokens must come from reliable OCR output. For historical handwritten manuscripts where OCR fails or is absent, LayoutLMv3 is inapplicable directly. The architecture ideas (layout-aware attention, patch-level image tokens) are however transferable.

## When to use it
- Modern, typed, or printed documents where OCR is reliable.
- Tasks requiring joint text + layout + visual understanding (form extraction, VQA, reading order).
- State-of-the-art layout analysis on standard benchmarks (PubLayNet, DocLayNet).

## When NOT to use it
- Historical handwritten manuscripts without reliable OCR.
- Vision-only layout analysis (DiT is more appropriate).
- Embedded deployment (large model, high compute requirements).

## How it connects
- Improves on: LayoutLMv2 (removes separate CNN encoder, adds unified patch tokenisation)
- Related: dit (vision-only alternative), mask2former (can be used as detection head), layoutreader (reading order model in same family)
- Datasets: PubLayNet, DocLayNet, FUNSD, CORD, DocVQA

## Notes
LayoutLMv3's OCR dependency makes it a poor fit for the LTU historical manuscript project without a reliable pre-processing pipeline. DiT is the preferred alternative when OCR is unavailable. However, the multimodal pre-training strategy in LayoutLMv3 could inspire future work on historical document pre-training.

## Sources
- Huang, Y., Lv, T., Cui, L., Lu, Y., & Wei, F. (2022). "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking." ACM Multimedia 2022.
- Code: https://github.com/microsoft/unilm/tree/master/layoutlmv3
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
