---
id: paper/arxiv-2608.26921
type: paper
title: "AraMS-28k: The Largest Publicly Released Line-Level Dataset of Historical Arabic Manuscripts with Margin and Insertion-Anchor Annotations"
aliases: ["AraMS-28k paper", "guechaoui2026arams28k", "doi:10.48550/arXiv.2608.26921"]
blocks: [B3, B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2608.26921v1
    where: "s1: arXiv PDF v1 (cs.CV, 27 Aug 2026), 17 pages, read in full 2026-12-19; location given on each line"
  - url: https://github.com/ArchaText/AraMS-28k-Dataset/blob/6041ed249ee596349c262a52b2c1497fa35cda6d/README.md
    where: "s2: README.md at commit 6041ed2 (2026-09-01): lines 15-21 (code only; data and HATFormer checkpoint on Hugging Face), 195-224 (citation, RefLAM arXiv 2608.25140), 226-230 (licence). Fetched 2026-12-19"
  - url: https://api.github.com/repos/ArchaText/AraMS-28k-Dataset
    where: "s3: GitHub API: created 2026-07-20, last push 2026-09-01, 4 stars, language Python, 'license': null; tree at 6041ed2 has no LICENSE file. Fetched 2026-12-19"
links: [dataset/arams-28k, dataset/muharaf, dataset/rasm-2018, dataset/badam, paper/arxiv-2608.25140, paper/arxiv-2406.09630]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces AraMS-28k: 14 books, 3,043 pages, 28,600 text lines (27,971 main, 629 margin) of historical Arabic manuscripts (Abstract, p. 1). [s1]
- Each line is labelled main or margin; 189 of 629 margin lines get an insertion anchor linking them to a main-text line, giving line-level non-linear reading order (Sec. 4, p. 8). [s1]
- Lines come with a diacritised reference transcription and a diacritic-normalised one (Sec. 4, p. 8). [s1]
- Reports HTR baselines (Kraken, HATFormer) and a cross-script CER gradient; defines no layout or reading-order protocol (Sec. 5, p. 10; Sec. 6, pp. 10-12). [s1]
- Authors: Mohamed Guechaoui, Mohamed Diaa Zellagui, Souleyman Chaib, Sahraoui Dhelim, ESI-SBA, Sidi Bel Abbes, Algeria (p. 1). [s1]

## Task(s) addressed
- B3 text lines: line geometry (baseline, polygon or box) is human-verified; the 548 page-validated pages hold every line and support line detection and segmentation (Sec. 5 'Supported tasks', p. 10). [s1]
- B4 reading order: main/margin labels and insertion anchors for reading-order recovery; annotations released without a protocol or baseline (Sec. 5, p. 10). [s1]
- B7 domain layouts: historical handwritten Arabic pages with marginalia (Sec. 1, pp. 1-2). [s1]
- Main purpose is HTR, which is out of scope here (HANDOVER section 2) (Sec. 6, p. 10). [s1]

## Method
- No layout method is proposed. The annotation pipeline RefLAM is described in a separate paper (arXiv 2608.25140): line segmentation with a model trained on Muharaf, page transcription by a multimodal LLM separating main and margin text, alignment to a clean reference giving a per-line confidence, human review of every line (Sec. 3.2, p. 4; ref. [1], p. 13). [s1]
- Two review tiers: page-validated (7 books, 548 pages, two reviewers per line) and line-validated (7 books, 2,495 pages, only perfectly aligned main lines kept) (Sec. 3.3, pp. 4-6). [s1]
- The line segmentation model used by RefLAM is a Muharaf-trained model, Zenodo 10.5281/zenodo.14295555 (Sec. 3.2, p. 4; ref. [13], p. 14). [s1]

## Datasets used
- dataset/arams-28k (introduced): fixed book-level splits, train 9 books, val 2, test 3 (Sec. 5, p. 9). [s1]
- dataset/muharaf: pretraining source of both HTR baselines and training data of the RefLAM line segmenter (Sec. 3.2, p. 4; Sec. 6, p. 10). [s1]
- Compared in Table 1 (pages / lines / insertion anchor): RASM2018 120 / 2,613 / No; RASAM 300 / 7,540 / No; KHATT 4,000 / 13,435 / No; Muharaf public subset 1,216 / 24,495 / No; AraMS-28k 3,043 / 28,600 / Yes (Table 1, p. 3). [s1]
- BADAM is cited as giving baseline annotations for about 400 pages (Sec. 2, p. 3). [s1]

## Reported results
- Only HTR character error rates on main-text lines, target `gt_normalized`, test split (Table 4, p. 11): Kraken overall 23.31%, HATFormer overall 26.74%, per test book 11.65-37.88%. [s1]
- Cross-script gradient for HATFormer: 6.48% CER on withheld pages of training books, 13.26 / 25.37 / 37.88% on unseen Ruq'ah / Naskh / Maghrebi books (Table 5, p. 12). [s1]
- These are text-recognition numbers, out of scope (HANDOVER section 2), so no rows were written to results/inbox/L-000155.csv. [s1]
- No layout, line-detection or reading-order number is reported (Sec. 5, p. 10). [s1]

## Code and weights
- Repository https://github.com/ArchaText/AraMS-28k-Dataset holds the schema, splits, HTR-data builder and HATFormer scripts; data is not stored there (README lines 15-21). [s2]
- The repository has no LICENSE file and GitHub reports no licence (API record, 2026-12-19). [s3]
- Fine-tuned HATFormer checkpoint: https://huggingface.co/Archatext/hatformer-arams28k (README line 21). [s2]
- Data: Hugging Face and Zenodo, DOIs 10.5281/zenodo.22095333 (full release) and 10.5281/zenodo.21499649 (HTR release) (Table 7, p. 17). [s1]

## Limitations stated by authors
- The line-validated subset is conditioned on OCR/reference agreement and plausibly biased toward cleaner scans and regular hands (Sec. 7, p. 12). [s1]
- About 70% of margin lines have no confident anchor, by design (Sec. 7, p. 12). [s1]
- One test book per script, so per-script CER may reflect book traits (Sec. 7, p. 12). [s1]
- Margin lines are about 2.2% of lines (629 of 28,600); margin-detection training needs resampling or class weighting (Sec. 7, p. 12). [s1]
- No evaluation protocol or baseline for layout analysis or reading-order recovery (Sec. 5, p. 10). [s1]

## Leads raised
- leads/inbox/L-000155-1.json: download_dataset dataset/arams-28k (fill "Local copy", conversion). [s1]
- leads/inbox/L-000155-2.json: read_paper arXiv 2608.25140 (RefLAM, ref. [1]). [s1]
- leads/inbox/L-000155-3.json: chase_refs paper/arxiv-2608.26921 (new benchmark). [s1]
