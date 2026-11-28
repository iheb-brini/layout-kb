---
type: method
name: GNN Text Line Segmentation (Mechi et al.)
family: gnn
task: [text_line]
year_introduced: 2023
authors: [Mechi, Mehri, Ingold, Essoukri Ben Amara]
key_paper: mechi-2023-gnn
code: []
status: drafted
last_updated: 2026-05-12
---

# GNN Text Line Segmentation (Mechi et al.)

## TL;DR
Constructs a spatial graph over connected components or superpixels and uses a graph neural network to classify edges as same-line or different-line, naturally handling curved text, variable spacing, and complex historical document layouts through graph topology.

## What it is / what it does
Mechi, Mehri, Ingold & Essoukri Ben Amara (ICDAR 2023) formulate text line segmentation as a graph edge classification problem. A graph is constructed where nodes represent connected components (or superpixels) and edges encode spatial relationships between neighbouring components: Euclidean distance, relative position, size ratio, and angular relationship.

A graph neural network classifies each edge as belonging to the same text line or to different text lines. The transitive closure of edges predicted as same-line groups components into text line instances. By operating on a graph structure rather than a pixel grid, the method can naturally accommodate curved text lines, variable inter-line spacing, and complex layouts that would require expensive per-pixel modelling in CNN/U-Net approaches.

The approach connects to the DIVA/Fribourg group (Ingold) that produced much of the foundational work on historical document datasets (DIVA-HisDB) and tools.

As of 2025, this is identified as an open research gap — no significant follow-up work to Mechi et al. 2023 has been published, making it a potential area for LTU contributions.

## When to use it
- Historical documents with complex layouts, curved baselines, and variable spacing.
- When spatial graph structure naturally represents the document's component topology.
- Few-shot scenarios where graph inductive bias reduces data requirements.
- When curved text lines make pixel-grid approaches expensive or inaccurate.

## When NOT to use it
- Simple printed documents where simpler methods (projection, U-Net) suffice.
- When connected component extraction is unreliable (heavy degradation, touching chars).
- Real-time requirements (GNN inference is more complex than simple convolutions).

## How it connects
- Related: docstrum (also uses k-NN graph of CC centroids, but with classical statistics instead of GNN), arunet (CNN alternative for baseline detection)
- Datasets: DIVA-HisDB; historical Arabic/Latin manuscript collections

## Notes
GNN text line segmentation is flagged as a key research gap for 2025 in the LTU project. The Mechi et al. paper is the only dedicated GNN work for text line segmentation, and the connection to the DIVA/Fribourg group (Ingold, who also co-authored with Liwicki at LTU) makes this a natural collaboration opportunity.

## Sources
- Mechi, O., Mehri, M., Ingold, R., & Essoukri Ben Amara, N. (2023). "Text Line Segmentation in Historical Document Images using Graph Neural Networks." ICDAR 2023.
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
