---
id: method/cascadetabnet
type: method
title: CascadeTabNet
aliases: ["CascadeTabNet"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://eprints.soton.ac.uk/450279/1/GloSAT_HIPS2021_12_05_2021.pdf
    where: "s1. GloSAT HIP-2021 paper (paper/doi-10-1145-3476887-3476890), author-submitted version, read in full via Wayback snapshot 20260410095126: Sec. 2 p.2; Sec. 4 pp.3-4, Fig. 4 p.4, Table 2 p.4; pp.4-5 metric text and Eq. (1); Table 3 p.5; Sec. 6 p.5"
links: [paper/doi-10-1145-3476887-3476890, dataset/glosat, dataset/ctdar-2019, method/glosat-dbscan-postprocessing, metric/ctdar-weighted-f1]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A table detection and structure recognition model based on a cascade Mask R-CNN, introduced in arXiv 2004.12629 (ref. [9], Sec. 2 p.2 and p.6) [s1]
- This card is written from its use as a baseline in the GloSAT paper only; the primary paper is not yet carded (lead L-000157-3) [s1]

## Paradigm

- detection (Cascade R-CNN: backbone, region proposal network, three consecutive refining heads) (Sec. 4 p.3; Fig. 4 p.4) [s1]

## Inputs / outputs

- Page image → boxes for tables and, with an added cell class, for cells (Sec. 4 p.3) [s1]
- Does not return ruling lines, so row/col F1 cannot be computed without post-processing (Table 2 caption p.4) [s1]

## Key idea (≤5 lines)

- Not described in the GloSAT paper beyond the Cascade R-CNN design; see the primary paper (lead L-000157-3) [s1]

## Reported results

- GloSAT paper, Table 2: re-trained CascadeTabNet on GloSAT coarse / individual cells, cTDaR19 B1 / B2 and their aggregate; rows in results/inbox/L-000157.csv [s1]
- The GloSAT authors trained one model for full tables and one for cells, with frozen backbone and RPN (Sec. 4 pp.3-4) [s1]

## Code / weights

- GloSAT fine-tuned checkpoints (e.g. model_fulltables_only_GloSAT.pth, model_finecell_GloSAT.pth, model_coarsecell_GloSAT.pth) are in the GloSAT Zenodo models.zip; see code/stuartemiddleton-glosat-table-dataset [s1]

## Compute

- GloSAT training used one Nvidia Tesla V100 16 GB; 60 to 100 epochs (Sec. 4 pp.3-4) [s1]
