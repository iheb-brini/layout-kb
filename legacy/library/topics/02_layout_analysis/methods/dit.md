---
type: method
name: DiT (Document Image Transformer)
family: transformer
task: [layout]
year_introduced: 2022
authors: [Li, Xu, Lv, Cui, Zhang, Wei]
key_paper: li-2022-dit
code: []
status: drafted
last_updated: 2026-05-12
---

# DiT (Document Image Transformer)

## TL;DR
A vision-only transformer (ViT) pre-trained with BEiT-style masked image modelling on 11M document images (IIT-CDIP), achieving competitive layout analysis results without requiring any OCR text input — making it uniquely suitable for historical documents where OCR is unreliable.

## What it is / what it does
DiT (Li et al., AAAI 2023; the paper is dated 2022 in ACM proceedings) uses a standard ViT architecture pre-trained with masked image modelling on the IIT-CDIP dataset of 11 million document images. The BEiT-style pre-training objective reconstructs masked image patches, learning document-specific visual representations without any text supervision.

Downstream tasks include document image classification, layout analysis, and table detection. For layout analysis, DiT is used as the backbone in a detection framework (e.g., Mask R-CNN head). Results on PubLayNet reach mAP ~94–95%, competitive with LayoutLMv3 (which requires OCR). On DocLayNet, mAP is ~78–82% across 11 categories.

The vision-only paradigm is DiT's key advantage for historical documents: it does not depend on OCR quality, making it directly applicable to manuscripts where text recognition is difficult or impossible.

## When to use it
- Historical documents where reliable OCR is unavailable.
- Layout analysis tasks requiring SOTA accuracy without multimodal input.
- As a backbone for detection or segmentation heads (Mask R-CNN, Mask2Former).
- Transfer learning from large document image pre-training to specialised collections.

## When NOT to use it
- When text content and layout structure must be jointly modelled (use LayoutLMv3 instead).
- Resource-constrained deployment (ViT-L variant is large).
- Applications requiring interpretable features rather than dense transformer representations.

## How it connects
- Improves on: unet, dhsegment (adds document-specific pre-training on 11M images)
- Related: layoutlmv3 (adds text modality), mask2former (alternative segmentation head)
- Datasets: IIT-CDIP (pre-training), PubLayNet, DocLayNet

## Notes
DiT was released by Microsoft Research (unilm repository). The vision-only pre-training approach aligns with the LTU project's need to handle historical manuscripts without reliable OCR. Pre-training on a domain closer to historical documents (rather than IIT-CDIP tobacco documents) could yield further gains.

## Sources
- Li, J., Xu, Y., Lv, T., Cui, L., Zhang, C., & Wei, F. (2022/2023). "DiT: Self-supervised Pre-training for Document Image Transformer." AAAI 2023 (proceedings dated 2022).
- Code: https://github.com/microsoft/unilm/tree/master/dit
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
