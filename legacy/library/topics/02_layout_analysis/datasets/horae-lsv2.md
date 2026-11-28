---
type: dataset
name: HORAE-LSv2
year: 2024
pages: 555
scripts: [latin]
languages: [Latin, French]
annotation_type: [regions]
format: custom
license: open
url: https://zenodo.org/records/16919911
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# HORAE-LSv2

## TL;DR
A 2024 layout segmentation dataset for medieval Books of Hours with 555 images from 334 manuscripts, annotating 7 element types including text, decorations, and structural features in YOLO/CSV format.

## What it is / what it does
HORAE-LSv2 is the second layout segmentation release from the HORAE project (Heures, Oraisons, Analyses, Etudes), a joint initiative between EPFL DHLAB and IRHT (CNRS). It covers 555 page images drawn from 334 different medieval Books of Hours manuscripts, providing one of the most diverse sample sets for any historical layout dataset relative to its page count.

The dataset annotates 7 element types capturing the rich visual complexity of Books of Hours: main text, decoration, miniatures, historiated initials, structural borders, music notation, and other elements. Annotations are in CSV/YOLO format, which differs from the PAGE XML standard common in other historical document datasets.

## When to use it
- Layout analysis on richly decorated medieval manuscripts where standard text/non-text splits are insufficient.
- Training models to distinguish text from decorative and miniature elements.
- Evaluating cross-manuscript generalization (334 different manuscripts in 555 pages).

## When NOT to use it
- Baseline detection or line-level segmentation — annotations are region-level.
- When PAGE XML format is required — this dataset uses CSV/YOLO format.
- Arabic or non-Latin script manuscripts.

## How it connects
- Used by: YOLO-based layout detection models
- Improves on: HORAE v1 (fewer manuscripts, less diversity)
- Datasets: complements diva-hisdb (also medieval Latin but DIVA focuses on pixel-level rather than object detection)
- Related: diva-hisdb, catmus-medieval, u-diads-bib

## Notes
The HORAE project targets Books of Hours specifically because they are among the most common surviving medieval manuscripts and contain highly varied decorative programs. The diversity of 334 source manuscripts in only 555 pages means per-manuscript page count is very low — a deliberate choice to maximize visual style diversity.

## Sources
- Primary URL: https://zenodo.org/records/16919911
- Project: https://github.com/oriflamms/HORAE
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Medieval European Manuscripts; `docs/01_original_prompt/layout_analysis_datasets.md` §Medieval European Manuscripts
