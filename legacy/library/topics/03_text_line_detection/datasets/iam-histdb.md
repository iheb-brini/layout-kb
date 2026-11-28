---
type: dataset
name: IAM-HistDB
year: 2016
pages: unknown
scripts: [latin]
languages: [Latin, German, English]
annotation_type: [lines, words, transcription]
format: custom
license: open
url: https://fki.tic.heia-fr.ch/databases/iam-historical-document-database
url_status: verified
last_checked: 2026-07-05
topics: [text_line, htr_ocr]
priority: medium
status: stub
last_updated: 2026-07-05
---

# IAM-HistDB

## TL;DR
A foundational historical HTR/line-segmentation database bundling the Saint Gall (9th c.), Parzival, and George Washington sub-datasets, known for extreme fading and pervasive bleed-through.

## What it is / what it does
IAM-HistDB is an early, widely used collection of annotated historical manuscript pages with line- and word-level ground truth and transcriptions. Its sub-datasets (Saint Gall, Parzival, George Washington) are longstanding benchmarks for HTR and line/word segmentation, and are frequently cited in degradation-robustness studies.

## When to use it
- Classic baselines and reproducibility against decades of prior line/word-segmentation results.
- Degradation robustness (fading, bleed-through).

## When NOT to use it
- Non-Latin scripts; modern large-scale deep learning (small by current standards).

## How it connects
- Datasets: predates cbad-2017/cbad-2019; complements diva-hisdb
- Related: projection-profiles, seam-carving (evaluated historically on these sub-sets)

## Sources
- Primary URL: https://fki.tic.heia-fr.ch/databases/iam-historical-document-database (verify in M2)
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Benchmark Datasets
