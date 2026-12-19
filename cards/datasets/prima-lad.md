---
id: dataset/prima-lad
type: dataset
title: PRImA Layout Analysis Dataset
aliases: ["PRImA dataset", "Layout Analysis Dataset (PRImA)", "PRImA-LAD", "PrimaLayout", "dataset/prima-layout"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Dataset.pdf   # s1
    where: "Introducing paper (paper/doi-10-1109-icdar-2009-271), authors' copy, pp. 296-300, read in full 2026-12-19. Location given on each line."
  - url: https://www.primaresearch.org/datasets/Layout_Analysis                                  # s2
    where: "PRImA 'Layout Analysis Dataset' page, fetched 2026-12-19: title, subtitle 'A realistic contemporary document dataset', Overview paragraph, Related Publications"
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s3
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 1 p. 109:2, Table 3 p. 109:23, Sec. 5.1 p. 109:24, Table 4 p. 109:28. Read 2026-12-19. Secondary source."
links: [paper/doi-10-1109-icdar-2009-271, concept/page-xml, paper/doi-10-1145-3355610]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A dataset of contemporary scanned documents with region-level ground truth, made "primarily for the evaluation of layout analysis (physical and logical) methods" (Overview) [s2]
- Introduced in `paper/doi-10-1109-icdar-2009-271` (Abstract, p. 296) [s1]
- Emphasis on magazines and technical/scientific publications, plus forms, bank statements and advertisements (Sec. 2.1, pp. 296-297) [s1]
- Regions are isothetic polygons in PAGE XML, with region metadata (Sec. 2.4, pp. 298-299) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Magazine pages (news, business, technology) and technical articles (journals, conference proceedings); also forms, bank statements, advertisements (Sec. 2.1, pp. 296-297) | [s1] |
| Pages, total | 1240 ground-truthed images in 2009; ratio magazine : technical = 7 : 1 (Sec. 2.1, p. 297). The current size was not checked | [s1] |
| Pages (train/val/test) | No split defined in the introducing paper (whole paper read). Splits used by later papers belong on those papers' cards | [s1] |
| Image properties | Scanned at 300 dpi, 24-bit colour; deskewed, cropped; bilevel versions made with the ABBYY FineReader engine binarisation (Sec. 3.1, p. 299) | [s1] |
| Classes (exact list) | Region types of the format: text, image, line drawing, graphic, table, chart, separator, maths, noise, frame (Sec. 2.4, p. 298). Text regions carry a logical label, e.g. heading, paragraph, caption, footer, "among others" (p. 299). The list of labels actually present in the data was not checked | [s1] |
| Region granularity | Highest-level text regions are paragraphs; text lines, words and glyphs can also be represented (Sec. 2.4, p. 298) | [s1] |
| Annotation format | PAGE XML (isothetic polygons), schema at http://schema.primaresearch.org/PAGE/ (Sec. 2.4, pp. 298-299; ref [9]) | [s1] |
| Page metadata | Database fields: bibliographic, imaging (scanner, bit depth, resolution), layout features (images/graphics, number of columns, font sizes), administrative (copyright holder) (Sec. 2.2, p. 297) | [s1] |
| Licence | Not stated in the paper; not found on the dataset page read. Open question for the dataset agent | [s1] [s2] |
| Access | Web front end with browse/search; selected items bundled into a zip on the fly (Sec. 2.3, p. 298). The PRImA page links "Access the dataset"; whether login is needed was not checked | [s1] [s2] |
| Download URL(s) and size | http://dataset.primaresearch.org/ (Sec. 4, p. 300). The PRImA page has an "Access the dataset" link (Overview). Size not checked | [s1] [s2] |
| Official metric + eval script | None defined in this paper; it cites the authors' ICDAR 2007 performance analysis framework (ref [1]) for evaluation (Sec. 1, p. 296) | [s1] |

## Known issues (label noise, overlaps, leakage)

- None stated in the introducing paper. Quality control is described: scanning check, deskew check, binarisation check, and a final ground-truth check by a different operator (Sec. 3.1, p. 299) [s1]

## Local copy (dataset agent fills)

(empty: not downloaded by the scout; `download_dataset` proposed in `leads/inbox/L-000032-1.json`)

## Note from paper/doi-10-1145-3355610 (scout, L-000002, 2026-12-19)

- A 2019 survey lists the PRImA dataset as 305 printed contemporary English pages, emphasis on technical publications and magazines, ground truth in PAGE format, ref [13] 2009 (Table 3, p. 109:23; Sec. 5.1, p. 109:24) [s3]
- Same survey: ground truth at text-line, connected-component/word and block level; used for layout analysis and spotting; tied to the ICDAR Page Layout competitions of 2001, 2003, 2005, 2007, 2009, 2011 and 2015 ("ICDAR+") (Table 3 and footnote, p. 109:23) [s3]
- The survey says the dataset focuses on magazines and technical/scientific documents only (Sec. 1, p. 109:2) [s3]
- Numbers the survey copies for this dataset: success rate 94.50% (Diem et al. 2011 [52]); F-measure 71% (Mehri et al. 2017 [102]) and 96.80% (Tran et al. 2015 [159]) (Table 4, p. 109:28) [s3]
- Secondary source: the page count is the survey's, not checked against the introducing paper here [s3]
