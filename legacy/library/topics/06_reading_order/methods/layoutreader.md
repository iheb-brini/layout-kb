---
type: method
name: LayoutReader
family: transformer
task: [reading_order]
year_introduced: 2021
authors: [Wang, Xu, Cui, Shang, Wei]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# LayoutReader

## TL;DR
A seq2seq transformer (Wang et al., EMNLP 2021) that takes layout coordinates and text tokens as input and outputs reading order as a sequence of region indices; pre-trained on ReadingBank (500K modern document pages) and significantly outperforms rule-based methods on complex layouts.

## What it is / what it does
LayoutReader frames reading order detection as a sequence-to-sequence prediction problem. Given a set of detected text regions described by their bounding box coordinates and OCR text content, the model outputs a permutation of region indices representing the correct reading sequence.

The architecture uses a transformer encoder-decoder. The encoder processes layout-aware token representations (text tokens augmented with 2D position encodings from bounding boxes). The decoder auto-regressively predicts the reading order as an index sequence.

Pre-training is performed on ReadingBank, a dataset of 500K modern document pages with automatically generated reading order annotations derived from PDF metadata. Fine-tuned on annotated reading order collections.

Key results: significantly outperforms rule-based geometric sorting methods on complex multi-column layouts, documents with sidebars, and mixed content pages. Part of Microsoft's unilm suite alongside DiT and LayoutLMv3.

Limitation: pre-trained on modern documents; transfer to historical documents (which have no corresponding PDF structure for automatic annotation) is not evaluated.

## When to use it
- Complex modern documents with multi-column layouts, sidebars, or mixed content.
- When rule-based geometric sorting (top-to-bottom, left-to-right) produces incorrect order.
- Documents where OCR is reliable and layout coordinates are available.
- As a strong reading order baseline for comparison.

## When NOT to use it
- Historical manuscripts without reliable OCR (text token dependency).
- Historical Arabic/RTL documents (ReadingBank is LTR; significant domain shift).
- Documents with no reading order ground truth for evaluation.
- Scenarios requiring interpretable, rule-based reading order logic.

## How it connects
- Related: layoutlmv3 (same unilm family, same layout-coordinate encoding approach)
- Datasets: ReadingBank (pre-training), PRImA dataset (some reading order annotations)

## Notes
Reading order is a critical downstream task for the LTU project — detected text lines must be ordered correctly for HTR and full-text output. LayoutReader's pre-training on modern documents limits direct application to historical manuscripts; fine-tuning on PAGE XML annotated reading order for historical collections would be required. The absence of large-scale historical reading order datasets is an identified gap.

## Sources
- Wang, Z., Xu, Y., Cui, L., Shang, J., & Wei, F. (2021). "LayoutReader: Pre-training of Text and Layout for Reading Order Detection." EMNLP 2021.
- Code: https://github.com/microsoft/unilm/tree/master/layoutreader
- ReadingBank dataset: https://github.com/doc-analysis/ReadingBank
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
