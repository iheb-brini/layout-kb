---
type: dataset
name: HisDoc1B
year: 2025
pages: 3000000
scripts: [chinese]
languages: [Chinese]
annotation_type: [regions, chars]
format: json
license: CC-BY-NC-ND
url: https://github.com/SCUT-DLVCLab/HisDoc1B
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# HisDoc1B

## TL;DR
The largest historical document layout dataset in existence (2025): 3 million+ page images of Chinese historical books with book-level structure, punctuation, and character bounding-box annotations.

## What it is / what it does
HisDoc1B was released in 2025 by SCUT (South China University of Technology) DLVC Lab. It contains over 3 million page images from historical Chinese books with three levels of annotation: book-level structural metadata, punctuation marks, and character-level bounding boxes. Annotations are in JSON format and access is by application.

The sheer scale of HisDoc1B makes it the largest historical document dataset by page count. It targets Chinese historical books spanning multiple dynasties and printing styles, including both woodblock-printed and handwritten texts.

## When to use it
- Large-scale pre-training for Chinese historical document understanding.
- Character detection and recognition in Chinese historical books.
- Book structure understanding (chapter, section, column organization).

## When NOT to use it
- European or Arabic manuscripts — exclusively Chinese script.
- Immediate open access — requires application for data access; license is CC BY-NC-ND.
- Small-scale experiments where 3M+ pages is overkill.

## How it connects
- Used by: Chinese historical document analysis pipelines
- Improves on: earlier Chinese historical document datasets (M5HisDoc at 8,000 pages)
- Datasets: complements hjdataset (Japanese, much smaller), hisdoc-1b covers different script
- Related: hjdataset

## Notes
The scale of HisDoc1B (3M+ images, 1B+ characters — hence the name) is unprecedented for historical documents. The non-commercial restriction (CC BY-NC-ND) and application-based access may limit use in some research contexts. The dataset is primarily relevant for East Asian script research rather than the Latin/Arabic focus typical of LTU work.

## Sources
- Primary URL: https://github.com/SCUT-DLVCLab/HisDoc1B
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Multi-Script/Multilingual; `docs/01_original_prompt/layout_analysis_datasets.md` §East/South Asian
