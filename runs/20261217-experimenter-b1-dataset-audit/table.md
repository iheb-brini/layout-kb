# E-B1-01 dataset audit (2026-12-17)

Split audited: PubLayNet validation (the only split in the owner's scope), test for the other four. Definitions under the tables. Sizes are relative to the page area.

## 1. Audit table

| Dataset | Split | Pages | Boxes | Classes used / declared | Boxes per page: mean / median / p95 / max | Box area p5 / p50 / p95 | Empty pages | Degenerate boxes | Out-of-page boxes | Duplicate pairs (same class, IoU>0.95) | Diff.-class pairs IoU>0.5 | Diff.-class pairs contained (>90 %) | Licence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PubLayNet | val | 11,245 | 120,761 | 5 / 5 | 10.7 / 11 / 18 / 59 | 0.166% / 3.36% / 16.6% | 0 (0.00%) | 26 (0.02%) | 0 (0.00%) | 0 | 0 on 0 pages | 30 on 19 pages | CDLA-P-1.0 + PMC OA |
| DocBank | test | 50,000 | 673,303 | 13 / 13 | 13.5 / 11 / 33 / 208 | 0.00931% / 0.3% / 18.5% | 18 (0.04%) | 2,686 (0.40%) | 0 (0.00%) | 0 | 457 on 393 pages | 140,215 on 17,504 pages | Apache-2.0 (json: CC BY-NC-ND) |
| DocLayNet | test | 4,999 | 66,531 | 11 / 11 | 13.3 / 12 / 30 / 102 | 0.0517% / 1.13% / 12.2% | 5 (0.10%) | 0 (0.00%) | 18 (0.03%) | 0 | 0 on 0 pages | 0 on 0 pages | CDLA-P-1.0 |
| M6Doc | test | 2,724 | 70,866 | 74 / 75 | 26.0 / 19 / 80 / 178 | 0.041% / 0.719% / 8.94% | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | 2 | 89 on 66 pages | 9,518 on 1,261 pages | CC BY-NC-ND 4.0 |
| D4LA | test | 2,224 | 29,524 | 27 / 27 | 13.3 / 12 / 26 / 64 | 0.0688% / 0.716% / 9.56% | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | 0 | 0 on 0 pages | 90 on 75 pages | Apache-2.0 |

## 2. Box-size distribution (share of boxes by box area / page area)

| Dataset | <0.01% | 0.01-0.1% | 0.1-1% | 1-10% | 10-50% | >50% | min side p1 / p5 / p50 (px) |
|---|---|---|---|---|---|---|---|
| PubLayNet | 0.0% | 1.4% | 22.9% | 61.9% | 13.3% | 0.5% | 8 / 10 / 59 |
| DocBank | 5.6% | 33.6% | 23.2% | 26.9% | 10.2% | 0.5% | 3 / 6 / 18 |
| DocLayNet | 0.4% | 7.5% | 40.0% | 45.7% | 6.0% | 0.6% | 8 / 10 / 28 |
| M6Doc | 0.0% | 17.5% | 41.4% | 36.8% | 4.0% | 0.1% | 13 / 17 / 51 |
| D4LA | 0.3% | 8.1% | 48.5% | 38.5% | 4.3% | 0.3% | 16 / 22 / 64 |

## 3. Classes with box counts (pages containing the class in brackets)

- **PubLayNet val** (5 used): text 88,625 (11,218), title 18,801 (8,233), table 4,769 (3,699), figure 4,327 (3,407), list 4,239 (2,822)
- **DocBank test** (13 used): paragraph 416,042 (49,761), equation 125,559 (20,244), section 49,409 (22,384), caption 18,970 (13,476), figure 17,073 (11,378), reference 13,453 (5,641), list 9,907 (5,553), footer 5,690 (4,876), table 5,166 (2,505), author 4,708 (3,277), abstract 3,685 (3,176), title 2,805 (2,729), date 836 (832)
- **DocLayNet test** (11 used): Text 29,940 (4,251), List-item 10,522 (1,366), Section-header 8,550 (3,061), Page-footer 3,994 (3,728), Picture 3,534 (1,734), Page-header 3,366 (2,461), Table 2,394 (1,439), Formula 1,966 (476), Caption 1,543 (1,027), Footnote 387 (190), Title 335 (181)
- **M6Doc test** (74 used): paragraph 33,069 (2,592), formula 6,191 (515), figure 3,762 (1,726), first-level question number 2,740 (767), page number 2,383 (2,363), headline 1,981 (944), caption 1,766 (932), underscore 1,717 (263), option 1,577 (413), second-level question number 1,330 (310), section 1,228 (884), author 1,188 (393), subhead 1,069 (395), footer 987 (818), header 969 (840), credit 728 (449), folio 685 (300), byline 660 (248), ordered list 510 (279), supplementary note 487 (329), dateline 482 (158), section title 442 (284), table 409 (288), first-level title 292 (249), lead 285 (240), part 283 (123), bracket 273 (90), unordered list 271 (172), sub section title 269 (176), kicker 257 (137), drop cap 234 (166), breakout 188 (131), jump line 180 (94), advertisement 145 (119), table caption 143 (98), second-level title 140 (122), footnote 139 (127), chapter title 124 (96), third-level question number 102 (36), marginal note 101 (78), index 100 (83), title 100 (100), third-level title 94 (48), blank 90 (16), answer 77 (36), subsub section title 71 (40), fourth-level title 66 (20), reference 62 (44), mugshot 46 (34), translator 38 (35), poem 33 (28), code 31 (13), other question number 31 (17), institute 28 (25), sidebar 27 (25), QR code 23 (18), fifth-level title 20 (4), catalogue 19 (19), endnote 19 (15), fourth-level section title 19 (8), algorithm 12 (11), flag 12 (12), editor's note 9 (9), matching 8 (8), teasers 7 (7), correction 6 (6), examinee information 6 (6), inside 5 (5), sealing line 5 (5), table note 5 (5), barcode 3 (3), bill 3 (3), weather forecast 3 (3), play 2 (2); declared but unused: _background_
- **D4LA test** (27 used): ParaText 8,400 (1,687), OtherText 3,703 (1,543), RegionKV 2,947 (1,326), DocTitle 1,893 (1,693), Number 1,833 (1,803), RegionTitle 1,352 (742), ParaTitle 1,333 (669), ListText 1,137 (254), PageHeader 933 (605), RegionList 891 (624), PageFooter 797 (522), Date 786 (667), Table 656 (371), Figure 592 (485), PageNumber 499 (481), Author 371 (335), LetterDear 228 (219), Abstract 200 (140), TableName 178 (141), LetterSign 175 (166), Footer 170 (143), Reference 148 (134), LetterHead 127 (126), FigureName 85 (62), Question 56 (7), Equation 20 (9), Catalog 14 (9)

## 4. Where the issues sit

| Dataset | Degenerate by class | Out-of-page by class | Duplicates by class | Top different-class overlaps (contained > 90 %) |
|---|---|---|---|---|
| PubLayNet | table 22, figure 4 | none | none | table / text 17; figure / table 6; table / title 5; figure / text 1; list / table 1 |
| DocBank | paragraph 2,219, reference 210, equation 58, list 9, section 78, caption 8, figure 63, abstract 24, table 17 | none | none | figure / paragraph 109,201; caption / paragraph 13,465; paragraph / reference 5,795; equation / paragraph 4,820; paragraph / section 1,560 |
| DocLayNet | none | Picture 18 | none | none |
| M6Doc | none | none | author 1, caption 1 | formula / paragraph 3,906; paragraph / underscore 1,197; formula / option 989; first-level question number / paragraph 544; paragraph / second-level question number 318 |
| D4LA | none | none | none | Number / Table 30; OtherText / Table 9; Number / RegionList 8; Figure / ParaText 7; FigureName / ParaText 7 |

## 5. Class overlap across the five label sets (DocLayNet classes as the pivot)

PubLayNet and DocBank mappings: this experiment (`experiments/E-B1-01/*_to_doclaynet.json`); M6Doc and D4LA: E-B2-03's mappings, reused unchanged. `PAGE_FURNITURE` = Page-header or Page-footer by the box centre. Box counts are those of the audited split.

| DocLayNet | DocLayNet boxes | PubLayNet | DocBank | M6Doc | D4LA |
|---|---|---|---|---|---|
| Caption | 1,543 | — | caption (18,970) | caption (1,766), table caption (143) | TableName (178), FigureName (85) |
| Footnote | 387 | — | — | footnote (139), endnote (19), table note (5) | — |
| Formula | 1,966 | — | equation (125,559) | formula (6,191) | Equation (20) |
| List-item | 10,522 | list (4,239) | list (9,907) | ordered list (510), unordered list (271) | ListText (1,137) |
| Page-footer | 3,994 | — | footer (5,690) | page number* (2,383), footer (987), folio* (685) | Number* (1,833), PageFooter (797), PageNumber* (499), Footer (170) |
| Page-header | 3,366 | — | — | page number* (2,383), header (969), folio* (685) | Number* (1,833), PageHeader (933), PageNumber* (499), LetterHead (127) |
| Picture | 3,534 | figure (4,327) | figure (17,073) | figure (3,762), advertisement (145), mugshot (46), QR code (23), flag (12), barcode (3) | Figure (592) |
| Section-header | 8,550 | title (18,801) | section (49,409) | headline (1,981), subhead (1,069), section title (442), first-level title (292), part (283), sub section title (269), second-level title (140), chapter title (124), third-level title (94), subsub section title (71), fourth-level title (66), fifth-level title (20), fourth-level section title (19) | RegionTitle (1,352), ParaTitle (1,333) |
| Table | 2,394 | table (4,769) | table (5,166) | table (409) | Table (656) |
| Text | 29,940 | text (88,625) | paragraph (416,042), reference (13,453), author (4,708), abstract (3,685), date (836) | paragraph (33,069), option (1,577), author (1,188), credit (728), byline (660), supplementary note (487), dateline (482), lead (285), kicker (257), breakout (188), jump line (180), marginal note (101), answer (77), reference (62), translator (38), poem (33), institute (28), editor's note (9), teasers (7), correction (6), examinee information (6), play (2) | ParaText (8,400), OtherText (3,703), Date (786), Author (371), LetterDear (228), Abstract (200), LetterSign (175), Reference (148), Question (56) |
| Title | 335 | — | title (2,805) | title (100) | DocTitle (1,893) |
| no counterpart (ignored) | — | — | — | first-level question number (2,740), underscore (1,717), second-level question number (1,330), section (1,228), bracket (273), drop cap (234), third-level question number (102), index (100), blank (90), code (31), other question number (31), sidebar (27), catalogue (19), algorithm (12), matching (8), inside (5), sealing line (5), bill (3), weather forecast (3), _background_ (0) | RegionKV (2,947), RegionList (891), Catalog (14) |

\* split between Page-header and Page-footer by position.

| Label set | Classes | Boxes with a DocLayNet counterpart | DocLayNet classes it can express |
|---|---|---|---|
| PubLayNet | 5 | 100.0% | 5: List-item, Picture, Section-header, Table, Text |
| DocBank | 13 | 100.0% | 9: Caption, Formula, List-item, Page-footer, Picture, Section-header, Table, Text, Title |
| M6Doc | 74 | 88.8% | 11: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title |
| D4LA | 27 | 87.0% | 10: Caption, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title |

## 6. Split leakage (file names and source documents shared with the training splits)

| Dataset | Audited pages | Other split | Same file name | Source documents shared | Audited pages from shared documents |
|---|---|---|---|---|---|
| PubLayNet | 11,245 | — | not checked: only the validation split is in scope | | |
| DocBank | 50,000 | train (400,000) | 0 | 35,773 | 43,994 (87.99%) |
| DocBank | 50,000 | valid (50,000) | 0 | 12,064 | 15,691 (31.38%) |
| DocLayNet | 4,999 | train (69,375) | 0 | 0 | 0 (0.00%) |
| DocLayNet | 4,999 | val (6,489) | 0 | 0 | 0 (0.00%) |
| M6Doc | 2,724 | — | not checked: M6Doc/annotations/instances_test2017.json in datasets/M6Doc/M6Doc.zip is encrypted (zip password needed) | | |
| D4LA | 2,224 | train (8,868) | 0 | 0 (file name = document) | 0 (0.00%) |

## Definitions

- **Degenerate:** width or height under 1 px (includes zero and negative). **Out of page:** an edge more than 1 px outside the page.
- **Duplicate:** two boxes on one page with the same class and IoU > 0.95. **Diff.-class IoU>0.5:** two boxes of different classes with IoU > 0.5. **Contained:** intersection > 90 % of the smaller box of a different-class pair (one box inside another; by design in some label sets, e.g. inline formulas in M6Doc paragraphs).
- **Source document:** DocBank = arXiv id + TeX file name from the page's file name; DocLayNet = `doc_name`; M6Doc and D4LA = the file name itself.
- Boxes are taken as stored (COCO xywh, page pixels); nothing is clipped or dropped.

## Licences

- **PubLayNet:** CDLA-Permissive-1.0 (annotations, IBM); images: PMC Open Access Subset terms
- **DocBank:** Apache-2.0 (GitHub README 'We update the license to Apache-2.0', HF card); the COCO json still says CC BY-NC-ND 4.0; README: 'Please DO NOT re-distribute our data'
- **DocLayNet:** CDLA-Permissive-1.0
- **M6Doc:** CC BY-NC-ND 4.0 (non-commercial research)
- **D4LA:** Apache-2.0 (ModelScope iic/D4LA); images from RVL-CDIP / IIT-CDIP
