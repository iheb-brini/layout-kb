# E-B2-03: six layout detectors under one protocol on DocLayNet, M6Doc and D4LA (2026-12-17)

**Question.** How do the methods rank when data, metric code, hardware and input size are identical?
**Answer.** The DocLayNet ranking does not carry over. M6Doc and D4LA agree with each other but not with DocLayNet: Heron, last on DocLayNet, is first on both. YOLO26-L, first on DocLayNet, falls to fifth or sixth.

Every cell uses the same scorer (E-B2-02 `eval_coco.py`) and the same DGX A100. Each model runs at its released input size and from one shared software stack. The protocol is in config.yaml; tables are in table.md and metrics.json.

## Main table (COCO mAP@[.5:.95], %)

| method | DocLayNet | M6Doc mapped | D4LA mapped | M6Doc agnostic | D4LA agnostic |
|---|---|---|---|---|---|
| doclayout-yolo (released) | 76.3 | 23.7 | 17.7 | 42.2 | 42.1 |
| yolo-doclaynet (YOLO26-L) | **77.3** | 21.5 | 14.1 | 43.4 | 44.9 |
| aryn-deformable-detr | 74.4 | 21.9 | 16.3 | 38.9 | 37.9 |
| docling-heron | 68.9 | **32.0** | **35.4** | **46.6** | **47.9** |
| ours-doclayout-yolo-15ep | 74.5 | 22.8 | 13.2 | 39.7 | 35.0 |
| ours-rtdetrv2-r50-12ep | 76.3 | 25.7 | 22.1 | 45.7 (M6Doc 42.8) | 45.7 |

Notes on the table:
- "Mapped" uses the ignore variant: the source classes with no DocLayNet counterpart become ignore regions. The drop variant gives the same ranking, 0.3–2 points lower.
- In the last row, the M6Doc agnostic score is 42.8 and the D4LA agnostic score is 45.7.

Kendall tau (tau-a, 6 methods) of each ranking against DocLayNet:
- M6Doc mapped −0.20, D4LA mapped −0.20;
- M6Doc agnostic 0.33, D4LA agnostic 0.07;
- DocLayNet agnostic 0.87.

M6Doc against D4LA: 0.73 mapped and 0.73 agnostic.

## Findings

1. **DocLayNet rank does not predict out-of-domain rank.**
   - The DocLayNet top three (YOLO26-L 77.3, DocLayout-YOLO 76.3, our RT-DETRv2 76.3) lie within 1 point of each other.
   - On M6Doc and D4LA, Heron leads by 6–13 points mapped and 1–3 points agnostic.
   - YOLO26-L, best on DocLayNet, is sixth on M6Doc mapped and fifth on D4LA mapped.
2. **The class map costs much more than localisation does.** Mapped scores (13–35) are about half the agnostic ones (35–48). Much of the drop is label disagreement between taxonomies, not missed regions. Both maps are ours (written before scoring and stored in this folder), so the mapped numbers carry our mapping choices. The agnostic view does not.
3. **Heron's lead is consistent but has a likely cause in training data.**
   - Heron's training set is likely larger and more varied than DocLayNet alone. This is UNVERIFIED: the model card was not re-read for this note, and the claim needs a read_paper lead on arXiv 2509.11720. Heron is also the only model with extra classes (Form, Key-Value Region, Code, Checkbox), which are dropped here.
   - The D4LA pages are RVL-CDIP business documents (forms, letters, memos), the same kind of pages that made the other detectors collapse in E-B2-01.
   - So "Heron generalises better" is a fair reading of the numbers. "The RT-DETR architecture generalises better" is not.
   - Our RT-DETRv2 (DocLayNet only) is second everywhere, ahead of every YOLO model on both foreign sets. That is the one architecture-level signal: same training data as the YOLO models, better transfer.
4. **Our fine-tunes match the releases on DocLayNet, but not further out.**
   - ours-YOLO (15 epochs) is 1.8 points below the released DocLayout-YOLO on DocLayNet.
   - Its gap is about the same on M6Doc (0.9) but wider on D4LA (4.5 mapped, 7.1 agnostic), which fits the shorter schedule having learnt less general features.
   - The release also used DocSynth-300K pre-training, with a schedule that is not public.
5. **Speed and memory** (inference loop, released batch, M6Doc 2,723 pages; D4LA in metrics.json):

   | method | s/page | peak GPU MB |
   |---|---|---|
   | ours-RT-DETRv2 | 0.031 | 6,878 |
   | YOLO26-L | 0.154 | 3,610 |
   | ours-YOLO | 0.159 | 922 |
   | DocLayout-YOLO | 0.184 | 2,814 |
   | Heron | 0.230 | 2,562 |
   | Aryn | 0.365 | 24,964 (batch 8) |

   - The RT-DETRv2 figure is batch-32 throughput. The YOLO-family numbers are one image at a time (DocLayout-YOLO's fork has no batched predict).
   - The machine was heavily loaded (load average about 250), so CPU-side pre- and post-processing is slow for all.

## Caveats

- **DocLayNet** uses the existing test predictions of E-B2-02 and E-B2-04: same settings and DGX, made 2026-11-28 to 12-13 under the original per-method venvs, rescored here. The scores reproduce the earlier rows exactly (r-0189 to r-0200, r-0487, r-0491). M6Doc and D4LA were predicted today from one shared venv (torch 2.4.1). For the released models, the venv differs from E-B2-02's torch 2.5.1.
- **M6Doc:** 1 of 2,724 test images is missing from the release zip and is excluded. M6Doc list boxes cover whole lists, while DocLayNet List-item is per item. Newspaper headlines are mapped to Section-header.
- **D4LA:** RegionKV, RegionList and Catalog are ignored. The document "Number" and PageNumber are mapped to header or footer by position.
- **maxDets = 100** (the COCO default) truncates the dense newspaper and magazine pages of M6Doc for every method alike.
- One run per method. There are no confidence intervals; with 2,000–5,000 pages per set, the gaps of 5 or more points in finding 1 are well above page-sampling noise (not formally tested).

## Files

config.yaml, command.txt, env.txt, log.txt, metrics.json (all views, per-class AP, speed per dataset), table.md, m6doc_to_doclaynet.json, d4la_to_doclaynet.json.
- Predictions on M6Doc, D4LA and the probe set (COCO results JSON, all scores) and the per-view score files are on Drive: experiments/E-B2-03/E-B2-03-outputs.tar.zst.
