---
id: dataset/tablevision-reader-benchmark
type: dataset
title: "TableVision reader benchmark (clean panels, keyed pages, hard pages)"
aliases: ["The reader benchmark of Table I", "hard pages of Table I"]
blocks: [B5, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s1: Table I and its note, p. 1"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s2: supplement 'The reader benchmark of Table I' (Panels and references; Readers and configurations; Scores; The comb and the gate on words), p. 13-14"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s3: supplement 'The hard pages of Table I' (Pages, p. 14; Reference and Protocol, p. 15; What the hard pages show, p. 15-16); Tables S4 and S5, p. 17"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s4: Sec. VI-A 'Test bed, external evidence, and reproducibility', p. 8; Sec. VI-F 'Readers against the same pages', p. 10-11; Sec. VII 'Limitations', p. 11-12"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s5: whole PDF text, 21 pages: every URL listed (references [2], [4], [5], [7], [18], [25], [26] only) and searched for 'licence', 'license', 'Zenodo', 'Dataverse', 'OSF'; read 2026-11-28"
  - url: https://api.github.com/search/repositories?q=TableVision+historical+tables
    where: "s6: GitHub repository search, total_count 0; second query q=TableVision+election+returns, total_count 0; read 2026-11-28"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s7: Tables S1 and S2 with their notes, p. 15"
links:
  - paper/arxiv-2610.17448
  - method/tablevision
  - metric/numbers-in-correct-cell
  - metric/county-columns-exact
  - metric/exact-total-released-columns
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A small benchmark built for arXiv 2610.17448 to score off-the-shelf readers on where they file each printed number of a historical election-return table (row and column), not only on the digits read. [s1]
- Three parts: seven "clean" hand-cropped panels, four "keyed" pages typed by two people, and three "hard" continuation pages of the 1888 Iowa returns. [s1] [s2] [s3]
- The paper says the benchmark is part of its "replication materials" / "package"; the paper gives no URL for it. [s4] [s5]
- It has no training split; nothing is trained on it. [s2]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Printed county election-return tables in state registers: Minnesota Legislative Manual 1889-90, Wisconsin Blue Book (1925, 1940, 1954 volumes), Iowa Official Register 1889 | [s2] [s3] |
| Clean panels | 7 panels, 1214 figures, 30 county-by-candidate columns with a printed total on the panel | [s1] [s2] |
| Clean panels, pages | Minnesota Legislative Manual 1889-90 p. 340 (Dakota County, 170 figures) and p. 377 (Ramsey County, 276 figures); Wisconsin Blue Book 1925 p. 455 (Lafayette, Langlade, Lincoln Counties, 304 figures); Wisconsin Blue Book 1954 pp. 652-653 (Waukesha, Waupaca, Waushara, Winnebago, Wood Counties; four panels of 126, 124, 110 and 104 figures) | [s2] |
| Keyed pages | 4 pages: the two Minnesota pages plus Wisconsin Blue Book 1940 pp. 500 and 602; 1356 figures, 34 county columns; used to score Amazon Textract and the two typists | [s2] |
| Hard pages | 3 right-hand continuation pages of the 1889 Iowa Official Register (November 1888 election): pp. 113, 145, 171 | [s3] |
| Hard pages, image | One-bit images at 118 pixels per inch, about 680x960 pixels a page | [s3] |
| Hard pages, content | 16 candidate columns under rotated names, no row labels, two county blocks a page (six blocks); 1494 figures (1417 cells and 77 printed totals); 77 county columns with a printed total on the page, 59 of which close there | [s3] |
| Pages (train/val/test) | No splits; all material is evaluation only | [s2] |
| Classes (exact list) | None: the reference is the printed figure of each row-and-column cell and each printed total; blank cells (leader dots, dashes) are blanks, printed zeros are figures | [s2] |
| Annotation format | Not stated | [s5] |
| Licence | Not stated in the paper | [s5] |
| Access | No download location given in the paper; none found by repository search | [s5] [s6] |
| Download URL(s) and size | None given; size not stated | [s5] |
| Official metric + eval script | Scores of the supplement: Characters, Figures, Cells (= "% of Numbers in Correct Cell"), In order, Rows, Cols (county columns 100 % correct), Released (wrong). The replication materials are said to include "the reader benchmark"; no file name is given for a scorer | [s2] [s7] [s4] |

## How the references were made
- Minnesota pages: two student typists independently keyed the pages without access to machine output; disagreements were adjudicated by printed totals and the page image. [s4]
- The typists keyed six pages; two low-resolution 1887 Iowa renderings "proved not adjudicable" and are not used. [s4]
- Wisconsin panels: the references are "the project's readings", kept only for counties whose every column reconciles exactly with its printed total or, where a printed total does not close, whose every cell was checked against the page image. [s2]
- Hard pages: cells were read for the benchmark from the page images at four times magnification, every cell of a non-footing column re-read at 7 to 14 times, and checked against the printed totals. [s3]
- The hard-page reference "was read by an AI model of the reader's family (Claude), not by people". [s3]
- A second model of the same family, reading 40 randomly chosen cells, 8 more of Shelby's, and every cell of Madison's two non-closing columns before seeing the reference, agreed in all 86. [s3]

## Protocol notes that change the numbers
- Open-source readers get each clean panel hand-cropped with its header, at native resolution and enlarged twice (Lanczos); on the hard pages each county-block crop at one, two, three and four times. [s2] [s3]
- For each reader the configuration with the most cells filed, pooled over its panels, is reported: "a choice made on these panels that favors the reader". [s2]
- Amazon Textract and the workflow's reader are scored on stored whole-page output and were not run again for the benchmark. [s3]
- Amazon Textract and the typists are scored on the four keyed pages, the open-source readers on the seven panels; the two sets share only the two Minnesota pages. [s2]
- The supplement says of the four keyed pages (written as "the Minnesota pair and Wisconsin 1940 pp. 500 and 602") "whose page images are not in the package"; the sentence does not make clear whether this covers all four pages or only the Wisconsin 1940 pair. [s2]
- For the keyed pages the typed reference was adjudicated from the typists' own two transcriptions, so "their scores are upper bounds". [s2]

## Known issues (label noise, overlaps, leakage)
- The hard-page reference and the scored TableVision reader are models of the same family; a misreading that leaves a column sum intact "would escape" the check on the reference. [s3]
- "The reader's output for p. 113 had been displayed once, while the data were being located, before the reference was read." [s3]
- The reference differs from the reader's stored pass in 12 cells (Table S5); in two of them the glyph "looks more like the pass's figure" and the reference follows the printed total and the sister columns. [s3]
- The supplement gives the hard pages as 1417 cells and 77 totals, and also writes "12 of the 1616 cells"; what the 1616 counts is not explained. [s3]
- Wisconsin references are the authors' own project readings, not an independent transcription; as a cross-check the supplement reports that docTR's comb-filed words place 761 of the 768 Wisconsin figures, "every one equal to the reference", and leave the other seven cells empty. [s2]
- One protocol change after seeing data: the word-list comb was first fitted by one-dimensional k-means and replaced after a smoke test on two of the panels. [s2]
- Size: 7 panels and 3 pages for the open-source readers, 4 pages for Amazon Textract and the typists; no sampling procedure for choosing these pages is described, except that the hard pages are the volume's continuation pages "for which the workflow's reader has stored output". [s1] [s3]

## Local copy (dataset agent fills)
- Not downloaded. No public location known on 2026-11-28; `download_dataset` proposed in `leads/inbox/L-000026-1.json`. [s5] [s6]
