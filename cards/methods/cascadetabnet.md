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
  - url: https://github.com/stuartemiddleton/glosat_table_dataset/blob/5cb52d2abbdf09a3a2430c4c42fbec8e550627c5/README.md
    where: "s2. README at commit 5cb52d2 (added by curator L-000208): line 10 (checkpoints downloaded from Zenodo), lines 271, 330, 341 (inference commands naming the checkpoint files)"
  - url: https://zenodo.org/records/5363457
    where: "s3. Zenodo record 5363457, file list via the Zenodo API, read 2026-12-19 (added by curator L-000208): models.zip 3,271,985,790 B, datasets.zip 1,929,000,920 B, LICENSE 2,044 B"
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

- GloSAT paper, Table 2: re-trained CascadeTabNet on GloSAT coarse / individual cells, cTDaR19 B1 / B2 and their aggregate; rows r-1547 to r-1583 of results/results.csv (CascadeTabNet rows: r-1547, r-1548, r-1555, r-1556, r-1563, r-1564, r-1571, r-1572) [s1]
- The GloSAT authors trained one model for full tables and one for cells, with frozen backbone and RPN (Sec. 4 pp.3-4) [s1]

## Code / weights

- The GloSAT README says model checkpoints are downloaded from Zenodo (line 10) and runs inference with model_fulltables_only_GloSAT.pth, model_finecell_GloSAT.pth and model_coarsecell_GloSAT.pth (lines 271, 330, 341) [s2]
- Zenodo record 5363457 holds models.zip (3,271,985,790 B); its file list inside the zip was not read [s3]
- No code card yet (proposed `code/stuartemiddleton-glosat-table-dataset`) [s2]

## Open questions

- Curator check L-000208 (2026-12-19): the checkpoint-name line was tagged to the GloSAT paper, which names no files; it now cites the README and Zenodo. Whether models.zip contains those exact files is not checked [s2] [s3]
- The GloSAT paper cites CascadeTabNet as [9] in Sec. 2 (p.2) but as [7] (TableBank) in Sec. 4 (p.3); the reference list gives arXiv 2004.12629 as [9] (p.6) [s1]

## Compute

- GloSAT training used one Nvidia Tesla V100 16 GB; 60 to 100 epochs (Sec. 4 pp.3-4) [s1]
