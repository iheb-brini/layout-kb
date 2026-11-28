---
type: paper
key: mechi-2023-gnn
title: "Text Line Segmentation in Historical Document Images Using Graph Neural Networks"
authors: [Mechi, Mehri, Ingold, Essoukri Ben Amara]
year: 2023
venue: ICDAR
doi: ""
arxiv: ""
topics: [text_line]
introduces: [gnn-text-lines]
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Mechi et al. (2023) — GNN for Text Line Segmentation

## TL;DR
Models text line segmentation as a graph problem where connected components or superpixels are nodes and edges encode spatial relationships, using a GNN to classify edges as same-line or different-line — naturally handling curved text and variable spacing.

## What it is / what it does
The method constructs a graph over document components (connected components or superpixels) where nodes represent individual components and edges encode spatial relationships (distance, relative position, size). A Graph Neural Network is trained to classify each edge as connecting components within the same text line or belonging to different lines. Grouping same-line components produces the text line segmentation.

The graph-based formulation naturally handles curved text lines (no straight-line assumption), variable inter-line spacing (local edge decisions), and complex layouts through graph topology. The connection to the DIVA/Fribourg group (Rolf Ingold as co-author) links this work to the DIVA-HisDB benchmark and the broader historical document analysis community.

As of the 2024–2025 literature review, no direct follow-up to this paper had appeared, representing an identified research gap.

## When to use it
- Curved or irregular text lines where pixel-level U-Net methods struggle to produce clean instance separation.
- Documents with complex spatial relationships between components (marginalia, glosses, multi-column).
- When interpretable, graph-based reasoning about document structure is preferred.

## When NOT to use it
- As a production tool — this is a research prototype (2023); maturity/code availability should be verified.
- When speed is critical (GNN inference on large graphs can be slow).
- For simple printed documents where U-Net or projection methods suffice.

## How it connects
- Improves on: ARU-Net, dhSegment (instance separation via graph reasoning vs. superpixel clustering)
- Related: ogorman-1993-docstrum (Docstrum's k-NN graph can be seen as a precursor)
- Authors: Ingold (DIVA/Fribourg group) — related to simistira-2016-divahisdb

## Notes
Identified in the 2024–2025 survey (`docs/01_original_prompt/text_line_detection_2024_2025.md`) as an open research gap: "GNN for text lines — no follow-up to Mechi et al. 2023; wide open." This makes it a potentially high-value direction for the LTU project. The Mehri co-author has published related work on historical document texture features.

## Sources
- Originally extracted from: `docs/01_original_prompt/text_line_detection_2024_2025.md` §Confirmed Research Gaps, `docs/01_original_prompt/literature_study.md` §2.10
- Last checked: 2026-05-12
