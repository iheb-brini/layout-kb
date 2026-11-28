---
type: dataset
name: PubLayNet
year: 2019
pages: 360000
scripts: [latin]
languages: [English]
annotation_type: [regions]
format: coco
license: open
url: https://github.com/ibm-aur-nlp/PubLayNet
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# PubLayNet

## TL;DR
The de facto large-scale pre-training dataset for modern document layout detection: 360,000 pages of PubMed Central articles with 1.1 million COCO-format bounding boxes across 5 categories.

## What it is / what it does
PubLayNet was released by IBM Research in 2019. It contains approximately 360,000 page images from PubMed Central open-access biomedical articles, annotated with bounding boxes and polygons in COCO format across 5 layout categories: text, title, list, table, and figure.

Annotations were generated automatically by matching PDF parse trees with OCR output — not human-annotated. This auto-generation enables the large scale (360K pages) at the cost of occasional annotation noise. PubLayNet has been the de facto benchmark for modern document layout detection, with pre-trained models available via Detectron2, MMDetection, and LayoutParser.

The best published result on PubLayNet is approximately mAP@0.50 ~0.97 with DiT-Large fine-tuned, indicating the dataset is near-solved for in-domain evaluation.

## When to use it
- Pre-training layout detection models before fine-tuning on historical documents.
- Standard benchmark comparison for modern document layout analysis.
- Foundation for the modern-to-historical transfer pipeline.

## When NOT to use it
- Historical or handwritten documents — the visual domain gap is significant.
- When human annotation quality is critical (auto-generated annotations have noise).
- When more than 5 layout categories are needed — use doclaynet (11 categories) instead.

## How it connects
- Used by: DiT, Detectron2 fine-tunes, LayoutParser models, Table Transformer pre-training
- Improves on: earlier document datasets (PRImA, ICDAR sets) in scale
- Datasets: extended by doclaynet (more categories, human annotation); complemented by prima (PAGE XML detail)
- Related: doclaynet, docbank, prima

## Notes
PubLayNet is the most commonly used modern document layout pre-training source for transfer to historical documents. The recommended modern-to-historical pipeline is: pre-train on PubLayNet/DocLayNet → fine-tune on DIVA-HisDB/cBAD.

## Sources
- Primary URL: https://github.com/ibm-aur-nlp/PubLayNet
- Key paper: Zhong et al., "PubLayNet: Largest Dataset Ever for Document Layout Analysis," 2019.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §2.1
