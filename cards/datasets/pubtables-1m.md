---
id: dataset/pubtables-1m
type: dataset
title: PubTables-1M
aliases: ["PubTables-1M", "PubTables1M", "bsmock/pubtables-1m"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://huggingface.co/datasets/bsmock/pubtables-1m/tree/35b1c097807e0b07ec5313879b85956b7b3890db
    where: "s1. HF dataset at commit 35b1c097: card licence cdla-permissive-2.0, not gated; README.md 'Files' section (18 tar.gz files, counts of XML files per split); file list with sizes and LFS sha256 (API ?blobs=true). Read 2026-12-17."
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s2. Table Transformer README at commit 16d124f (2023-09-07), section 'Training and Evaluation Data': folder layout and counts (detection 575,305 pages: train 460,589 / test 57,125 / val 57,591 XML; structure 947,642 crops: train 758,849 / test 93,834 / val 94,959 XML); MSR Open Data link. Repository licence MIT (GitHub API, code only). Read 2026-12-17."
  - url: https://msropendata.com/datasets/505fcbe3-1383-42b1-913a-f651b8b712d3
    where: "s3. Microsoft Research Open Data page, the original host (5 large tar.gz; download needs a browser-issued SAS token). Not used."
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s4. Introducing paper, arXiv v3 (added by scout, L-000148, 2026-12-19): Sec. 3 'Dataset statistics and splits' and 'Quality control', p. 6; Table 2, p. 6; Sec. 3 'Alignment' and 'Completion', p. 4; Sec. 3 'PubTables-1M' first paragraph, p. 4; end of Sec. 3 (multi-page tables), p. 7"
links: [method/table-transformer, paper/arxiv-2110.00061, concept/table-canonicalization]
created_by: dataset-agent
updated: 2026-12-19
dead_reason: null
---

## What it is

- Nearly one million tables from PubMed Central Open Access papers, with page-level table detection boxes and full structure annotations (rows, columns, spanning cells, headers) plus word boxes and text [s1] [s2]
- Two tasks: detection (page images, 575,305 pages) and structure recognition (cropped table images, 947,642 tables) [s2]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | HF `bsmock/pubtables-1m`, uploaded by the TATR authors as "the full set of archives" (README line 178); MSR Open Data packs the same data as 5 tar.gz, HF as 18 tar.gz | [s1] [s2] |
| Revision | `35b1c097807e0b07ec5313879b85956b7b3890db` | [s1] |
| Licence | CDLA-Permissive-2.0 (HF card). Code: MIT | [s1] [s2] |
| Full size | 117 GB in 18 tar.gz files | [s1] |
| Test split, detection | 57,125 PASCAL VOC xml; `PubTables-1M-Detection_Annotations_Test.tar.gz` 4,493,959 B (sha256 `6787eb4d…6b48`), `PubTables-1M-Detection_Images_Test.tar.gz` 7,437,273,840 B (sha256 `5010458b…d586`) | [s1] |
| Test split, structure | 93,834 PASCAL VOC xml; `PubTables-1M-Structure_Annotations_Test.tar.gz` 29,925,736 B (sha256 `be13440e…a384`), `PubTables-1M-Structure_Images_Test.tar.gz` 2,690,139,551 B (sha256 `6f711dc1…f568`) | [s1] |
| Split lists | `PubTables-1M-Detection_Filelists.tar.gz` 5,864,934 B, `PubTables-1M-Structure_Filelists.tar.gz` 9,665,473 B | [s1] |
| Words | Not split by train/val/test: `PubTables-1M-Detection_Page_Words.tar.gz` 6,499,115,858 B (words for each page image, "plus some unused files") and `PubTables-1M-Structure_Table_Words.tar.gz` 4,174,842,415 B (sha256 `dbab74fa…32f9`; words for each cropped table image) | [s1] |
| Minimum download for the test split | images + xml + filelists = 10,177,363,493 B (10.18 GB); with the table words 14,352,205,908 B (14.35 GB); with both words archives 20,851,321,766 B (20.85 GB); sums of the s1 file sizes | [s1] |

## Local copy (dataset agent fills)

Test split only, unpacked with the layout of `extract_structure_dataset.sh` under `$DATA_ROOT/pubtables-1m/raw/` (2026-12-17, 15 GB). Every archive's sha256 matched the HF pin; no archive copy is kept on the server.

| Folder | Files | Size |
| --- | --- | --- |
| `PubTables-1M-Detection/images` | 57,125 page JPG | 7.7 GB |
| `PubTables-1M-Detection/test` | 57,125 PASCAL VOC xml | 226 MB |
| `PubTables-1M-Structure/images` | 93,834 table-crop JPG | 3.1 GB |
| `PubTables-1M-Structure/test` | 93,834 PASCAL VOC xml | 916 MB |
| `PubTables-1M-Structure/words` | 93,834 `*_words.json`, test split only, cut from the table-words archive | 2.4 GB |

- File stems agree across the three structure folders and `test_filelist.txt`, and across the two detection folders and their `test_filelist.txt`. Both `*_filelist.txt` sets and `extract_structure_dataset.sh` are there too.
- Page words (`Detection_Page_Words`) were not fetched: detection AP needs no words.
- Drive `datasets/PubTables-1M/`: the original archives `Detection_Images_Test`, `Detection_Annotations_Test`, `Structure_Images_Test`, `Structure_Annotations_Test`, both `Filelists`, `extract_structure_dataset.sh`, plus `pubtables-1m-structure-test-words.tar.zst` (377,166,834 B, md5 `98f4643018480e0fde67d2cb5c7b4da1`; unpacks to `pubtables-1m/raw/PubTables-1M-Structure/words`). Each Drive md5 equals the md5 of the sha256-checked stream.

## Facts from the introducing paper (scout, L-000148, 2026-12-19)

- Source documents: PubMed Central Open Access articles, each with a PDF and an XML version; table structure comes from the XML's HTML table tags [s4]
- Split: random 80/10/10 at document level; TSR 758,849 / 94,959 / 93,834 tables; TD 460,589 / 57,591 / 57,125 pages (train / val / test), matching the README counts above [s4]
- 947,642 tables for TSR, 52.7% complex (at least one spanning cell); 40.1% were complex before canonicalization [s4]
- Canonicalization changed 34.7% of tables (65.8% of complex tables); see `concept/table-canonicalization` [s4]
- Quality control drops tables with overlapping rows or columns, mean normalized cell edit distance above 0.05, mean word-to-cell overlap below 0.9, or more than 100 objects; under 0.1% are discarded as outliers [s4]
- Cell boxes: text-cell boxes from aligning PDF characters with the XML text (Needleman-Wunsch); grid-cell boxes from row × column boxes, defined also for blank cells [s4]
- Tables spanning several pages are out of scope [s4]

## Open questions

- The table-words archive was counted locally as 947,642 members (dataset agent, 2026-12-17), but no run or log file holding that count is cited; curator L-000413 moved it here from the Facts table. The README only says one JSON per cropped table image "plus some extra unused files".
- Curator L-000413 (2026-12-19): the minimum-download sums were truncated (10.17 / 20.84 GB); corrected to the rounded sums of the HF file sizes.
