---
type: dataset
name: SDADDS-Guelma
year: 2024
pages: 9600000
scripts: [arabic]
languages: [Arabic]
annotation_type: [binarization, transcription, regions]
format: custom
license: CC-BY-4.0
url: https://zenodo.org/records/10896124
url_status: verified
last_checked: 2026-07-05
topics: [preprocessing, htr_ocr]
priority: high
status: drafted
last_updated: 2026-07-05
---

# SDADDS-Guelma

## TL;DR
A large-scale (~9.6M images) synthetic dataset of degraded Arabic documents (printed and handwritten) with explicit noise/degradation models — bleed-through, local noise, skew, and page curvature — plus multi-level ground truth.

## What it is / what it does
SDADDS-Guelma addresses the shortage of annotated historical Arabic data by algorithmically synthesizing over 9.6 million degraded document images on blank historical backgrounds. Each image carries controllable degradations (show-through/bleed-through, local noise, skew, curvature) and multi-level ground truth: textual transcription, pixel-level binary masks, and structural XML. It targets the full pipeline from binarization to end-to-end recognition.

## When to use it
- **Pretraining or augmentation for degradation/noise robustness** — directly on-target for the project's "many artifacts and noise" requirement.
- Binarization benchmarking with known clean/degraded pairs.
- Simulating bleed-through and page curvature at scale before fine-tuning on small real Arabic corpora (rasam, muharaf, vml-moc).

## When NOT to use it
- As a substitute for real manuscript evaluation — synthetic degradations only approximate real material decay; always validate on real data.
- Layout-complexity research (marginalia, reading order) — degradation is the focus, not complex layout.

## How it connects
- Used by: binarization and HTR robustness experiments
- Improves on: absence of large annotated degraded-Arabic corpora
- Datasets: pairs well with real Arabic sets (rasam, muharaf, vml-moc) for synthetic-to-real transfer
- Related: gan-augmentation (see recent-2024-2025 survey), leptonica

## Notes
The controllable degradation models make this a natural pretraining source for the noise/artifact half of the project's problem statement. Public release confirmed on Zenodo (2026-07-05).

## Sources
- Primary URL: https://zenodo.org/records/10896124 ("SDADDS-Guelma: A Multi-purpose Dataset for Synthetic Degraded Arabic Documents," published 2024-04-02, CC-BY-4.0)
- Paper: "SDADDS-Guelma: A large-scale dataset for degraded Arabic document analysis," Expert Systems With Applications, 2025
- Last checked: 2026-07-05
- Originally extracted from: `docs/deep-research-gemini/document_analysis_papers_extraction.md` §6
