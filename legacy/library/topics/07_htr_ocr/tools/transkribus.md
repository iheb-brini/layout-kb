---
type: tool
name: Transkribus
license: proprietary
language: Java
capabilities: [layout, text_line, htr, ocr]
last_release: "platform (freemium)"
last_release_date: 2025-01
active: true
url: https://transkribus.eu/
docker: false
status: drafted
last_updated: 2026-05-12
---

# Transkribus

## TL;DR
The largest-user-base platform for historical document HTR and layout analysis, operated by READ-COOP on a freemium credit-based model; open-source components (PyLaia, P2PaLA) are available but the full platform is proprietary.

## What it is / what it does
Transkribus is a platform for historical document transcription developed as part of the EU Horizon 2020 READ project and now operated commercially by READ-COOP. It provides a full pipeline: layout analysis, baseline detection, handwritten text recognition, keyword spotting, and collaborative annotation, accessible through a desktop client and increasingly through a web interface.

The platform uses a credit-based freemium model: free credits are limited, and large-scale processing requires paid credits. This creates a dependency risk for research reproducibility and long-term archival workflows.

Open-source components released alongside the platform include:
- **PyLaia** (`https://github.com/jpuigcerver/PyLaia`): LSTM-based HTR engine, Apache 2.0.
- **P2PaLA** (`https://github.com/lquirosd/P2PaLA`): CNN-based page layout analysis, GPL-3.0.
- **TranskribusBaseLineEvaluationScheme**: Evaluation tools for the cBAD baseline detection metrics.

The HTR engine has shifted from LSTM-based PyLaia toward transformer-based models in recent platform versions.

## When to use it
- When a large-scale, ready-to-use HTR platform with many pre-trained historical document models is needed.
- Collaborative transcription projects where a non-technical team needs a polished interface.
- When the Transkribus community model library has pre-trained models for the target document type.
- Short-term or low-volume processing where the free credit allocation suffices.

## When NOT to use it
- Research requiring full reproducibility and transparency — the platform's models are not always inspectable.
- Large-scale processing without budget for credits — the freemium model creates ongoing cost.
- Projects requiring open-source infrastructure with no proprietary dependencies — use eScriptorium + kraken instead.
- Arabic or non-Latin script manuscripts where community models are sparse — kraken has more flexible RTL support.

## How it connects
- Used by: many European archives and libraries for HTR production
- Related: escriptorium (open-source alternative), kraken (backend of eScriptorium), p2pala (open component)
- Datasets: cBAD (Transkribus baseline evaluation scheme used for metrics)

## Notes
Pricing model: as of 2024-2025, Transkribus operates on a credit system where automated processing consumes credits. Free tier provides limited credits per month; large digitization projects require subscription or pay-per-credit. This is a key reason the historical document research community has invested in open alternatives (eScriptorium, kraken). The READ-COOP cooperative structure means revenues support continued development.

## Sources
- Platform: https://transkribus.eu/
- PyLaia: https://github.com/jpuigcerver/PyLaia
- P2PaLA: https://github.com/lquirosd/P2PaLA
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
