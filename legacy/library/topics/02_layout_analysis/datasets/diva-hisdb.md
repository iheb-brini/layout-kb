---
type: dataset
name: DIVA-HisDB
year: 2016
pages: 150
scripts: [latin]
languages: [latin]
annotation_type: [regions, binarization]
format: page_xml
license: CC-BY-4.0
url: https://zenodo.org/records/19127869
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# DIVA-HisDB

## TL;DR
Precisely annotated medieval manuscript dataset (150 pages, three manuscripts) with pixel-level region masks; the canonical historical-layout benchmark and a direct LTU lineage (Liwicki was a co-author).

## What it is / what it does
DIVA-HisDB ("Document Image Vision Adventure — Historical Document Benchmark") was introduced at ICFHR 2016 by Simistira, Seuret, Eichenberger, Garz, Liwicki, and Ingold. It comprises three medieval Latin manuscripts (CB55, CSG18, CSG863) with 150 pages total. Each pixel is labeled into one of four classes: main text body, decoration, comment (marginalia), and background. Annotations are precise polygons in PAGE XML.

Despite its small size, DIVA-HisDB remains a standard benchmark because the annotations are pixel-precise and the manuscripts cover three distinct visual styles, exposing generalization gaps.

## When to use it
- Evaluating pixel-level historical layout segmentation.
- Stress-testing methods on marginalia-heavy manuscripts.
- Cross-manuscript generalization studies (train on two, test on the third).

## When NOT to use it
- Modern document layout — use PubLayNet / DocLayNet.
- Arabic or non-Latin scripts — manuscripts are exclusively Latin medieval.
- When you need scale — 150 pages is too small for from-scratch training of modern transformers.

## How it connects
- Used by: dhsegment-torch, layout method comparisons
- Improves on: nothing direct (it's a benchmark, not a method)
- Datasets: complements cBAD (which is line-level)
- Related: HORAE, HJDataset

## Notes
LTU connection: Marcus Liwicki co-authored the introducing paper while at Fribourg / DIVA. DIVA-HisDB is essentially LTU's "home" dataset for historical layout.

## Sources
- Primary URL: https://zenodo.org/records/19127869 (official Zenodo record, CC-BY-4.0, published 2026-03-20)
- Note: former host https://diuf.unifr.ch/main/hisdoc/diva-hisdoc is dead (connection failure, 2026-07-05)
- Paper: Simistira et al., "DIVA-HisDB: A Precisely Annotated Large Dataset of Challenging Medieval Manuscripts," ICFHR 2016.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §6
