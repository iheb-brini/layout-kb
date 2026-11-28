---
name: Layout Analysis
type: topic
topic_slug: layout_analysis
status: drafted
last_updated: 2026-05-11
---

# Topic 02 — Layout Analysis

## Scope

Detection and classification of layout regions on a document page: main text block, columns, titles, marginalia (side and interline), figures, decorations, page borders, page numbers. Operates after preprocessing and feeds into text line detection (03), table detection (05), and reading order (06).

Includes both "Manhattan" layouts (clean columns, rectangular regions) and non-Manhattan layouts (Arabic-style chunks, fanning text, embedded marginalia).

## Key questions

1. **Classical baselines** — XY-cut and whitespace rectangles remain top-3 on Shafait et al. (2008); how do they fare on our Arabic samples?
2. **DL paradigm choice** — semantic-seg (dhSegment, ARU-Net) vs. instance-seg (Mask R-CNN) vs. foundation models (DiT, HI-SAM) for historical layouts.
3. **Cross-cultural generalization** — methods trained on Latin / European data fail on Arabic-script layouts; what's the cheapest path to adaptation?
4. **Interline marginalia** — tiny glosses between main lines are essentially unstudied at the layout level.

## Open gaps

- **Foundation model adaptation** for historical documents: DiT, LayoutLMv3 are trained on modern docs only.
- **Hierarchical layout** with marginalia, glosses, captions as nested regions — no canonical dataset; DocLayNet has 11 classes but only modern.
- **Arabic-style "chunked" layouts** — Samples 4.jpeg / 6.jpeg need fundamentally different segmentation than Latin pages.

## Local notes

Marcus Liwicki was on the DIVA-HisDB paper (Simistira, Liwicki, Ingold, 2016) — LTU has a direct line into this topic via the DIVA legacy. dhSegment was developed at EPFL DHLAB; less active since 2022 but still the most widely-used historical-doc layout tool.

## Open gap detail (from initial assessment)

Per `reports/01_original_prompt/initial_assessment.md`: modern document methods achieve >0.95 mAP on PubLayNet, but DIVA-HisDB performance lags at 0.85–0.92 mean IoU due to the 50× dataset-size gap. Layout analysis for historical documents is underdeveloped compared to modern documents.
