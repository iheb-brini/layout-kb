---
id: dataset/badam
type: dataset
title: "BADAM (Baseline Detection in Arabic-script Manuscripts)"
aliases: ["BADAM", "Baseline Detection in Arabic-script Manuscripts Dataset", "Zenodo 3274428"]
blocks: [B3, B7]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/1907.04041   # s1
    where: "paper/arxiv-1907.04041 (Kiessling, Stökl Ben Ezra, Miller, HIP 2019, DOI 10.1145/3352631.3352648): Abstract and Sec. 2 'Dataset' first paragraph, PDF p. 1. Read in full 2026-12-19"
  - url: https://arxiv.org/pdf/1907.04041   # s2
    where: "Sec. 2.1 'Baselines and Arabic Typography', PDF pp. 1-3; Fig. 1 and Fig. 2, PDF p. 2"
  - url: https://arxiv.org/pdf/1907.04041   # s3
    where: "Sec. 2.2 'Data', PDF p. 3, incl. footnote 1 (labelme) and footnote 2 (printed as 'redacted')"
  - url: https://arxiv.org/pdf/1907.04041   # s4
    where: "Sec. 4 'Evaluation' and Table 1, PDF p. 5 (evaluation with the method of reference [14], Grüning et al. 2018, READ-BAD)"
  - url: https://zenodo.org/records/3274428   # s5
    where: "Zenodo record 3274428 read through https://zenodo.org/api/records/3274428 on 2026-12-19: title 'Baseline Detection in Arabic-script Manuscripts Dataset (BADAM)', creators Kiessling, Stökl Ben Ezra, Miller; version 1.0; publication_date 2019-07-09; license id cc-by-sa-4.0; access_right open; concept DOI 10.5281/zenodo.3274427, version DOI 10.5281/zenodo.3274428; description 'A freely licensed dataset of 400 annotated Arabic-script manuscript pages for baseline detection'; related identifier hal-02167164 (isDocumentedBy); one file badam.tar, 4,645,529,600 bytes, md5 02b9f8fbc1077e0c2d23bb1304c4931f"
  - url: runs/20261129-experimenter-kraken-badam-finetune/prepare_summary.json   # s6
    where: "This repository, E-B3-05 run: counts_in_release train 288 / val 32 / test 80; gt_lines train 10673 / val 985 / test 2712; lines_without_baseline 0 in every split"
  - url: runs/20261129-experimenter-kraken-badam-finetune/notes.md   # s7
    where: "This repository, E-B3-05 run notes: line 5 (80 test pages); lines 10-13 'Dataset notes' (PAGE Metadata block not well-formed XML, imageFilename points to the .path file; validation = seeded 10% of train); line 21 (downloaded by the owner by hand into $DATA_ROOT/badam/raw/, Zenodo refuses the DGX network); lines 22-23 (archives deleted after extraction); lines 25-26 (points attribute with trailing space, e.g. '682,539 694,676 ', makes kraken drop the line)"
  - url: results/results.csv   # s8
    where: "This repository, results/results.csv as of 2026-12-19: rows whose dataset column is dataset/badam (r-0201, r-0202, r-0404, r-0412, r-0421, r-0429, r-0437, r-0460 to r-0468, r-0571 reproduced; r-1398 to r-1400 and r-1639 to r-1641 reported); conditions column of r-0201 ('test = the paper's predefined 80 pages (the release's val/ folder)')"
  - url: https://api.crossref.org/works/10.1145/3352631.3352648   # s9
    where: "Crossref record read 2026-12-19: container-title 'Proceedings of the 5th International Workshop on Historical Document Imaging and Processing', event 'HIP '19', published 2019-09-20, authors Kiessling, Ezra, Miller"
  - url: https://arxiv.org/pdf/1907.04041   # s10
    where: "Sec. 3 'Method', first two paragraphs, PDF p. 3 (pixel classification into background or baseline)"
  - url: experiments/E-B3-05/eb305.py   # s11
    where: "This repository, commit 03400e7, function read_badam, lines 111-120: release tar layout badam/train/ (320 pages) and badam/val/ (80 pages); the 80-page val/ folder is used as the test split; validation for fine-tuning is a seeded sample of train"
links: [paper/arxiv-1907.04041, paper/doi-10-1109-icfhr2020-2020-00064, method/kiessling-2019-baseline-unet, method/kraken-blla, method/doc-ufcn, method/pp-ocrv5-det, method/pp-ocrv5-det-quad, method/surya, method/connectivity-aware-unetpp, method/unet-resnet34-smp, metric/cbad-f-value, metric/cbad-precision, metric/cbad-recall, dataset/read-bad, dataset/muharaf]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A public dataset of 400 annotated scanned page images of Arabic- and Persian-language manuscripts for text-line baseline detection. [s1]
- Introduced by Kiessling, Stökl Ben Ezra and Miller in `paper/arxiv-1907.04041` (HIP 2019). [s1] [s9]
- Pages come from 42 manuscripts in four digital collections; text lines are annotated as baselines (polylines). [s2] [s3]
- Annotation guidelines are adapted to Arabic script: heaping, per-word slanted baselines, marginal dislocation and poetry hemistichs. [s2]
- Released on Zenodo as record 3274428 (version 1.0, 2019-07-09). [s5]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical Arabic- and Persian-language manuscripts; medical treatises, logic/astronomy/arithmetic, prayer books and religious texts, law, illuminated poetry, chess treatises; mostly Naskh, rest Thuluth, Nastaliq, Kufic | [s3] |
| Sources of pages | 42 manuscripts: Qatar Digital Library 15, Walters Art Museum 13, Beinecke Rare Book and Manuscript Library 6, University of Pennsylvania Libraries 8; 10 pages per manuscript, except 4 shorter Beinecke manuscripts with 3 to 7 pages | [s3] |
| Pages (train/val/test) | 400 total; predefined random split 320 train / 80 test; no validation split defined in the paper | [s3] |
| Lines | 10770 lines; 3 to 176 lines per page (µ 30.3, σ 22.1) as stated in the paper | [s3] |
| Scan resolution | 200 dpi (QDL), 300 dpi (Walters, Beinecke), 500 dpi (University of Pennsylvania) | [s3] |
| Classes (exact list) | Baselines only: one line class, no region classes described; the paper's network labels pixels as background or baseline | [s2] [s3] [s10] |
| Annotation format | PAGE XML and bit-mask images; annotated with labelme | [s3] |
| Licence | Paper: "CC-BY-SA 2.0". Zenodo record: cc-by-sa-4.0 (Creative Commons Attribution-ShareAlike 4.0, https://creativecommons.org/licenses/by-sa/4.0/). The two disagree; see Known issues | [s3] [s5] |
| Access | direct (Zenodo, access_right open, no login) | [s5] |
| Download URL(s) and size | https://zenodo.org/records/3274428, one file badam.tar, 4,645,529,600 bytes (about 4.6 GB), md5 02b9f8fbc1077e0c2d23bb1304c4931f | [s5] |
| Official metric + eval script | Baseline P / R / F of the READ-BAD evaluation scheme (reference [14], Grüning et al. 2018), i.e. `metric/cbad-f-value`; the paper names no script or version | [s4] |

## Known issues (label noise, overlaps, leakage)
- Licence mismatch: the paper says CC-BY-SA 2.0, the Zenodo record says CC-BY-SA 4.0; this card records both, the owner decides which applies. [s3] [s5]
- The Zenodo link in the paper is printed as "redacted" (footnote 2); the record is found through the Zenodo search and links back to HAL hal-02167164. [s3] [s5]
- Line count: the paper states 10770 lines; our E-B3-05 parse of the release counts 10673 + 985 + 2712 = 14370 baselines over 400 pages. The cause is not known. [s3] [s6]
- Folder names: the release has a train/ folder (320 pages) and a val/ folder (80 pages); the paper calls the 80 pages the test set, so our runs use val/ as test (r-0201). [s3] [s8] [s11]
- Our E-B3-05 split is 288 train / 32 val (a seeded 10 % of the release's train/) / 80 test; the 32-page validation set is ours, not the release's. [s6] [s7] [s11]
- PAGE XML defects found in E-B3-05: Metadata block not well-formed XML, imageFilename points to the .path file, coordinates with trailing spaces inside `points` (kraken then drops the line). [s7]
- Script-specific guidelines: the hemistichs of a verse are one baseline (except 45-degree slanted half-verses), heaped elements with majority overlap and fragments dislocated into the margin get separate baselines. The paper does not compare these rules with cBAD/READ-BAD. [s2]

## Results in this repository
- Reproduced (17 rows): r-0201, r-0202, r-0412, r-0460, r-0461, r-0462 (`method/kraken-blla`); r-0404 (`method/doc-ufcn`); r-0421 (`method/pp-ocrv5-det`); r-0429 (`method/pp-ocrv5-det-quad`); r-0437 (`method/surya`); r-0463 to r-0465 (`method/connectivity-aware-unetpp`); r-0466 to r-0468 (`method/unet-resnet34-smp`); r-0571 (pixel vs object metric rank agreement). [s8]
- Reported: r-1398 to r-1400 (`method/kraken-blla`, ICFHR 2020 paper, P 0.932 / R 0.957 / F 0.944, split unstated). [s8]
- Reported by the dataset paper: r-1639 to r-1641 (`method/kiessling-2019-baseline-unet`, 80-page test set, P 0.941 / R 0.901 / F 0.924). [s4] [s8]

## Local copy (dataset agent fills)
- Not filled by a dataset agent. E-B3-05 notes say the owner downloaded BADAM by hand into `$DATA_ROOT/badam/raw/` on the DGX and the archive was deleted after extraction; no checksum of the extracted files is recorded. [s7]
