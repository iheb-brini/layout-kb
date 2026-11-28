---
type: dataset
name: CHURRO-DS
year: 2025
pages: 99491
scripts: [multi]
languages: [multi]
annotation_type: [transcription, reading_order]
format: custom
license: open
url: https://github.com/stanford-oval/Churro
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, reading_order]
priority: high
status: drafted
last_updated: 2026-07-05
---

# CHURRO-DS

## TL;DR
A 2025 Stanford breakthrough dataset of 99,491 historical document pages across 46 languages with page-level transcriptions in reading order — the largest historical reading-order resource available.

## What it is / what it does
CHURRO-DS (Comprehensive Historical Understanding via Reading-order Recognition and Organization) was released in 2025 by Stanford Oval Lab. It aggregates 99,491 pages of historical documents spanning 46 languages with page-level transcriptions that preserve reading order. Transcriptions include structural tags for marginal notes, figures, and lists (MarginalNote, Figure, List tags).

The scale and multilingual coverage make CHURRO-DS unprecedented for historical reading-order research. It enables training models that not only recognize text but also learn the canonical reading sequence across diverse historical document types.

## When to use it
- Training reading-order aware transcription models for historical documents.
- Multilingual historical HTR pre-training at scale.
- Experiments requiring structural/reading-order ground truth beyond individual lines.

## When NOT to use it
- When precise region polygon or baseline annotations are needed — CHURRO-DS provides page-level transcriptions with tags, not pixel-level segmentation.
- Individual-manuscript fine-tuning where specific script expertise matters more than scale.

## How it connects
- Used by: reading-order transcription models
- Improves on: all earlier historical reading-order datasets by scale and language diversity
- Datasets: complements textbite (reading order, Czech newspapers), catmus-medieval (medieval lines)
- Related: textbite, riksarkivet, catmus-medieval

## Notes
CHURRO-DS is identified as a breakthrough dataset in the source documents: "the largest historical reading order resource." The 46-language coverage is unique. The MarginalNote/Figure/List tags provide structural annotation beyond simple transcription, enabling document structure learning.

## Sources
- Primary URL: https://github.com/stanford-oval/Churro
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/missing_script_datasets.md` §Reading Order Datasets; `docs/01_original_prompt/layout_analysis_datasets.md` §Reading Order + Hierarchical
