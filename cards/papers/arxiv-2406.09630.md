---
id: paper/arxiv-2406.09630
type: paper
title: "Muharaf: Manuscripts of Handwritten Arabic Dataset for Cursive Text Recognition"
aliases: ["Muharaf paper", "Saeed et al. 2024", "doi:10.48550/arXiv.2406.09630"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2406.09630v2
    where: "s1: arXiv PDF v2 (cs.CV, 4 Feb 2025; journal_ref 'Published in NeurIPS 2024'), 28 pages, read in full 2026-12-19; location given on each line"
  - url: https://export.arxiv.org/api/query?id_list=2406.09630
    where: "s2: arXiv API entry: title, 9 authors, published 2024-06-13, journal_ref 'Published in NeurIPS 2024'. Fetched 2026-12-19"
  - url: https://zenodo.org/records/11492215
    where: "s3: Zenodo record (API): 'Muharaf-public', v1.0, 2024-06-07, license id cc-by-nc-sa-2.0, file list incl. public_1100_trained.zip and trial_15.zip (trained SFR weights). Fetched 2026-12-19"
  - url: https://api.github.com/repos/MehreenMehreen/start_follow_read_arabic
    where: "s4: GitHub API repo record: 'license': null, pushed_at 2025-09-08, 4 stars. Fetched 2026-12-19"
links: [dataset/muharaf, method/start-follow-read, metric/cer, metric/wer, concept/page-xml, dataset/badam, dataset/rasm-2018, dataset/arams-28k]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Introduces the Muharaf dataset: 1,644 historic handwritten Arabic page images, 36,311 annotated and transcribed text lines, 4,867 text regions (Sec. 1, p. 2; Table 3, p. 6). [s1]
- Each page has line polygons, line transcriptions and basic page elements, in PAGE-XML and ScribeArabic JSON (Sec. 5, pp. 7-8). [s1]
- 1,216 pages are public (CC BY-NC-SA 4.0); 428 are restricted under a proprietary licence (App. D.6, p. 22). [s1]
- Gives a full-page HTR baseline with Start, Follow, Read (SFR), measured by CER and WER (Sec. 6, Table 4, p. 9). [s1]
- Authors: Mehreen Saeed, Adrian Chan, Anupam Mijar, Joseph Moukarzel, Georges Habchi, Carlos Younes, Amin Elias, Chau-Wai Wong, Akram Khater; NC State, USEK, Lebanese Association for History (p. 1). [s1][s2]

## Task(s) addressed
- Main task is HTR (out of scope here, section 2); the dataset is carded because its line polygons are used for B3 text-line segmentation (Abstract, p. 1; Sec. 1, p. 2). [s1]
- The authors list text-line segmentation and layout detection among intended uses (Sec. 7, p. 10; App. F.5, p. 27). [s1]
- B7 (historical handwritten pages): page elements paragraph, floating, graphics, page number and signature regions (Sec. 5.1, p. 7). [s1]

## Method
- No layout method is proposed. The baseline is SFR (Wigington et al. 2018, ref. [35]): a start-of-line CNN, a line-follower CNN that tracks each line, and a CNN-BLSTM recogniser trained with CTC (Sec. 6, p. 9). [s1]
- SFR was also used inside annotation: after 500+ labelled pages its line and text predictions were given to transcribers for correction (Sec. 4, pp. 6-7). [s1]
- SOL and LF networks trained from scratch; the HW network was pretrained on synthetic Arabic lines from the Khaleej-2004 and Watan-2004 corpora (App. D.5, p. 22). [s1]
- Parameters: SOL 9M, LF 5M, HW 18M; each network fits an 8 GB GPU (Table 6, p. 23; Sec. 1, p. 2). [s1]

## Datasets used
- dataset/muharaf: full set with random (train, val, test) = (1500, 50, 96), and public part (1100, 50, 66), each with three random splits (Sec. 6, Table 4, p. 9). [s1]
- Cross-dataset (out of scope, HTR): KHATT, RASAM, RASM, IAM in App. E (Tables 6-7, p. 23); no numbers taken. [s1]

## Reported results
- Table 4 (p. 9), SFR, mean ± std over 3 random splits; 8 rows in results/inbox/L-000170.csv. [s1]
- Muharaf-public (1100, 50, 66): page CER 0.157 ± 0.008, WER 0.398 ± 0.007; line CER 0.181 ± 0.009, WER 0.430 ± 0.011 (Table 4, p. 9). [s1]
- Muharaf full (1500, 50, 96): page CER 0.134 ± 0.007, WER 0.353 ± 0.012; line CER 0.149 ± 0.004, WER 0.380 ± 0.004 (Table 4, p. 9). [s1]
- Line level uses pre-segmented ground-truth lines, so these line numbers do not test line detection (Sec. 6, p. 9). [s1]
- No line-segmentation or layout result is reported. [s1]

## Code and weights
- Dataset hub and download instructions: https://github.com/mehreenmehreen/muharaf (App. D, p. 20). [s1]
- ScribeArabic annotation tool: https://github.com/MehreenMehreen/ScribeArabic; JSON-to-PAGE-XML converter and viewer: https://github.com/mehreenmehreen/xml_converter; both CC BY-NC-SA 4.0 per the paper (App. D.2-D.3, D.6, pp. 21-22). [s1]
- SFR-Arabic: https://github.com/mehreenmehreen/start_follow_read_arabic, academic and research use, same terms as the original SFR code (App. D.4, D.6, pp. 21-22); GitHub reports no licence file. [s1][s4]
- Trained SFR weights and the three split folders are on Zenodo 11492215 (public_1100_trained.zip, trial_15.zip, public_1100_untrained.zip) (App. D.4, pp. 21-22). [s1][s3]

## Limitations stated by authors
- Writer identity and exact dates are not yet known for all documents (Sec. 7, p. 10). [s1]
- Line polygons are often automatic, loose and overlapping; some signature/floating annotations cover several lines; some marginal lines are not annotated (App. F.2, p. 25). [s1]
- Baselines were not marked by hand; a mid-line is computed from each polygon (Sec. 5.1, p. 7). [s1]
- Rare transcription errors remain; QA changed few characters (Table 9, p. 26). [s1]

## Leads raised
- leads/inbox/L-000170-1.json: `read_paper` Start, Follow, Read (Wigington et al., ECCV 2018, ref. [35]), line detection part. [s1]
- leads/inbox/L-000170-2.json: `download_dataset` dataset/muharaf (fill Local copy; check licence version). [s1][s3]
- No `chase_refs`: AraMS-28k lead L-000257 already chases Arabic-script line datasets. [s1]
