---
type: dataset
name: HJDataset
year: 2021
pages: 250
scripts: [japanese]
languages: [Japanese]
annotation_type: [regions]
format: coco
license: open
url: https://dell-research-harvard.github.io/HJDataset/
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: low
status: drafted
last_updated: 2026-07-05
---

# HJDataset

## TL;DR
A 2021 Harvard DELL group dataset of ~250 pages of historical Japanese books (Meiji–Showa era) with 4,000+ bounding-box annotations across 7 layout categories in COCO format.

## What it is / what it does
HJDataset (Historical Japanese Document Layout Analysis Dataset) was created by the Harvard DELL (Data, Evidence, and Law Laboratory) group and released in 2021. It contains approximately 250 pages of historical Japanese books and periodicals from the Meiji to early Showa era (roughly 1868–1945), annotated with over 4,000 bounding boxes across 7 layout categories: main text, heading, page number, figure, caption, table, and running header.

Annotations are in COCO format. Pre-trained Detectron2 models are available through the LayoutParser model zoo, making HJDataset a ready-to-use starting point for Japanese historical layout experiments.

Japanese historical documents present unique layout challenges: vertical text columns reading right-to-left, mixed kanji/kana scripts, furigana (phonetic glosses above characters), and Western-influenced layouts from the Meiji period.

## When to use it
- Historical Japanese document layout analysis.
- Evaluating how well Latin-script layout models transfer to vertical Japanese text.
- LayoutParser integration (pre-trained weights available).

## When NOT to use it
- Modern Japanese documents (post-WWII typographic conventions differ).
- When scale is needed — 250 pages is small; no known larger public alternative.
- Arabic or European manuscript layouts.

## How it connects
- Used by: LayoutParser model zoo, Detectron2 fine-tuned models
- Improves on: no prior dedicated historical Japanese layout dataset
- Datasets: contrasts with publaynet/doclaynet (horizontal modern text)
- Related: publaynet, hisdoc-1b

## Notes
HJDataset is a niche but well-engineered dataset. Vertical text detection is a largely unsolved problem for Western layout analysis tools, making HJDataset useful for cross-script generalization research.

## Sources
- Primary URL: https://dell-research-harvard.github.io/HJDataset/
- Also available via LayoutParser model zoo
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §1.8
