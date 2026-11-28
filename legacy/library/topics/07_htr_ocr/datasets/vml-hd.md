---
type: dataset
name: VML-HD
year: 2017
pages: 680
scripts: [arabic]
languages: [Arabic]
annotation_type: [words]
format: custom
license: restricted
url: https://tc11.cvc.uab.es/datasets/VML-HD_1
url_status: verified
last_checked: 2026-10-15
topics: [htr_ocr]
priority: medium
status: drafted
last_updated: 2026-10-15
---

# VML-HD

## TL;DR
A 2017 Arabic historical manuscript dataset with 680 pages and 121,000+ sub-word bounding-box annotations, distributed through TC11 (IAPR Technical Committee 11).

## What it is / what it does
VML-HD (Vision and Machine Learning Historical Document dataset) was released in 2017 via TC11, the IAPR committee for document analysis. It contains 680 pages of Arabic historical manuscripts with sub-word level bounding box annotations — one of the larger Arabic manuscript datasets predating Muharaf.

The sub-word annotation granularity is distinctive: Arabic script naturally decomposes into sub-word groups (character clusters between spaces or ligature breaks) rather than isolated characters, making sub-word bounding boxes a natural annotation unit for Arabic HTR systems.

## When to use it
- Arabic sub-word or word spotting experiments.
- HTR system evaluation on older Arabic datasets for comparison with prior work.
- Training sub-word detection models for Arabic manuscripts.

## When NOT to use it
- When line-level or region-level annotations are needed (annotations are sub-word boxes, not line polygons or region masks).
- When open-access data is required — access is through TC11 which may require registration.
- Modern Arabic printed text — this is specifically a historical manuscript dataset.

## How it connects
- Used by: Arabic HTR evaluations, GAN-based text line segmentation papers (Ozseker et al. 2024 reported best results on VML-MOC, a related collection)
- Improves on: earlier sub-word level Arabic datasets
- Datasets: complements badam (baselines), muharaf (polygons + transcriptions)
- Related: muharaf, rasam, badam

## Notes
The TC11 access requirement means the dataset is not fully open. The companion collection VML-MOC (multiple orientations and challenges) is referenced in recent GAN-based Arabic text line segmentation work.

## Sources
- Primary URL: https://tc11.cvc.uab.es/datasets/VML-HD_1
- Verified 2026-10-15: page live (HTTP 200, correct dataset page). TC11 serves an incomplete TLS certificate chain, so strict clients (e.g. curl without -k) fail with "unable to get local issuer certificate"; browsers work. Earlier 2026-07-05 timeout was a host outage.
- Last checked: 2026-10-15
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Arabic/Islamic Manuscripts
