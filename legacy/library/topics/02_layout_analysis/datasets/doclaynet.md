---
type: dataset
name: DocLayNet
year: 2022
pages: 80863
scripts: [latin, japanese]
languages: [English, German, French, Japanese]
annotation_type: [regions]
format: coco
license: open
url: https://github.com/DS4SD/DocLayNet
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# DocLayNet

## TL;DR
IBM Research's 2022 human-annotated document layout dataset with ~80,000 pages across diverse document types and 11 categories — higher quality and more categories than PubLayNet.

## What it is / what it does
DocLayNet was released by IBM Research in 2022. Unlike PubLayNet's auto-generated annotations, DocLayNet is fully human-annotated, covering approximately 80,863 pages from six diverse document domains: financial reports, scientific articles, patents, government documents, manuals, and laws/regulations.

Annotations are in COCO format with 11 layout categories: caption, footnote, formula, list-item, page-footer, page-header, picture, section-header, table, text, and title. This richer category set better captures real-world document complexity. DocLayNet is multilingual (English, German, French, Japanese).

A refined version DocLayNet-v1.1 was subsequently released. The ICDAR 2023 Competition on Robust Layout Segmentation was based on DocLayNet, with top methods (DiT, RT-DETR variants) achieving mAP ~0.76–0.80.

## When to use it
- Pre-training or fine-tuning layout detection models requiring diverse document types.
- When annotation quality matters (human-annotated vs. auto-generated PubLayNet).
- Evaluating robustness across diverse document domains.
- Multilingual document layout experiments.

## When NOT to use it
- Historical or handwritten documents — domain gap is significant.
- When maximum scale is needed — 80K pages vs PubLayNet's 360K.

## How it connects
- Used by: DiT, Mask2Former, YOLOv8 fine-tuned for document analysis
- Improves on: publaynet (human annotation, more categories, more diversity)
- Datasets: complements publaynet (scale), prima (historical PAGE XML detail)
- Related: publaynet, prima, docbank

## Notes
DocLayNet is generally preferred over PubLayNet when annotation quality and category diversity matter. The ICDAR 2023 benchmark results make DocLayNet the most current standard for modern layout analysis evaluation.

## Sources
- Primary URL: https://github.com/DS4SD/DocLayNet
- Also on HuggingFace
- Key paper: Pfitzmann et al., "DocLayNet: A Large Human-Annotated Dataset for Document Layout Analysis," 2022.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §2.2
