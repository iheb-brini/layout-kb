---
type: dataset
name: U-DIADS-Bib
year: 2023
pages: 200
scripts: [latin, syriac]
languages: [Latin, Syriac]
annotation_type: [regions, binarization]
format: custom
license: open
url: https://sites.google.com/view/avml-lab-udiadsbib
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# U-DIADS-Bib

## TL;DR
A 2023 dataset of 200 Bible manuscript pages in Latin and Syriac with pixel-precise 6-class layout segmentation — the only public dataset combining Latin and Syriac script layout annotations.

## What it is / what it does
U-DIADS-Bib (Unique and DIfficult Ancient Documents from Syriac and biblical manuscripts) was released in 2023 and covers approximately 200 page images from Latin and Syriac Bible manuscripts. Each pixel is assigned to one of six layout classes representing the distinct structural elements of these manuscripts: main text, marginalia, interlinear text, decoration, initials, and background.

The Syriac component makes U-DIADS-Bib unique among public historical layout datasets — Syriac script (a right-to-left Semitic script related to Aramaic) has almost no other dedicated layout dataset. This dataset is referenced in several 2024-2025 text line segmentation papers as a few-shot learning benchmark.

## When to use it
- Multi-class pixel-level layout segmentation on manuscripts with complex marginalia.
- The primary benchmark for Syriac layout analysis.
- Few-shot learning experiments (cited in Sterzinger et al. 2025 for 3-image few-shot TLS with 200% improvement).

## When NOT to use it
- Arabic or Persian script (Syriac is a distinct script despite visual similarity to Arabic in some forms).
- When large training sets are needed — 200 pages total.
- Baseline or line-level detection tasks (pixel-level region masks are the annotation type).

## How it connects
- Used by: few-shot text line segmentation research (Sterzinger et al. 2025)
- Improves on: no prior public Syriac layout dataset
- Datasets: complements diva-hisdb (pixel-level Latin manuscripts), horae-lsv2 (Books of Hours)
- Related: diva-hisdb, catmus-medieval

## Notes
The Syriac coverage is this dataset's primary unique contribution. Given LTU's interest in under-represented scripts, U-DIADS-Bib is directly relevant. The few-shot connection (Sterzinger et al. achieved 200% improvement with 3 training images using UNet++ + connectivity-aware loss) is also relevant for small-data manuscript scenarios.

## Sources
- Primary URL: https://sites.google.com/view/avml-lab-udiadsbib
- Sterzinger et al. 2025: https://arxiv.org/abs/2508.19162 (few-shot TLS using U-DIADS)
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Medieval European Manuscripts; `docs/01_original_prompt/missing_script_datasets.md` §Syriac; `docs/01_original_prompt/text_line_detection_2024_2025.md`
