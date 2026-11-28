---
id: dataset/handwritten-document-dataset-splits
type: dataset
title: Handwritten Document Dataset Splits
aliases: ["Pathirage et al. 2026 line-segmentation splits", "Mix dataset (Mix_ReNoNu)"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://zenodo.org/records/20289977
    where: "s1: Zenodo record, DOI 10.5281/zenodo.20289977 (concept DOI 10.5281/zenodo.20289976): title, creators, publication date, description, licence, access right, file list with sizes and md5; read through https://zenodo.org/api/records/20289977 on 2026-11-28"
  - url: https://arxiv.org/pdf/2611.24726v1
    where: "s2: PDF v1, 12 pages; section, table and page given on each line (same text as https://arxiv.org/html/2611.24726v1)"
  - url: https://github.com/LTU-Machine-Learning/Generalize_Text-line_Segmentation/tree/604674e589ba767300f3bfe9c2b7f8339ae52b5c
    where: "s3: repository README.md at commit 604674e (head of main, 2026-09-02), section 'Grid-Search' (example command paths); read 2026-11-28"
  - url: https://zenodo.org/records/22248705
    where: "s4: Zenodo record, DOI 10.5281/zenodo.22248705: title, resource type, creators, file list; read through https://zenodo.org/api/records/22248705 on 2026-11-28"
links:
  - paper/arxiv-2611.24726
  - dataset/norhand-v3
  - dataset/nuremberg-letterbooks
  - dataset/riksarkivet-bergskollegium-relationer-och-skrivelser
  - dataset/riksarkivet-goteborgs-poliskammare-fore-1900
  - dataset/read-2016
  - dataset/bentham-r0
  - metric/coco-map
  - metric/line-matched-cer
  - code/ltu-machine-learning-generalize-text-line-segmentation
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A split definition, not a new image collection: training, validation and test splits of seven existing handwritten datasets, released with `paper/arxiv-2611.24726` (record description; footnote 3, p. 4). [s1] [s2]
- The seven sets: NorHand-331861, NorHand-72702, Nuremberg LB 3, Riksarkivet Bergskollegium 1 and 2, Riksarkivet Göteborgs 1 and 2 (record description). [s1]
- The paper uses them, with Bentham and READ 2016, to test cross-dataset generalisation of text-line detectors (Sec. 3.1, p. 3-4; Table 1, p. 3). [s2]
- The paper also defines a "Mix" training set made of one third each of NorHand-331861, READ 2016 and Nuremberg LB 3 (Sec. 3.1, p. 4). [s2]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Historical handwritten pages: Norwegian letters and diaries of the 19th and early 20th century (NorHand v3 books 331861 and 72702); German letterbook of the early 15th century (Nuremberg LB 3); Swedish volumes "Bergskollegium Relationer och skrivelser" E3 10 and E3 11 (1718-1727) and "Göteborgs poliskammare före 1900" A II 12 (1880) and A II 1b (1869) (Sec. 3.1, p. 4) | [s2] |
| Pages (train/val/test) | NorHand 331861: 319 / 40 / 40; NorHand 72702: 292 / 37 / 37; Nuremberg LB 3: 433 / 55 / 53; Riksarkivet BK 1: 184 / 23 / 24; BK 2: 175 / 22 / 22; GBG 1: 208 / 26 / 27; GBG 2: 146 / 18 / 19 (Table 1, p. 3) | [s2] |
| Text lines (train/val/test) | NorHand 331861: 6,053 / 784 / 766; NorHand 72702: 6,069 / 792 / 753; Nuremberg LB 3: 12,820 / 1,759 / 1,604; Riksarkivet BK 1: 8,824 / 1,147 / 1,117; BK 2: 9,510 / 1,201 / 1,186; GBG 1: 14,166 / 1,753 / 1,915; GBG 2: 10,954 / 1,319 / 1,436 (Table 1, p. 3) | [s2] |
| Mix training set | 336 / 47 / 46 pages and 9,067 / 1,196 / 1,150 lines (Table 1, p. 3); not named in the Zenodo description | [s2] [s1] |
| Classes (exact list) | One class, text line (Sec. 3.2, p. 4: "n=1 as we are only predicting text lines") | [s2] |
| Annotation format | Not stated in the record; the only file is one archive, `splits.zip`, of 13,283 bytes (not opened by this lead) | [s1] |
| Licence | Creative Commons Attribution 4.0 International, as `cc-by-4.0` in the record metadata, https://zenodo.org/records/20289977; this covers the split record, the licences of the seven source datasets are not stated in it | [s1] |
| Access | direct (access right "open") | [s1] |
| Download URL(s) and size | https://zenodo.org/records/20289977, file `splits.zip`, 13,283 bytes, md5 7ef38f6a17f3391d40217303ede1d79f | [s1] |
| Official metric + eval script | None named in the record; the paper scores line detection with box mAP50:95 and a recognition-based CER (Sec. 3.2, p. 4-5) | [s1] [s2] |

- Record creators: Gayan H Pathirage, Stephan M. Unter, Simon Corbillé, Elisa Barney Smith; publication date 2026-05-19; resource type "Dataset". [s1]
- A fine-tuning use is built into the splits: for each target set the paper draws nested few-shot sub-splits of 10 and 50 training pages (Sec. 3.5, p. 6); whether those page lists are in the archive is not stated. [s2] [s1]
- The repository's example commands refer to the mixed set as `Mix_ReNoNu` (README.md, "Grid-Search"). [s3]

## Known issues (label noise, overlaps, leakage)
- At 13,283 bytes the archive is too small to contain page images (the seven sets total 2,200 pages in Table 1, p. 3), so the pages have to be obtained from the source datasets (NorHand v3, Nuremberg Letterbooks, Riksarkivet); the archive was not opened by this lead (file list). [s1] [s2]
- The four Riksarkivet sets were changed before splitting: double-page images were cut in the centre between text-line regions by an algorithm, with a few samples adjusted by hand; the record does not say whether the cut images or only page lists are provided (Sec. 3.1, p. 4). [s2] [s1]
- The Riksarkivet transcriptions were, to the authors' knowledge, produced automatically by an HTR model and not corrected in detail (footnote 2, p. 4). [s2]
- Bentham and READ 2016, the other two datasets of the paper, are not covered by the record (record description; footnote 3, p. 4). [s1] [s2]
- NorHand-331861 (training source) and NorHand-72702 (test target) are two books of the same NorHand v3 collection (Sec. 3.1, p. 4). [s2]
- Table 1 gives 336 training pages for Mix, while one third of the three source training splits (319, 350, 433 pages) is about 367 pages; the sampling rule is not described further (Table 1, p. 3; Sec. 3.1, p. 4). [s2]
- A second Zenodo record by the same creators, 10.5281/zenodo.22248705, carries the same title "Handwritten Document Dataset Splits" but has resource type "Model" and holds three weight files, no splits; see `paper/arxiv-2611.24726`, "Code and weights". [s4]

## Local copy (dataset agent fills)
- Not downloaded by this lead; `download_dataset` proposed in `leads/inbox/L-000020-2.json`. [s1]
