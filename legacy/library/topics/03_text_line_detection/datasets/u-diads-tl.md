---
type: dataset
name: U-DIADS-TL
year: 2025
pages: unknown
scripts: [latin, syriac]
languages: [Latin, Syriac]
annotation_type: [lines]
format: custom
license: open
url: https://sites.google.com/view/icdar2025-fest
url_status: verified
last_checked: 2026-07-05
topics: [text_line]
priority: high
status: drafted
last_updated: 2026-07-05
---

# U-DIADS-TL

## TL;DR
The official text-line-segmentation benchmark of the ICDAR 2025 FEST few-shot competition — a line-annotated subset of U-DIADS-Bib built to test generalization from only 3 training pages per manuscript.

## What it is / what it does
U-DIADS-TL derives from u-diads-bib (Latin and Syriac Bible manuscripts) and adds text-line-level ground truth. It was constructed for severe data-scarcity evaluation: models train on as few as three annotated pages per manuscript and must generalize across complex two- and three-column layouts with marginal paratexts and heavy degradation. It is the canonical benchmark for topology-aware and few-shot line segmentation.

## When to use it
- **Few-shot** text line segmentation (3-page training regime).
- Benchmarking topology-aware losses (clDice / connectivity-aware) — see sterzinger-2025-fewshot.
- Comparing against ICDAR 2025 FEST competition entries (e.g. hookformer).

## When NOT to use it
- Large-data supervised training.
- Arabic-script evaluation (Latin/Syriac only).

## How it connects
- Used by: FEST 2025 competition (see zottin-2025-fest), sterzinger-2025-fewshot, hookformer
- Datasets: subset of u-diads-bib
- Related: cldice / connectivity-aware loss, arunet

## Notes
The FEST 3-page regime is directly useful for the project: it quantifies how few annotated pages are needed to adapt to a new manuscript style — the core question in the project's few-shot adaptation track.

## Sources
- Primary URL: https://sites.google.com/view/icdar2025-fest (FEST competition site, live 2026-07-05)
- Competition: "ICDAR 2025 Competition on FEw-Shot Text line segmentation (FEST)," arXiv:2509.12965
- Last checked: 2026-07-05
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Few-Shot Learning Frontier
