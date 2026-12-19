---
id: dataset/readingbank
type: dataset
title: ReadingBank
aliases: ["ReadingBank", "ReadingBank dataset", "LayoutReader ReadingBank"]
blocks: [B4]
status: found
scope: in
sources:
  - url: https://github.com/doc-analysis/ReadingBank/blob/b8882caf32bb4fa5b809566fb827d04525f54ad1/README.md
    where: "s1. Official README at commit b8882ca (2026-09-21): sections Download (link to HF zilongwang/ReadingBank; 'Our data can only be used for research purpose. Please DO NOT re-distribute our data.'; 'All the data in our dataset will be protected by Apache 2.0 license'; full page images need the authors' permission) and Statistics (Table 1, split 8:1:1, average words and BLEU bins). Read 2026-12-17."
  - url: https://huggingface.co/datasets/zilongwang/ReadingBank/tree/dc9308f00d87136714dc0c96be8edf850dc53d7d
    where: "s2. HF dataset at commit dc9308f0 (2024-08-26): card licence apache-2.0, not gated; dataset_info (test 50,009 examples, dev 49,994, train 399,997); file list with LFS sha256. Read 2026-12-17."
  - url: https://arxiv.org/abs/2108.11591
    where: "s3. Wang et al., 'LayoutReader: Pre-training of Text and Layout for Reading Order Detection', EMNLP 2021. Cited for provenance only; not re-read for this card."
  - url: runs/20261217-experimenter-layoutreader-readingbank/notes.md
    where: "s4. Run notes of E-B4-02, line 4 (HF revision dc9308f0, both test Parquet sha256 match the pins; src words in left-to-right, top-to-bottom order with 0-1000 boxes; gold = tgt_index). Added by curator L-000415, 2026-12-19."
  - url: resources/drive_inventory.csv
    where: "s5. Line 102: datasets/ReadingBank/readingbank-test.tar.zst, 166009337 B, md5 de5e89f1..., file id 1jLapyqR..., 2026-12-17T10:44:51. Added by curator L-000415, 2026-12-19."
  - url: experiments/E-B4-02/setup.sh
    where: "s6. Lines 6 and 55: ReadingBank test expected under $DATA_ROOT/readingbank/raw/data. Added by curator L-000415, 2026-12-19."
links: [paper/arxiv-2108.11591, method/layoutreader]
created_by: dataset-agent
updated: 2026-12-19
dead_reason: null
---

## What it is

- 500,000 pages of Word (DOCX) documents from the web; the reading order comes from the DOCX XML and the word boxes from the PDF rendering, aligned by a colouring scheme (weak supervision, not manual) [s1]
- Split 8:1:1 into train / validation / test [s1]
- The public release is text and layout only (words, boxes, order) in Parquet. Page images are not public apart from about 100 example pages [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Source | HF `zilongwang/ReadingBank`, linked from the official GitHub README | [s1] [s2] |
| Revision | `dc9308f00d87136714dc0c96be8edf850dc53d7d` | [s2] |
| Licence | Apache 2.0 (README and HF card), **plus the README's terms: research use only, do not re-distribute**. Keep the Drive copy private | [s1] [s2] |
| Test files | `data/test-00000-of-00002.parquet` 91,740,145 B (sha256 `f63d9eee…741d`), `data/test-00001-of-00002.parquet` 89,405,560 B (sha256 `8deb37a8…6500`) | [s2] |
| Full release | 1,754,141,144 B for the whole HF repository; of this, 1,754,136,052 B are the 19 Parquet files (train 15, dev 2, test 2), equal to `download_size` in dataset_info; the rest is README.md and .gitattributes (curator check 2026-12-19) | [s2] |
| Columns | `src`, `tgt`, `bleu`, `tgt_index`, `src_layout`, `tgt_layout`, `original_filename`, `filename`, `page_idx` (HF dataset_info features). `src` holds the words in left-to-right, top-to-bottom order with their boxes on a 0-1000 scale; the gold order is `tgt_index` (E-B4-02 notes line 4) | [s2] [s4] |
| Test counts (README) | 50,009 pages (sum of the four BLEU bins; HF dataset_info also gives 50,009 test examples); average 196.55 words, average BLEU 0.6972; BLEU bins 1,232 / 7,329 / 19,555 / 21,893 | [s1] [s2] |
| Test counts (measured 2026-12-17) | Row count, average words, average BLEU and BLEU bins measured on the local copy agree with the README and HF dataset_info values above; the other measured figures are listed under Open questions because no stats file records them | [s1] [s2] |

## Local copy (dataset agent fills)

- Server: `$DATA_ROOT/readingbank/raw/data/test-0000{0,1}-of-00002.parquet`, the path E-B4-02 reads (setup.sh lines 6, 55); both sha256 match the HF LFS pins (E-B4-02 notes line 4) [s6] [s4]
- Size of the two test files: 91,740,145 + 89,405,560 = 181,145,705 B (HF file sizes) [s2]
- Drive (private, as the README asks for no re-distribution): `datasets/ReadingBank/readingbank-test.tar.zst`, 166,009,337 B, md5 `de5e89f194dae35001159e9cf91414f2`, file id `1jLapyqRTPXMOvyZNXj4ae2_hkNIJo14Q` (drive_inventory.csv line 102) [s5] [s1]

## Open questions
- Curator L-000207 (2026-12-19): the dataset agent's local measurements (25,005 + 25,004 rows per test file, 37,878 distinct source documents, at most 502 words per page, `tgt_index` / `src_layout` / `tgt_layout` lengths equal to the word count on every row) have no stats file, run folder or log in the repository. Record them (for example in `data/readingbank/` stats or a run folder) so they can be sourced.
- Curator L-000415 (2026-12-19): these Local copy statements of the dataset agent have no record in the repository and were moved here: a copy of the HF `README.md` is kept in `$DATA_ROOT/readingbank/raw/`; train and dev were not downloaded; the Drive archive unpacks to `readingbank/raw/`; `src`/`tgt` are space-joined words and each box is `[x0, y0, x1, y1]`. The earlier "173 MB" matches 181,145,705 B only if read as MiB.
