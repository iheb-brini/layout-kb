---
name: HTR / OCR
type: topic
topic_slug: htr_ocr
status: stub
last_updated: 2026-05-11
---

# Topic 07 — HTR / OCR

## Scope

Recognition / transcription of segmented text content. Kept narrow on purpose — this is a huge adjacent field; we only document what's directly relevant to evaluating the pipeline end-to-end. CER on a held-out manuscript style is the typical downstream metric.

## Key questions

- Which open HTR engines are competitive with Transkribus on Arabic-script historical material?
- How does HATFormer (2024, 8.6% CER) compare to kraken on the same Arabic test sets?
- For Swedish national archive material, what's the open-source equivalent of the Riksarkivet HuggingFace models?

## Open gaps

- Cross-engine benchmark on Arabic historical material with consistent test splits.

## Local notes

Per scope decision in design spec §1.3, this topic exists to **document and reference**, not to drive original research. Cards here exist so we can evaluate the pipeline end-to-end, not to compete with Transkribus / kraken / HATFormer.
