---
type: paper
key: huang-2022-layoutlmv3
title: "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking"
authors: [Huang, Lv, Cui, Lu, Wei]
year: 2022
venue: "ACM Multimedia"
doi: "10.1145/3503161.3548112"
arxiv: ""
topics: [layout_analysis]
introduces: [layoutlmv3]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Huang et al. (2022) — LayoutLMv3

## TL;DR
LayoutLMv3 unifies text, layout (2D bounding box), and image patch tokens in a single transformer with masked language modeling, masked image modeling, and word-patch alignment pre-training, achieving mAP ~95% on PubLayNet.

## What it is / what it does
LayoutLMv3 is the third iteration of Microsoft's LayoutLM series. Unlike LayoutLMv2 (which added a separate CNN image encoder), LayoutLMv3 treats image patches as tokens alongside text tokens in a single transformer, eliminating the separate visual encoder. Pre-training uses three objectives: masked language modeling (MLM), masked image modeling (MIM), and word-patch alignment (WPA, which predicts whether text tokens are aligned with masked image patches).

Results: SOTA on FUNSD (F1 ~92%), CORD, DocVQA, RVL-CDIP, PubLayNet (mAP ~95%) at publication. Code: `https://github.com/microsoft/unilm/tree/master/layoutlmv3`.

The critical limitation for historical document analysis is that LayoutLMv3 requires OCR text as input — the text token sequence comes from an OCR engine applied to the document. For historical manuscripts with degraded or archaic text, OCR output is unreliable, making LayoutLMv3 less suitable than vision-only alternatives like DiT.

## When to use it
- Modern documents where reliable OCR is available (financial, legal, scientific PDFs).
- When multimodal fusion of text + layout + image is desired.
- Form understanding, document VQA, document classification tasks.

## When NOT to use it
- Historical handwritten documents with unreliable OCR.
- When only visual features are available (no OCR text).
- As a primary layout analysis tool for manuscripts — prefer li-2022-dit or dhSegment.

## How it connects
- Improves on: LayoutLM (2020, text+layout only), LayoutLMv2 (2021, added CNN image encoder)
- Related: li-2022-dit (vision-only counterpart, better for historical docs)
- Datasets: PubLayNet, DocLayNet (primary evaluation), FUNSD, CORD, DocVQA

## Notes
Microsoft Research. The LayoutLM series represents the dominant multimodal pre-training paradigm for modern document understanding. LayoutLMv3's unified architecture (no separate CNN encoder) is architecturally elegant, but the OCR-text dependency remains a fundamental limitation for historical document work. For the LTU project, DiT is the preferred transformer baseline.

## Sources
- DOI: 10.1145/3503161.3548112
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §2.8, `docs/01_original_prompt/comprehensive_literature_review.md` §4.1
- Last checked: 2026-05-12
