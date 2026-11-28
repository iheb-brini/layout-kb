---
name: Reading order
type: topic
topic_slug: reading_order
status: stub
last_updated: 2026-05-11
---

# Topic 06 — Reading order

## Scope

Sequencing detected text regions or lines into the correct reading order. Critical for downstream HTR / NLP. Includes geometric rules, graph-based ordering (P2PaLA, PRImA tools), learning-based methods (LayoutReader), and the recent CHURRO-DS dataset (Stanford 2025, 99K pages with reading-order transcriptions across 46 languages).

## Key questions

- Is there *any* learning-based reading-order method validated on historical manuscripts with marginalia / glosses? (Survey suggests no.)
- Can CHURRO-DS be used to train a generalizable reading-order model that transfers to under-represented scripts?
- How well does kraken 7.0's hybrid neural reading order work on Arabic right-to-left layouts?

## Open gaps

- **The biggest open gap in the field** per `docs/01_original_prompt/literature_study.md` §10. No learning-based method demonstrated on historical manuscripts with complex marginalia.

## Local notes

Highest research-impact opportunity per the initial assessment. M4 includes a dedicated survey (`surveys/learning-based-status.md`).
