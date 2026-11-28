---
type: dataset
name: MTHv2
year: 2020
pages: unknown
scripts: [chinese]
languages: [Chinese]
annotation_type: [regions, lines, chars]
format: custom
license: open
url: https://github.com/HCIILAB/MTHv2_Datasets_Release
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis, text_line]
priority: medium
status: stub
last_updated: 2026-07-05
---

# MTHv2

## TL;DR
A Chinese historical document dataset (Tripitaka Koreana + Ming-Qing archives) with dense, high-aspect-ratio vertical text lines — a standard benchmark for vertical-layout line detection.

## What it is / what it does
MTHv2 provides annotated Chinese historical pages characterized by dense, vertically-flowing text columns with extreme aspect ratios and rotation. Together with CHDAC and HDRC, it is the benchmark suite used to evaluate segmentation-based detectors (e.g. seghist / DB-SegHist) on non-horizontal, vertical reading orders.

## When to use it
- Benchmarking **vertical / rotated layout** robustness (a multi-orientation analogue to Arabic curved text).
- Segmentation-based text detection with high-aspect-ratio kernels.

## When NOT to use it
- Latin/Arabic script tasks; horizontal-only pipelines will underperform badly here.

## How it connects
- Used by: seghist (DB-SegHist SOTA on MTHv2/CHDAC/HDRC)
- Related: CHDAC, HDRC (sibling Chinese benchmarks)

## Notes
Relevant as a cross-script analogue: methods robust to Chinese vertical/rotated layouts often transfer insights to Arabic multi-orientation. Confirm year/page count in M2.

## Sources
- Primary URL: https://github.com/HCIILAB/MTHv2_Datasets_Release (verify in M2)
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §SegHist / Chinese Layouts
