---
name: Table detection & structure recognition
type: topic
topic_slug: table
status: stub
last_updated: 2026-05-11
---

# Topic 05 — Table detection & structure recognition

## Scope

Detecting tables on a page, recovering row/column/cell structure (including hand-drawn and "implied" grids). Includes both modern table datasets (PubTables-1M, TableBank) and historical-specific datasets (GloSAT, Finnish Church Records, Riksarkivet).

## Key questions

- How well do modern table-structure methods (TableFormer, TATR) transfer to hand-drawn historical tables?
- For our Arabic samples 2.jpeg and 3.jpeg, the table grid is partially implied — which methods handle implicit ruling lines?
- Riksarkivet church records — what's their dominant structure, and which existing dataset most closely matches?

## Open gaps

- Hand-drawn / implied-grid datasets are scarce beyond GloSAT and Finnish Church Records.
- Cross-script table evaluation (Arabic, Hebrew) is essentially unstudied.

## Local notes

This topic is the M5 focus (Sept–Dec 2026). Aligns with supervisor's month-6+ table-layout direction and the Swedish National Archive collaboration.
