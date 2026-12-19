---
id: dataset/diva-hisdb
type: dataset
title: DIVA-HisDB
aliases: ["DIVAHisDB", "DIVA HisDB", "HisDoc layout dataset (CSG18, CSG863, CB55)"]
blocks: [B3, B7]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s1
    where: "Simistira et al., ICFHR 2016 (paper/doi-10-1109-icfhr-2016-0093), authors' copy, Internet Archive capture of 2024-03-26: Abstract and Sec. I, PDF p. 1"
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s2
    where: "Same paper, Sec. III 'Description of DIVA-HisDB' and Figs. 1-3, PDF p. 2; Sec. III.A-C, PDF p. 3"
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s3
    where: "Same paper, Sec. IV 'Creation of the DIVA-HisDB' and Fig. 4, PDF p. 3, continued PDF p. 4 left column; Tables I and II, PDF p. 4"
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s4
    where: "Same paper, Sec. V 'Layout analysis benchmark', PDF p. 4; Table III and the paragraph below it, PDF p. 5"
  - url: https://web.archive.org/web/20250503213901/https://diuf.unifr.ch/main/hisdoc/diva-hisdb.html   # s5
    where: "DIVA-HisDB project page of the DIVA group, University of Fribourg (Internet Archive capture of 2025-05-03; the live host diuf.unifr.ch did not answer on 2026-12-19): sections 'Download DIVA-HisDB' (12 per-manuscript zips with sizes, plus 'download all') and 'Download DIVA-HisDB private test' (ICDAR2017 competition private test, 'download all-private-test (117.2 MB)')"
  - url: https://web.archive.org/web/20250503213901/https://diuf.unifr.ch/main/hisdoc/diva-hisdb.html   # s6
    where: "Same page, section 'Terms of Use' (text read 2026-12-19); its 'Creative Commons License' link points to http://e-codices.unifr.ch/en/about/terms"
  - url: https://zenodo.org/records/19127869   # s7
    where: "Zenodo record API api.zenodo.org/records/19127869 read 2026-12-19: title 'DIVA-HisDB: A precisely annotated large dataset of challenging medieval manuscripts', DOI 10.5281/zenodo.19127869, published 2026-03-20, creators Simistira Liwicki, Foteini and Liwicki, Marcus, licence cc-by-4.0, access_right open, one file DIVAHisDB.tar.gz 1,295,308,933 bytes, md5 23a0e03fa885af887536b7632fe7592d; description lists CSG18, CSG863, CB55 and both reference papers"
  - url: https://www.unifr.ch/inf/diva/en/research/software-data/diva-hisdb.html   # s8
    where: "Current DIVA group page 'DIVAHisDB Dataset of Medieval Manuscripts', read 2026-12-19: description paragraph; links to the diuf.unifr.ch download page and the ICDAR2017 competition; no licence text on the page"
  - url: https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator   # s9
    where: "GitHub API repos/DIVA-DIA/DIVA_Layout_Analysis_Evaluator read 2026-12-19: description 'Layout Analysis Evaluator for the ICDAR 2017 competition on Layout Analysis for Challenging Medieval Manuscripts', licence LGPL-3.0, Java, last push 2019-05-17"
  - url: results/results.csv   # s10
    where: "This repository, results/results.csv after the L-000206 merge (2026-12-19): rows whose dataset column is dataset/diva-hisdb (26 reported, 79 reproduced)"
links: [paper/doi-10-1109-icfhr-2016-0093, paper/doi-10-1109-icdar-2017-223, method/n-light-n-cae, metric/class-wise-pixel-accuracy, metric/diva-layout-mean-iu, metric/cbad-f-value, method/kraken-blla, method/unet-resnet34-smp, method/connectivity-aware-unetpp, method/aru-net, method/dhsegment, paper/arxiv-2508.19162, paper/doi-10-1007-s10032-025-00526-w, paper/doi-10-1145-3355610]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- 150 annotated pages from three medieval manuscripts (50 each), built for layout analysis, text-line segmentation, binarization and writer identification. [s1]
- Made by the DIVA group, University of Fribourg, with e-codices and the Humanities faculty; introduced at ICFHR 2016 (`paper/doi-10-1109-icfhr-2016-0093`). [s1] [s2]
- Pages have complex layouts: a main text body plus marginal and interlinear glosses, additions and corrections. [s2]
- The data was also used for the ICDAR2017 Competition on Layout Analysis for Challenging Medieval Manuscripts, whose private test set is published on the project page. [s5] [s7]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Medieval manuscripts, digitized at 600 dpi, page size printed as "approximately 20 25 cm" (the operator between the numbers is missing in the PDF). CSG18 = St. Gallen, Stiftsbibliothek, Cod. Sang. 18, codicological unit 4 (Psalterium glossatum, 11th century, Latin, Carolingian minuscule). CSG863 = St. Gallen, Cod. Sang. 863 (Lucan's Pharsalia, second half of 11th century, Latin, Carolingian minuscule). CB55 = Cologny-Genève, Fondation Martin Bodmer, Cod. Bodmer 55 (Codex Guarneri, Dante, first half of 14th century, Italian and Latin, chancery script, one writer). Writers of CSG18 and CSG863: number "unspecified" | [s2] |
| Pages (train/val/test) | 150 pages, 50 per manuscript. Paper benchmark per manuscript: 20 train / 10 validation / 10 test, plus 10 held back for competitions (totals 60 / 30 / 30 / 30). The project page publishes a "private test" set of the ICDAR2017 competition; that it is exactly those held-back pages is not stated in the sources read | [s4] [s5] |
| Classes (exact list) | main text body; comments (marginal and interlinear glosses, explanations, corrections); decorations (every character or sign larger than a text line and/or written in red). Background is a fourth class in the paper's benchmark (Table III). Ground truth is multi-class: a pixel may carry more than one label | [s3] [s4] |
| Region counts (Table I) | main text body 4,377; decorations 1,537; comments 10,500; total 16,414 regions (CSG18 8,258; CSG863 3,224; CB55 4,905) | [s3] |
| Annotation format | Paper: ground truth in PAGE format, made with the semi-automatic tool GraphManuscribble: an initial annotation, a correction iteration, a full check and correction by an expert, then a final validation and correction iteration. Project page: per manuscript, image files, PAGE XML files, pixel-labelled image files, and PAGE XML files "for textline segmentation and baseline detection (Task 2 & Task 3)" | [s3] [s5] |
| Licence | **Sources disagree.** Project page 'Terms of Use': "publicly accessible and freely available for non-commercial research purposes", cite the ICFHR 2016 paper, and images follow the e-codices Creative Commons licence, which "permits the use of individual images for non-commercial purposes". Zenodo record 19127869 (published 2026-03-20, creators Foteini Simistira Liwicki and Marcus Liwicki): `cc-by-4.0`. Current unifr.ch page: no licence text | [s6] [s7] [s8] |
| Access | Direct: Zenodo record is open, no login. The project page links plain zip files | [s7] [s5] |
| Download URL(s) and size | Zenodo: https://zenodo.org/records/19127869 , one file DIVAHisDB.tar.gz, 1,295,308,933 bytes, md5 23a0e03fa885af887536b7632fe7592d. Project page (host unreachable 2026-12-19, archived): e.g. CB55 images 205 MB, CSG18 images 82.7 MB, CSG863 images 113 MB; private test, all files 117.2 MB | [s7] [s5] |
| Official metric + eval script | Paper benchmark: per-class pixel accuracy, (TP + TN) / all pixels (`metric/class-wise-pixel-accuracy`). ICDAR 2017 competition: the DIVA Layout Analysis Evaluator, github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator (Java, LGPL-3.0); its metric definitions come from the competition paper, which was not read for this card | [s4] [s9] |

## Reported results on it
- Paper baseline (N-light-N CAE, `method/n-light-n-cae`), row "average" of per-class pixel accuracy on the test set: CSG18 95.36 %, CSG863 96.98 %, CB55 94.31 %. [s4]
- These are r-1419 to r-1433 in `results/results.csv` (per class and average, three manuscripts). [s10]
- Other reported rows in `results/results.csv` that use `dataset/diva-hisdb` (11 rows): [s10]
  - r-0140 to r-0143: from `paper/doi-10-1007-s10032-025-00526-w` (review, Tables 12-13), ARU-Net, Alberti 2019, Nguyen 2022, Islam 2023. [s10]
  - r-0175 to r-0178: from `paper/arxiv-2508.19162` (Table 3), Connectivity-aware U-Net++, cBAD F-value. [s10]
  - r-0924, r-0926, r-0927: from `paper/doi-10-1145-3355610` (Table 4), Chen 2016, dhSegment, Alberti 2017. [s10]
- Reproduced rows (our runs, 79 rows): [s10]
  - r-0207 to r-0210: kraken blla, fine-tuned and stock, cBAD F-value, runs `20261129-experimenter-kraken-diva-*`. [s10]
  - r-0327 to r-0377: kraken blla (fine-tuned on 0, 3, 10 or 20 training pages), DIVA layout mean IU and cBAD F-value, runs `20261129-experimenter-e-b7-04-kraken*`. [s10]
  - r-0378 to r-0392: U-Net ResNet-34 (smp), runs `20261129-experimenter-e-b7-04-unet-*`. [s10]
  - r-0562 to r-0567 and r-0572 to r-0574: pixel vs object metric study, runs `20261217-experimenter-pixel-vs-object-*`. [s10]
- These ids were taken from `results/results.csv` on 2026-12-19 by filtering the `dataset` column. [s10]

## Known issues (label noise, overlaps, leakage)
- Licence: the project page restricts use to non-commercial research while the 2026 Zenodo record says CC BY 4.0; which one governs is not stated anywhere read. Under rule 7.5 this needs an owner decision before any redistribution, and no page goes into `probe/`. [s6] [s7]
- Classes overlap: the ground truth is multi-class, while the paper's baseline predicts one class per pixel and is scored against the multi-class labels. [s4]
- Category definitions follow layout, not paleography: display scripts and black majuscules are not decorations; overwritten corrections stay in main text, corrections above or below the line are comments; separation lines between glosses are not labelled. [s3]
- Class balance differs a lot by manuscript: decorations are 30 regions in CSG863 but 835 in CB55; comments are 63.97 % of regions but 41.37 % of pixel area. [s3]
- Pages with drawings in CSG18 and CSG863 were not selected. [s2]
- Two "test" sets exist: the paper's 10-page test set per manuscript, and the ICDAR2017 private test published on the project page. Results must say which one they use. [s4] [s5]
- The original download host (diuf.unifr.ch) did not answer on 2026-12-19; the archived page and the Zenodo record are the reachable sources. [s5] [s7]

## Open questions
- Whether the ICDAR2017 private test on the project page is exactly the 30 pages the paper held back for competitions (10 per manuscript) is not stated in the paper or on the page (curator, L-000206).
- The paper's "average" row for CSG863 (96.98 %) is not the mean of its four class values (96.90 %, curator arithmetic); the paper does not define the row (Table III).
- Definitions of the ICDAR2017 tasks (Task 1 pixel labelling, Task 2 text-line segmentation, Task 3 baseline detection) and of the evaluator's metrics: in the competition paper (DOI 10.1109/ICDAR.2017.223), not read; lead proposed in `leads/inbox/L-000028-3.json`.
- How the pixel-level ground truth encodes the classes (colour/bit layout) is not stated in the sources read.
- Whether the line ground truth covers the main text body only: our run notes say so ("competition Task 3"), but no primary source read here confirms it.
- Our run notes (`runs/20261129-experimenter-e-b7-04-kraken-cb55-n10-s0/notes.md`) report that the Zenodo tarball mirrors the lab website, holds every page twice (per-manuscript zips plus `all.zip`), with byte-identical doubles, and counts 20/10/10/10 pages per manuscript. A dataset agent should confirm and record this under "Local copy".
- Page images' pixel size is not given in the paper.

## Local copy (dataset agent fills)
