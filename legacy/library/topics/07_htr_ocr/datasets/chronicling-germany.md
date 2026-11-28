---
type: dataset
name: Chronicling Germany
year: 2024
pages: 693
scripts: [latin]
languages: [German]
annotation_type: [regions, lines, words]
format: page_xml
license: open
url: https://github.com/Digital-History-Bonn/
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# Chronicling Germany

## TL;DR
A 2024 German historical newspaper dataset (1852–1924) with 693 pages and 30,000+ annotated regions including layout polygons, text lines, and words.

## What it is / what it does
Chronicling Germany was released in 2024 by the Digital History Bonn group. It provides 693 pages of German historical newspapers spanning 1852–1924, annotated with layout polygons at multiple levels: regions, text lines, and words. The multi-level annotation makes it more comprehensive than many historical newspaper datasets that provide only one annotation granularity.

The dataset targets the specific challenges of German historical newspapers: Gothic/Fraktur print, multi-column layouts, historical spelling, and physical degradation from aging paper and printing processes.

## When to use it
- Layout analysis on German historical newspapers.
- Multi-level (region + line + word) annotation experiments.
- Fraktur/Gothic script layout research.
- Training or evaluating newspaper article segmentation models.

## When NOT to use it
- Non-German newspapers or manuscripts.
- When very large scale is required — 693 pages is modest.
- Modern newspaper layout (post-1924 typographic conventions differ significantly).

## How it connects
- Used by: German historical newspaper processing pipelines
- Improves on: earlier smaller German newspaper annotation datasets
- Datasets: complements textbite (Czech newspapers), chronicling america (US newspapers, not in library)
- Related: textbite, riksarkivet

## Notes
The Digital History Bonn group focuses specifically on German historical newspaper digitization and analysis. The 1852–1924 period spans the transition from purely handset Gothic type to early modern newspaper layouts.

## Sources
- Primary URL: https://github.com/Digital-History-Bonn/
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Historical Newspapers
