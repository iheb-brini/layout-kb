---
type: dataset
name: BADAM
year: 2019
pages: 400
scripts: [arabic, persian, ottoman]
languages: [Arabic, Persian, Ottoman Turkish]
annotation_type: [baselines]
format: page_xml
license: open
url: https://zenodo.org/records/3274428
url_status: verified
last_checked: 2026-07-05
topics: [text_line]
priority: high
status: drafted
last_updated: 2026-07-05
---

# BADAM

## TL;DR
The primary public benchmark for baseline detection in Arabic-script historical manuscripts, covering ~400 pages with right-to-left polyline annotations in PAGE XML.

## What it is / what it does
BADAM (Baseline Detection in Arabic-script Manuscripts) was introduced at ICDAR 2019 by Benjamin Kiessling (the developer of kraken). It provides approximately 400 pages of historical manuscripts written in Arabic script — covering Arabic, Persian, and Ottoman Turkish texts. Baselines are annotated as right-to-left polylines in PAGE XML format, explicitly encoding text direction.

Arabic-script manuscripts present unique challenges beyond those in Latin-script corpora: right-to-left text direction, connected cursive script, diacritical marks appearing above and below the baseline, and frequent interlinear glosses that can touch adjacent lines. BADAM was created specifically to address the gap in non-Latin historical document datasets.

## When to use it
- Evaluating or training baseline detection models on Arabic-script manuscripts.
- The only public benchmark if working on Arabic, Persian, or Ottoman Turkish historical baselines.
- Testing right-to-left baseline handling in tools like kraken.
- Cross-script generalization experiments (train on cBAD, test on BADAM or vice versa).

## When NOT to use it
- Latin-script baseline detection — use cbad-2017 or cbad-2019.
- Region-level layout analysis of Arabic manuscripts — use rasam or muharaf instead.
- Large-scale training from scratch — 400 pages is small.

## How it connects
- Used by: kraken (RTL baseline detection evaluation)
- Improves on: no public Arabic baseline dataset existed before BADAM
- Datasets: complements rasam (region annotations), muharaf (polygonal lines)
- Related: cbad-2017, cbad-2019

## Notes
The LTU relevance is high: if the project scope extends to Arabic manuscripts (a stated interest), BADAM is the required baseline detection benchmark. Benjamin Kiessling also develops kraken, the main tool covering Arabic-script historical documents.

## Sources
- Primary URL: https://zenodo.org/records/3274428 (latest version; old record/3274427 redirects here, checked 2026-07-05)
- Key paper: Kiessling et al., "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts," ICDAR 2019.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §1.6
