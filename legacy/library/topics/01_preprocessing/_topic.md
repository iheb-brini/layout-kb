---
name: Preprocessing
type: topic
topic_slug: preprocessing
status: stub
last_updated: 2026-05-11
---

# Topic 01 — Preprocessing

## Scope

Image-level cleanup that feeds the downstream pipeline: binarization, dewarping, denoising, deskewing, color separation (rubrication). Operates on raw page images and outputs cleaned images for layout / line detection.

## Key questions

- When does binarization help vs. hurt for downstream DL methods that can ingest grayscale or RGB directly?
- How well do DIBCO-trained methods generalize to non-Latin (Arabic, Hebrew, Syriac) scripts?
- For curved manuscripts (samples 4.jpeg, 6.jpeg), what dewarping methods preserve baseline curvature without introducing artifacts?

## Open gaps

- (to be filled as content lands; for now: most of the topic is a stub)

## Local notes

For our Arabic samples, red/black rubrication is a structural signal — a color-channel separation step belongs here before binarization.
