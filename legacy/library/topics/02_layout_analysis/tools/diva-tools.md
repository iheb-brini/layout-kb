---
type: tool
name: DIVA Tools
license: open
language: Python
capabilities: [layout, text_line]
last_release: "unknown"
last_release_date: 2021-01
active: false
url: https://github.com/DIVA-DIA
docker: true
status: drafted
last_updated: 2026-05-12
---

# DIVA Tools

## TL;DR
Suite of evaluation, annotation, and web-service tools from the DIVA group at University of Fribourg (Marcus Liwicki's former group); historically central to the ICDAR 2017 medieval manuscript layout competition and the DIVA-HisDB dataset.

## What it is / what it does
The DIVA (Document, Image and Video Analysis) group at the University of Fribourg produced a suite of open-source tools for historical document analysis research:

- **DIVA Layout Analysis Evaluator:** Pixel-level evaluation tool used in the ICDAR 2017 competition on Layout Analysis for Challenging Medieval Manuscripts. Computes IoU, precision, recall, F1 for overlapping class categories (main text, decorations, comments, background).
- **DIVA Line Segmentation Evaluator:** Text line segmentation evaluation, also from ICDAR 2017.
- **DIVAServices:** RESTful web service framework for DIA methods. Methods are packaged as Docker images and exposed via a standardized API, enabling method sharing without dependency issues (~20 methods available).
- **DivAnnotation:** Layout annotation and transcription tool for historical document images.
- **DIVA-HisDB:** The 150-page medieval manuscript dataset with pixel-level annotations (separate from the tools but distributed by the same group).
- **DeepDIVA / DIVA-DAF:** Deep learning frameworks for reproducible DIA experiments (DeepDIVA is deprecated; DIVA-DAF is the active successor).

## When to use it
- Evaluating layout analysis methods on the DIVA-HisDB benchmark (DIVA Layout Analysis Evaluator).
- Accessing pre-packaged DIA method implementations via REST API (DIVAServices).
- Research at or collaborating with former DIVA group members (Marcus Liwicki is now at LTU).

## When NOT to use it
- New annotation projects — eScriptorium or Aletheia are more mature annotation platforms.
- Modern document analysis — the tools are specifically tailored to historical manuscripts.

## How it connects
- Datasets: DIVA-HisDB (primary target dataset)
- Related: dhsegment-torch (commonly benchmarked against DIVA evaluators), prima-tools (evaluation methodology peers)

## Notes
Strong LTU relevance: Marcus Liwicki was part of the DIVA group at University of Fribourg that created DIVA-HisDB and these tools. The DIVA-DAF framework is the active deep learning successor to DeepDIVA. DIVAServices Docker-based method sharing is an interesting reproducibility model.

## Sources
- GitHub org: https://github.com/DIVA-DIA
- DIVA Group: https://www.unifr.ch/inf/diva/en/
- Layout Evaluator: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
