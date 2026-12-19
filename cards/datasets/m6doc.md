---
id: dataset/m6doc
type: dataset
title: M6Doc
aliases: ["M6Doc", "M^6Doc", "M6Doc dataset", "hiuyi/M6Doc"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2305.08719v2
    where: "s1 - Cheng et al., M6Doc, CVPR 2023, arXiv PDF v2 (21 pp.). Abstract p. 1; Table 1 p. 3; Sec. 3 pp. 3-4 (subsets, formats, sources, 6:1:3 split); Table 2 p. 4 (per-class counts per split); Sec. 4 pp. 4-5 (labels, guideline, 47 annotators, COCO format); Sec. 6.3-6.4 pp. 6-7; Table 3 p. 7; Supp. A p. 11 (annotation process); Supp. D p. 11 (note-v1/v2); Supp. Tables 1-3 p. 12 (label maps to DocBank, DocLayNet, PubLayNet); Supp. Sec. F p. 15 (drop cap); Supp. H p. 17 (labels per subset); Supp. Tables 20-28 pp. 19-21"
  - url: https://github.com/HCIILAB/M6Doc/blob/0f846733aac570bb42c1fc1b13eb3acd1239cf61/README.md
    where: "s2 - official README at commit 0f84673 (2026-09-14). Download table lines 15-21; access request lines 62-79; licence lines 83-84; guideline line 123; directory format lines 127-141. Repository has no licence file (GitHub API license: null)"
  - url: https://huggingface.co/api/datasets/hiuyi/M6Doc?blobs=true
    where: "s3 - Hugging Face API, revision 1f188a81929f6c407b6006f9e469748e287cea0e (lastModified 2026-09-14), read 2026-12-19: gated false; cardData license cc-by-nc-nd-4.0; M6Doc.zip 13,365,408,974 B, sha256 a9dbc1df7aefdb291cea394a72cca23cf8f8c0ed75883961ee15c5a014459f23; M6Doc_test.zip 4,026,173,251 B, sha256 2fa98856bb056b1115e176bbb209133a454b1cbe8428c2812f02ca7b28e5bb71"
  - url: runs/20261217-experimenter-b1-dataset-audit/notes.md
    where: "s4 - E-B1-01 structural audit notes (2026-12-17): lines 11-14 (M6Doc read from Drive zips, test box count 70,866), line 27 (2 near-duplicates), lines 31-33 (class overlap with DocLayNet), line 36 (licence, encrypted full zip), line 41 (train/val not checked; test zip holds 2,723 of 2,724 images, 0202_0000_0016.jpg missing)"
  - url: resources/storage.csv
    where: "s5 - row 'M6Doc' (basis measured, 2026-12-16): stored on Drive datasets/M6Doc/, full zip 13.4 GB, test zip 4.0 GB"
  - url: results/results.csv
    where: "s6 - rows with dataset 'dataset/m6doc', read 2026-12-19: r-0024 to r-0028, r-0030 (reported); r-0600 to r-0611, r-0771, r-0772 (reproduced); the M6Doc paper's own rows, merged by curator L-000412 as r-1822 to r-1894 (73 rows, 58 of them on dataset/m6doc)"
links: [paper/arxiv-2305.08719, method/transdlanet, method/hybridla, method/doclayout-yolo, method/yolo-doclaynet, method/aryn-deformable-detr, method/docling-heron, method/rtdetrv2, method/machine-judge-claude, dataset/doclaynet, dataset/publaynet, dataset/docbank, metric/coco-map, metric/coco-ap50, metric/coco-map-class-agnostic]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Manually annotated layout dataset of 9,080 modern document page images with 237,116 instances in 74 labels, introduced at CVPR 2023 (Abstract p. 1; Sec. 3 p. 3). [s1]
- Seven subsets: scientific article (11%), textbook (23%), test paper (22%), magazine (22%), newspaper (11%), note (5.5%), book (5.5%) (Sec. 3 p. 3). [s1]
- Three formats: PDF 64%, photographed 5%, scanned 31%; languages Chinese and English (Sec. 3 p. 3; Table 1 p. 3). [s1]
- Released by the Deep Learning and Visual Computing Lab, South China University of Technology. [s2]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Scientific articles (arXiv, keywords "Optical Character Recognition" and "Document Layout Analysis"); textbooks (2,080 scanned pages, 3 grades, 9 subjects); test papers (2,000); magazines (1,000 Chinese and 1,000 English, PDF, five publishers each); newspapers (500 PDF pages, People's Daily and Wall Street Journal); handwritten student notes (500 scanned pages); books (500 photographed pages, 50 books x 10 pages) (Sec. 3 pp. 3-4) | [s1] |
| Pages (train/val/test) | Total 9,080, split 6:1:3 (Sec. 3 p. 4). The paper gives no page count per split. Instances: train 143,040, val 23,210, test 70,866 (Table 2 p. 4). The released test zip lists 2,724 images, one of them missing | [s1] [s4] |
| Classes (exact list) | 74: QR code, advertisement, algorithm, answer, author, barcode, bill, blank, bracket, breakout, byline, caption, catalogue, chapter title, code, correction, credit, dateline, drop cap, editor's note, endnote, examinee information, fifth-level title, figure, first-level question number, first-level title, flag, folio, footer, footnote, formula, fourth-level section title, fourth-level title, header, headline, index, inside, institute, jump line, kicker, lead, marginal note, matching, mugshot, option, ordered list, other question number, page number, paragraph, part, play, poem, reference, sealing line, second-level question number, second-level title, section, section title, sidebar, sub section title, subhead, subsub section title, supplementary note, table, table caption, table note, teasers, third-level question number, third-level title, title, translator, underscore, unordered list, weather forecast (Table 2 p. 4; Table 2 also lists "background" with 0 instances) | [s1] |
| Labels per subset | scientific article 25, textbook 42, book 44, test paper 31, magazine ch 22, magazine en 24, newspaper ch 27, newspaper en 34, note 18 (Supp. H p. 17) | [s1] |
| Annotation format | MS COCO object-detection format (Sec. 4 p. 5). Release: `M6Doc/annotations/instances_train2017.json`, `instances_val2017.json`, image folders `train2017/`, `val2017/` (README lines 127-141) | [s1] [s2] |
| Licence | Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0), https://creativecommons.org/licenses/by-nc-nd/4.0/, "for non-commercial research purposes" (README lines 83-84); HF licence tag cc-by-nc-nd-4.0 | [s2] [s3] |
| Access | Test data: open, no password (`M6Doc_test.zip`). Full data: public but password-encrypted; the password is emailed after an application with an agreement signed and stamped by the institution and 1-2 recent publications, reviewed manually (README lines 15-21, 62-79). Under rule 7.5 this is form-only access | [s2] |
| Download URL(s) and size | https://huggingface.co/datasets/hiuyi/M6Doc : `M6Doc.zip` 13,365,408,974 B, `M6Doc_test.zip` 4,026,173,251 B (sha256 in sources). Baidu Netdisk mirror of the full set listed as 12.45 GB | [s3] [s2] |
| Official metric + eval script | COCO-style box and mask mAP, AP50, AP75 and recall (Table 3 p. 7). No evaluation script is named in the paper or README | [s1] [s2] |
| Annotation guideline | Over 170 pages; 47 annotators (Sec. 4 p. 5). Released as `guideline/guideline_chinese.pdf` (README line 123) | [s1] [s2] |

## Known issues (label noise, overlaps, leakage)
- Annotators disagreed on ambiguous cases: table vs paragraph without borders, figures with sub-figures, list item vs body text; the authors added rules for these cases and checked all data themselves (Sec. 4 p. 5). [s1]
- After the final check, inconsistent annotations to resolve were "within 5%" (Supp. A p. 11). [s1]
- Formulas inside paragraphs are annotated, so formula boxes lie inside paragraph boxes by design (Sec. 4 p. 5). [s1]
- Lists are one object per list, unlike DocLayNet's per-item List-item (Sec. 4 p. 5; Supp. Sec. C p. 11). [s1]
- Strong class imbalance: paragraph is 45.9% of training instances; bill, sealing line and correction have 3, 3 and 9 training instances (Table 2 p. 4). [s1]
- The book subset has one "drop cap" instance, so that class has AP "nan" on the book test set (Supp. Sec. F p. 15). [s1]
- The note subset had two label versions (note-v1 with 27 labels, note-v2 with 18); the paper does not say which one is released (Supp. D p. 11). [s1]
- Table 2 prints the formula training count as "1,3090" (p. 4); the class percentages imply 13,090. [s1]
- The release names its folders `train2017` and `val2017`, while the paper describes three splits (README lines 127-141; Sec. 3 p. 4). Which split `val2017` holds has not been checked. [s2] [s1]
- E-B1-01 audit: `M6Doc_test.zip` is missing `0202_0000_0016.jpg` (2,723 of 2,724 images); 2 near-duplicates found; train/val leakage not checked because the full zip is encrypted. [s4]

## Results on this dataset
- Reported in the M6Doc paper: 17 methods in Table 3 and per-subset TransDLANet scores (Table 3 p. 7; Supp. Table 10 p. 14). [s1]
- These are rows r-1822 to r-1894 (merged by curator L-000412; they also hold the paper's DocLayNet, PubLayNet and DocBank rows from Tables 4-5 and Supp. Tables 4-6). [s6]
- Reported elsewhere: r-0024 to r-0028 (HybriDLA, five backbones) and r-0030 (DocLayout-YOLO 2026 version). [s6]
- Reproduced, zero-shot from DocLayNet-trained detectors on the test zip, mapped to 11 DocLayNet classes or class-agnostic: r-0600 to r-0611. [s6]
- Reproduced, machine-judged label-issue audit on 200 test pages: r-0771 (pages with a label issue), r-0772 (issues per 100 boxes). [s6]

## Local copy (dataset agent fills)
- No dataset agent has filled this section yet. Earlier runs record copies on Drive `datasets/M6Doc/`: full zip 13.4 GB and test zip 4.0 GB. [s5]
- The full zip is ZipCrypto-encrypted; no password is recorded in this repository. [s4]

## Open questions
- Page counts per split (train / val / test) are not in the paper; only the 6:1:3 ratio and instance counts are. [s1]
- Which of the paper's splits the release's `val2017` corresponds to, and whether test is also inside `M6Doc.zip`. [s2]
- Which note-subset label version (v1 or v2) is in the release. [s1]
- Curator L-000412 (2026-12-19): set `verified`. Every tagged line was checked against s1 (arXiv v2 PDF, 21 pp., incl. the 74 Table 2 labels one by one and Supp. pp. 11, 15, 17), s2 (README at 0f84673, line numbers as cited; GitHub API licence null), s3 (HF API: sha 1f188a81, gated false, both sizes and sha256), s4 (run notes lines 11-14, 27, 31-33, 36, 41) and s5. Only the results pointer changed (inbox file merged as r-1822 to r-1894).
