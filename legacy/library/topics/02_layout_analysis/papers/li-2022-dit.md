---
type: paper
key: li-2022-dit
title: "DiT: Self-supervised Pre-training for Document Image Transformer"
authors: [Li, Xu, Lv, Cui, Zhang, Wei]
year: 2022
venue: AAAI
doi: ""
arxiv: ""
topics: [layout_analysis]
introduces: [dit]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Li et al. (2022) — DiT

## TL;DR
DiT is a vision-only ViT pre-trained with BEiT-style masked image modeling on 11M document images from IIT-CDIP, achieving mAP ~94–95% on PubLayNet for layout analysis without requiring OCR text input.

## What it is / what it does
DiT (Document Image Transformer) applies BEiT-style masked image modeling pre-training to a Vision Transformer (ViT-Base and ViT-Large variants) on the IIT-CDIP dataset (11 million document images from tobacco litigation). The pre-training objective masks patches of the document image and trains the model to reconstruct them, learning document-specific visual representations.

The key advantage over LayoutLM-family models is that DiT is vision-only — it does not require OCR text as input, making it substantially more suitable for historical documents where OCR is unreliable. Downstream tasks include document classification, layout analysis, and table detection.

Results: mAP ~94–95% on PubLayNet, mAP ~78–82% on DocLayNet (11 categories), competitive with LayoutLMv3 without OCR dependency. Code: `https://github.com/microsoft/unilm/tree/master/dit`. Published as part of Microsoft's UnilM repository.

The paper is cited as AAAI 2023 in some sources and 2022 in others; arXiv preprint appeared in 2022.

## When to use it
- Layout analysis without reliable OCR (historical documents, degraded manuscripts).
- When a strong vision-only transformer backbone is needed for document tasks.
- As a pre-training starting point for historical document fine-tuning.

## When NOT to use it
- When OCR text is available and multimodal fusion (text + layout + image) is preferred — use LayoutLMv3.
- Text line detection (DiT targets region-level layout, not fine-grained baselines).
- When Apache 2.0 licensing flexibility is needed (verify UnilM license).

## How it connects
- Related: huang-2022-layoutlmv3 (contemporaneous; multimodal vs. vision-only trade-off)
- Improves on: CNN-based layout analysis (Mask R-CNN, dhSegment) on PubLayNet benchmarks
- Pre-training dataset: IIT-CDIP (11M document images)

## Notes
Microsoft Research Asia. The vision-only nature of DiT is its primary advantage for the LTU historical document project. Pre-training on modern documents (IIT-CDIP) still provides strong transfer to historical layouts. The pre-training approach could be adapted for domain-specific pre-training on historical manuscript image collections.

## Sources
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §2.8, `docs/01_original_prompt/comprehensive_literature_review.md` §4.2
- Last checked: 2026-05-12
