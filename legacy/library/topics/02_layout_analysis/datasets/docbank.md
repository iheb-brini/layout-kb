---
type: dataset
name: DocBank
year: 2020
pages: 500000
scripts: [latin]
languages: [English]
annotation_type: [words]
format: custom
license: open
url: https://github.com/doc-analysis/DocBank
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# DocBank

## TL;DR
A 2020 auto-generated token-level layout dataset of 500,000 arXiv scientific paper pages with 12 semantic categories — unique for providing word-level labels aligned with text content.

## What it is / what it does
DocBank was released in 2020 by Microsoft Research Asia. It contains 500,000 page images from arXiv scientific papers with token-level (word-level) layout annotations across 12 semantic categories: abstract, author, caption, date, equation, figure, footer, list, paragraph, reference, section, table, and title.

Annotations were generated automatically from LaTeX source files, which allows precise word-level category labels. This is distinct from PubLayNet's region-level approach and DocLayNet's human annotation — DocBank enables training multimodal models that jointly reason about text content and layout position.

## When to use it
- Training multimodal document understanding models (text + layout).
- When token-level semantic labels are needed (not just region bounding boxes).
- Pre-training language+layout models (e.g., LayoutLM-style architectures).

## When NOT to use it
- Historical documents — exclusively modern arXiv papers.
- When polygon or pixel-level annotations are needed (token-level bounding boxes only).
- When more than scientific paper layouts are needed — very domain-specific.

## How it connects
- Used by: LayoutLM, DocFormer, and related multimodal document models
- Improves on: PubLayNet (adds token-level labels and text content)
- Datasets: complements publaynet, doclaynet
- Related: publaynet, doclaynet

## Notes
DocBank's token-level annotation is its distinguishing feature. For transfer to historical documents, the semantic category labels (section, paragraph, equation, etc.) are conceptually applicable even if the visual domain differs greatly.

## Sources
- Primary URL: https://github.com/doc-analysis/DocBank
- Key paper: Li et al., "DocBank: A Benchmark Dataset for Document Layout Analysis," 2020.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §2.4
