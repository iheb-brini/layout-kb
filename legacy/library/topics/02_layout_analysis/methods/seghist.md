---
type: method
name: SegHist
family: transformer
task: [layout, text_line]
year_introduced: 2024
authors: [Hu, Wei, Gao, Wang]
key_paper: hu-2024-seghist
code: []
status: drafted
last_updated: 2026-07-05
---

# SegHist

## TL;DR
A general segmentation-based framework for Chinese historical document text-line detection; combined with DBNet++ it becomes **DB-SegHist**, achieving SOTA on CHDAC, MTHv2, and HDRC with strong robustness to rotation and dense vertical layouts.

## What it is / what it does
SegHist targets Chinese historical documents, whose text lines have unusually high aspect ratios and dense **vertical** reading columns. Integrated with DBNet++ — which trains on shrunk text regions and dynamically expands them at inference via a predicted threshold mask — the resulting DB-SegHist transfers advanced scene-text-detection performance to historical documents. It is notably robust to document rotation and layout density, outperforming horizontal-biased models on vertical layouts.

## When to use it
- **Vertical / rotated / high-aspect-ratio** layouts (Chinese, and as a cross-script analogue to non-horizontal Arabic).
- Segmentation-based detection where kernel shrink/expand handles touching lines.

## When NOT to use it
- Latin baseline detection (the cBAD polyline family fits better).

## How it connects
- Improves on: DBNet/DBNet++ scene-text detectors, applied to documents
- Datasets: mthv2, CHDAC, HDRC
- Related: seamformer, hookformer

## Notes
The rotation/vertical robustness is conceptually relevant to the project's multi-orientation Arabic problem even though the script differs. Authors confirmed via arXiv (Hu, Wei, Gao, Wang, Peking University; 2026-07-05).

## Sources
- Paper: "SegHist: A General Segmentation-based Framework for Chinese Historical Document Text Line Detection," ICDAR 2024. arXiv:2406.15485.
- Code: https://github.com/LumionHXJ/SegHist
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md`; `docs/deep-research-gemini/Historical Text Line Detection Research.md` §SegHist
