---
type: dataset
name: Finnish Church Records
year: 2025
pages: 200000
scripts: [latin]
languages: [Finnish, Swedish]
annotation_type: [tables, transcription]
format: custom
license: open
url: https://github.com/TurkuNLP/finnish-migration-data
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, table]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# Finnish Church Records

## TL;DR
A 2025 Finnish migration record dataset with 200,000 page images and 6 million entries, with table detection and cell classification annotations for historical church records.

## What it is / what it does
The Finnish Church Records dataset (TurkuNLP Finnish Migration Data) was released in 2025 by TurkuNLP at the University of Turku. It covers approximately 200,000 images of Finnish church migration records (muuttaneet — departure and arrival records) containing around 6 million individual entries. Annotations include table detection bounding boxes and cell classification labels.

Finnish church migration records are a critical source for genealogical and demographic research and are systematically preserved in Finnish archives. The records are structured as tabular forms with handwritten entries, combining printed table templates with cursive handwriting.

## When to use it
- Training table detection models for historical handwritten/printed hybrid tabular records.
- Cell-level information extraction from historical forms.
- Nordic historical document analysis combining table and HTR tasks.
- Finnish/Swedish script recognition in administrative contexts.

## When NOT to use it
- Non-tabular historical document layouts.
- Languages other than Finnish or Swedish historical administrative records.
- When very detailed cell-level polygon precision is needed (bounding box annotations).

## How it connects
- Used by: Finnish archival digitization pipelines, TurkuNLP HTR research
- Improves on: earlier Finnish church record datasets without table structure annotations
- Datasets: complements kansallisarkisto (broader Finnish archive coverage), glosat (also historical tables)
- Related: kansallisarkisto, riksarkivet, glosat

## Notes
This dataset is directly relevant to Nordic archival digitization and complements the Kansallisarkisto and Riksarkivet datasets. The combination of table detection and HTR annotations is rare for historical documents.

## Sources
- Primary URL: https://github.com/TurkuNLP/finnish-migration-data
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Historical Tables
