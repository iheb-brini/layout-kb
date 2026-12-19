---
id: dataset/uw-iii
type: dataset
title: UW3 database (UW-III)
aliases: ["UW3", "UW3 database", "UW-3"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23 (a user of the dataset, not its source), author preprint: Abstract p. 1, Sec. 4 pp. 10-11, Fig. 7 caption p. 9. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s2
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 5.1 p. 109:21, Table 3 p. 109:23, Table 4 p. 109:28, ref [146] p. 109:35. Read 2026-12-19. Secondary source."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/1998_2003-breuel-icdar.pdf   # s3
    where: "paper/doi-10-1109-icdar-2003-1227629 (a user of the dataset, not its source), author copy on DFKI site: Sec. 3 pp. 3-4, Sec. 4 p. 4. Read 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s4
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/5012_Shafait-xycut-PAMI.pdf   # s5
    where: "paper/doi-10-1109-tpami-2010-194 (Shafait & Breuel, IEEE TPAMI 33(4) 2011, pp. 846-851), author manuscript on the DFKI site, sha256 b4244b44...dd17; manuscript pages 1-7. Read 2026-12-19 (added by L-000095)."
  - url: https://www.haralick.org/journals/Liang_2001_Computer-Vision-and-Image-Understanding.pdf   # s6
    where: "paper/doi-10-1006-cviu-2001-0933 (Liang, Phillips & Haralick, CVIU 84, 2001, pp. 144-159), publisher-typeset PDF on Haralick's site, sha256 95b0db7b...c5f1; printed page numbers. Read 2026-12-19 (added by L-000096)."
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s7
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19 (added by L-000097)."
  - url: https://www.haralick.org/book_chapters/guyon_97.pdf   # s8
    where: "paper/doi-10-1142-9789812830968-0030 (Guyon, Haralick, Hull & Phillips, Handbook of Character Recognition and Document Image Analysis, World Scientific 1997, Ch. 30, pp. 779-799; written by the database's makers, before UW-III was issued), author-hosted scan, sha256 4f499985...2d75; printed page numbers. Read 2026-12-19 (added by L-000074)."
links: [paper/doi-10-1142-9789812830968-0030, dataset/uw-ii, paper/doi-10-1007-3-540-45869-7-23, paper/doi-10-1145-3355610, paper/doi-10-1109-icdar-2003-1227629, paper/doi-10-1109-34-910877, paper/doi-10-1109-tpami-2010-194, paper/doi-10-1006-cviu-2001-0933, paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Stub card started from a paper that uses the dataset (scout, L-000034). s1 only calls it "the UW3 database"; the full name, owner and facts must be confirmed from the dataset's own source; a `read_paper` lead for it is in `leads/inbox/L-000034-4.json` [s1]

## What it is (≤5 lines)

- A document image database Breuel calls "the UW3 database", with page classes including "A" and "C" and ground truth that Breuel overlays on his output, judged in terms of zones (Sec. 4, p. 11) [s1]
- Breuel describes it as containing "such a diversity of documents that there were inherent ambiguities" for whitespace-shape rules (Sec. 4, p. 10) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Not stated in s1 | [s1] |
| Pages (train/val/test) | No split stated in s1; the "A" and "C" classes together hold 221 pages, 73 multi-column, per Breuel | Sec. 4, p. 11 [s1] |
| Classes (exact list) | Not stated in s1 | [s1] |
| Annotation format | Not stated in s1; Breuel judges errors against ground-truth zones | Sec. 4, p. 11 [s1] |
| Licence | Not checked | [s1] |
| Access | Not checked | [s1] |
| Download URL(s) and size | Not checked | [s1] |
| Official metric + eval script | Not checked | [s1] |

## Known issues (label noise, overlaps, leakage)

- None recorded yet; Breuel's page count for the "A"+"C" subset is 221 in Sec. 4 and 223 in Sec. 5 of the same paper (Sec. 4, p. 11; Sec. 5, p. 12) [s1]

## Local copy (dataset agent fills)

- Not downloaded [s1]

## Note from paper/doi-10-1145-3355610 (scout, L-000002, 2026-12-19)

- A 2019 survey says UW-3 was developed by the University of Washington and has 1,600 skew-corrected English technical articles (Sec. 5.1, p. 109:21) [s2]
- Same survey: bounding-box ground truth for text and non-text zones, each zone labelled text, math, table or figure; suited to text vs non-text page layout analysis of technical articles (Sec. 5.1, p. 109:21) [s2]
- Table 3 marks ground truth at text-line, connected-component/word and block level and cites ref [146] (Asif Shahab 2013, IAPR-TC11 web page on UW3 and UNLV table ground truth) as source, dated 2013 (Table 3, p. 109:23; ref [146], p. 109:35) [s2]
- The 2013 date is the web page's, not the dataset's release; the original release year is not given in the survey (ref [146], p. 109:35) [s2]
- Numbers the survey copies for UW-3 under "Other" metrics: 7.50 (Shafait & Breuel 2011 [142]) and 78.30 (Agrawal & Doermann 2009 [1]) (Table 4, p. 109:28) [s2]

## Note from paper/doi-10-1109-icdar-2003-1227629 (scout, L-000038, 2026-12-19)

- Breuel 2003 ran whitespace search on unaltered UW3 pages and calls the database one with "a wide variety of document layouts" that "does not have much variability in terms of skew" (Sec. 3, pp. 3-4) [s3]
- Pages there have up to about 11000 raw connected-component boxes, and up to about 1400 after grouping (Sec. 4, p. 4; Fig. 2, p. 5) [s3]

## Note from paper/doi-10-1109-34-910877 (scout, L-000091, 2026-12-19)

- Mao & Kanungo 2001 call UW-III the only dataset then available with textline-level ground truth for each page (Sec. 8.1, p. 250) [s4]
- Same paper: 1,601 deskewed binary images at 300 dpi; journal pages from many journals and publishers; textline and zone ground truth as non-overlapping rectangles (Sec. 8.1, p. 250) [s4]
- They used the 978 pages that correspond to UW-I pages, split at random into 100 training and 878 test pages; see `dataset/uw-i` (Sec. 8.1, p. 250) [s4]
- They cite the dataset as I. Phillips, User's Reference Manual, CD-ROM, UW-III Document Image Database-III, July 1996 (ref. [31], p. 256) [s4]
- Page count differs from the 2019 survey's figure of 1,600 [s2]; this paper prints 1,601 (Sec. 8.1, p. 250) [s4]
- Results on this subset: `metric/textline-accuracy` rows in `results/inbox/L-000091.csv` (Table 3, p. 252) [s4]

## Note from paper/doi-10-1109-tpami-2010-194 (scout, L-000095, 2026-12-19)

- Shafait & Breuel 2011 call UW-III 1600 pages of English documents from various technical journals, with border noise varying in amount, size and shape across images (Sec. I, p. 1; Sec. V, p. 4) [s5]
- They use the same 978-page subset as Mao & Kanungo 2001, split 100 train / 878 test (Sec. V, p. 4) [s5]
- Known issue they state: the ground-truth page frame does not tightly enclose the zones, so border noise near the content can lie inside it (Sec. V, p. 4) [s5]
- The 7.50 the 2019 survey lists for UW-3 [s2] matches this paper's X-Y cut test textline error with ground-truth-zone cleanup, 7.5% (an error rate, not an accuracy) (Table III, p. 6) [s5]

## Note from paper/doi-10-1006-cviu-2001-0933 (scout, L-000096, 2026-12-19)

- Liang, Phillips & Haralick 2001 (co-authored by the database's makers): UW-III has 1600 English document images, randomly selected, copied and scanned from scientific and technical journals (Sec. 4.1, p. 154) [s6]
- Each page has a manually verified hierarchy of page, zone, text line and word entities with bounding boxes, in reading order (Sec. 4.1, p. 154) [s6]
- Ground truth listed: bounding boxes for page, header, footer, text and nontext zones, text lines, words; zone content type label; reading order of zones, lines and words; zone text; page and zone format attributes (Table 4, p. 154) [s6]
- Zone attributes: zone type (text, figure, table, etc.), dominant font size, dominant font style, justification (Sec. 4.1, p. 154) [s6]
- Nontext ground truth such as chemical formulas, mathematical formulas and engineering line drawings is also included (Sec. 4.1, p. 154) [s6]
- UW-III adds text line and word boxes to the UW-I and UW-II ground truth (zone and page boxes, attributes, ASCII text) (Sec. 4.1, pp. 153-154) [s6]
- Page count here is 1600, as in [s2] and [s5]; [s4] prints 1,601 (Sec. 4.1, p. 154) [s6]
- Ground-truth totals over the 1600 pages in their experiments: 24216 zones, 105439 text lines, 21738 text blocks (Tables 7, 9, 11, p. 158) [s6]
- Dataset reference as printed: I. T. Phillips, User's Reference Manual for the UW English/Technical Document Image Database III, 1996 (ref. [10], p. 159) [s6]
- Results on all 1600 pages with `metric/area-overlap-match-cost`: rows in `results/inbox/L-000096.csv` (Tables 5, 7, 9, 11, pp. 156-158) [s6]

## Note from paper/doi-10-1109-icpr-2006-934 (scout, L-000097, 2026-12-19)

- Used with all 1600 images; described as 1600 English document images with manually edited bounding boxes of text and non-text zones, text lines and words (Sec. 4, p. 3) [s7]
- Ground-truth totals over the 1600 pages: 24302 paragraph-level zones, 105379 text lines; 19960 zones after merging consecutive paragraphs whose horizontal start and end lie within 5 pixels (Tables 1-3, pp. 3-4; Sec. 4, pp. 3-4) [s7]
- Stated issue: zone ground truth is at paragraph level, so two consecutive paragraphs are two zones; paragraph splits are often marked only by indentation, which inflates undersegmentation counts (Sec. 4, p. 3) [s7]
- Dataset reference as printed: Guyon, Haralick, Hull, Phillips, 'Data sets for OCR and document image understanding research', Handbook of character recognition and document image analysis, 1997, pp. 779-799 (ref. [9], p. 4) [s7]
- Results with `metric/pixel-correspondence-errors`: 70 rows in `results/inbox/L-000097.csv` (Tables 1-3, pp. 3-4) [s7]

## Note from paper/doi-10-1142-9789812830968-0030 (scout, L-000074, 2026-12-19)

- Source search for L-000074: the UW-III manual cited by later users (Phillips, User's Reference Manual, CD-ROM, 1996) was not found online; this 1997 handbook chapter by the database's makers is the closest open source found (Sec. 4, p. 791) [s8]
- The chapter predates the release: UW-III "will be issued in 1996" and "will have line drawings and word bounding boxes for each English page in the UW-I and UW-II document image databases" (Sec. 4, p. 791) [s8]
- English page counts it gives for the earlier sets: UW-I 1147 journal pages; UW-II 623 journal pages and 62 memorandums; these differ from the 1600 / 1601 pages later users report for UW-III, and s8 does not reconcile them (Sec. 4, p. 791) [s8]
- Distribution as stated: "The databases are distributed on a CDROM media"; no licence, price or terms are given (Sec. 4, p. 791) [s8]
- Scanning: 300 ppi, Fujitsu 3096 or Ricoh IS50; image kinds include binary from originals, from 1st and later-generation photocopies, gray scale from originals, and synthetic noise-free LaTeX images (Sec. 4, p. 791) [s8]
- Ground-truth files per page in the UW databases: page condition, page attribute, page bounding box (header / footer / live matter), zone bounding box, zone attribute, and text ground truth (Sec. 4, pp. 791-792) [s8]
- Zone content and text zone label value lists are printed in full on p. 796; they are copied in the paper card `paper/doi-10-1142-9789812830968-0030` (Sec. 4.3.3, p. 796) [s8]
- Zones carry reading order via "threading": a next-zone pointer within each logical unit (Sec. 4.3.2, p. 795) [s8]
- Known issue stated by the makers: zone boxes are hand-drawn, not the smallest bounding rectangle, and adjacent boxes may overlap (Sec. 4.3.1, p. 795) [s8]
- Not in s8: what the "A" and "C" page classes in [s1] mean, the final page count, licence and any current download location (Sec. 4, pp. 791-797) [s8]
