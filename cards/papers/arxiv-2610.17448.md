---
id: paper/arxiv-2610.17448
type: paper
title: "TableVision: Recovering Verified Structure from Historical Tables"
aliases: []
blocks: [B5, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2610.17448v1
    where: "s1: arXiv abstract page (title, authors, submission history: v1 only, 12 Oct 2026; subject cs.CV; licence link CC BY 4.0); read 2026-11-28"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s2: PDF v1, 21 pages (main text p. 1-12, supplement p. 13-21); section, table and PDF page given on each line (same text as https://arxiv.org/html/2610.17448v1)"
  - url: https://api.github.com/search/repositories?q=TableVision+historical+tables
    where: "s3: GitHub repository search, total_count 0; second query q=TableVision+election+returns, total_count 0; both read 2026-11-28"
  - url: https://huggingface.co/api/datasets?search=tablevision
    where: "s4: Hugging Face dataset search, one result (ENERGY-DRINK-LOVE/table_vision_qa_dataset_sample, unrelated by name); read 2026-11-28"
  - url: https://dataverse.harvard.edu/api/search?q=%22TableVision%22
    where: "s5: Harvard Dataverse search, total_count 0; Zenodo record search https://zenodo.org/api/records?q=%22TableVision%22, 0 hits; both read 2026-11-28"
links:
  - method/tablevision
  - dataset/tablevision-reader-benchmark
  - dataset/tablevision-wisconsin-test-bed
  - metric/numbers-in-correct-cell
  - metric/county-columns-exact
  - metric/exact-total-released-columns
  - metric/exact-state-share
  - metric/accepted-sum-official-agreement
  - metric/teds
  - metric/grits
  - method/amazon-textract
  - method/doctr
  - method/tesseract
  - method/easyocr
  - method/pp-ocrv4
  - method/img2table
  - method/slanet-plus
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Summary (≤5 lines)
- Authors: Todd Y. Zhou, James M. Snyder Jr. (both Harvard University, p. 1 footnote); arXiv v1 submitted 12 Oct 2026, cs.CV; no venue or journal reference listed. [s1] [s2]
- Claim: on printed historical registers the errors that matter are structural (missing rows, tables crossing page breaks, shifted columns, totals that do not match their rows), not misread digits (Abstract and Sec. I, p. 1-2). [s2]
- TableVision cuts a volume's lines into county blocks with a dynamic program scored by how many columns sum exactly to the block's last line, and releases a column only through an exact-total gate (Sec. IV-B, p. 4-5; Sec. IV-E, p. 5). [s2]
- Headline: on three degraded pages of 1888 Iowa returns one stored pass of the workflow's reader puts 99.2 % of 1494 numbers in the correct cell, Amazon Textract 0.1 % (Table I, p. 1). [s2]
- On 2201 county-by-candidate columns from five Wisconsin Blue Books the gate classifies 2042 as exact, flags 118 and withholds 41 (Sec. VI-B, p. 8). [s2]

## Task(s) addressed
- B5 tables: table structure recovery on scanned printed tables, i.e. row detection, column grid ("comb"), line typing, and grouping rows into blocks that end on a total line, including blocks that cross page breaks (Sec. III-A, p. 3; Sec. IV-A to IV-D, p. 4-5). [s2]
- B5 tables: selective release, each column gets a state EXACT, SOURCE DISCREPANCY, WITHHELD or UNVERIFIED (Sec. III-D, Eq. 3, p. 4). [s2]
- B7 domain layouts (historical print): sideways 25-column tables, figures about nine pixels tall in 150-dpi scans, one-bit scans at 118 pixels per inch (Fig. 1, p. 3; Table I note, p. 1). [s2]
- Out of scope for this knowledge base, noted only: cell reading is done by vision-language-model passes; the paper describes "the procedure, not a particular recognizer" (Sec. IV, p. 4; Sec. IV-C, p. 5). [s2]
- Table detection is not described: Sec. IV-A refers to "the table region" once without saying how it is found; orientation is "a declared input" and the column count C is taken from the header (Sec. IV-A, p. 4; "table region" occurs once in the PDF text). [s2]

## Method
- method/tablevision: page geometry, arithmetic block segmentation, multi-witness reading, typing and six structural constraints, exact-total gate, adjudication, structural diagnostics (Sec. IV-A to IV-G, p. 4-6). [s2]
- What "verified" means: a column is EXACT only if (G1) every cell and the total are read, (G2) the cells sum exactly to the read total, residual d_c = 0 with no tolerance, and (G3) the total reading is corroborated (Sec. III-B, Eq. 1, p. 3; Sec. III-D, Eq. 3, p. 4; Sec. IV-E, p. 5). [s2]
- Corroboration (G3): a magnified re-read of the total cell returns the same value, or no re-read was requested because the total lies within the range of the other read totals of its party block (Sec. IV-E, p. 5). [s2]
- SOURCE DISCREPANCY: all cells and total read, residual not zero, and every cell re-read from the page and confirmed by a second reader; WITHHELD: neither; UNVERIFIED: material with no printed total (none in the test bed) (Sec. III-D, p. 4). [s2]
- No value is ever imputed from a total, a neighbouring column or a model prior; every released value is one of the witness readings of its cell (Sec. III-A, p. 3). [s2]
- Residual decomposition: d_c = source term b_c + scope term sigma_c + reading-error term; the scope term covers a missing, repeated or wrongly included line and a county cut in the wrong place (Sec. III-C, Eq. 2, p. 3-4). [s2]
- Column-identity errors (a column filed under a neighbouring header, a block under the wrong county) leave d_c = 0 and are not seen by the sum; they are handled by the structural constraints (Sec. III-C, p. 4; Sec. IV-D, p. 5). [s2]
- Block segmentation: footing count phi(i, j) = number of columns whose block sum equals the reading on line j with no unread cell; score S = phi + small cue weights for a preceding heading, a following footnote and a "Total" label; dynamic program F(k, j) = max_i [F(k-1, i) + S(i+1, j)] with K (number of counties) known and block length between 2 and L (Sec. IV-B, Eq. 4-5, p. 4). [s2]
- Stated cost of the recursion: O(N L (C + K)) time and O(N L + K N) space for N lines, C columns, K blocks (Lemma 1, p. 4). [s2]
- Missing-row diagnosis: if every column of a county is short (all residuals <= 0, at least one < 0) and two consecutive detected rows are more than 1.4 row pitches apart with a label line between, a row is looked for on the page and the block is re-gated (Sec. IV-G, Eq. 6, p. 6). [s2]
- Theory of the sum check: one sum cannot see any permutation of a column's entries or compensating errors (Proposition 1, p. 6); silent error among EXACT cells is at most second order in the defect rate (Theorem 1, p. 7); the best single verification block is about (gamma * theta)^(-1/2) rows (Theorem 3 and following text, p. 8). [s2]
- The authors state "None of the tools is new"; what they claim as new is the formulation, the theory and the design conclusion (Sec. I, p. 2). [s2]

## Datasets used
- Source documents are printed state registers of election returns: Iowa Official Register, Wisconsin Blue Book, Minnesota Legislative Manual (Fig. 1 sources line, p. 3; Table S3 note, p. 16). [s2]
- dataset/tablevision-reader-benchmark, clean part: seven hand-cropped panels, 1214 numbers, 30 county columns, from Minnesota Legislative Manual 1889-90 pp. 340 and 377, Wisconsin Blue Book 1925 p. 455, Wisconsin Blue Book 1954 pp. 652-653 (Table I, p. 1; supplement "Panels and references", p. 13). [s2]
- dataset/tablevision-reader-benchmark, keyed pages: Minnesota pp. 340 and 377 plus Wisconsin Blue Book 1940 pp. 500 and 602, 1356 figures, 34 county columns, keyed by two student typists; used to score Amazon Textract and the typists (Sec. VI-A, p. 8; supplement, p. 13). [s2]
- dataset/tablevision-reader-benchmark, hard part: pp. 113, 145 and 171 of the 1889 Iowa Official Register (November 1888 election), one-bit images at 118 pixels per inch, about 680x960 pixels a page, 16 candidate columns, no row labels, 1494 figures (1417 cells and 77 printed totals), 77 county columns (supplement "The hard pages of Table I", p. 14-15). [s2]
- dataset/tablevision-wisconsin-test-bed: Wisconsin Blue Book volumes 1925, 1954, 1956, 1958, 1962; eight contests; 71 counties per volume; 31 columns; 31 x 71 = 2201 verification columns; column lengths from 8 rows (Florence County) to 375-693 rows (Milwaukee County) (Sec. VI-A, p. 8). [s2]
- External evidence for the test bed: official county returns for the two major candidates in seven of the eight contests, taken from "Results by county" tables of Wikipedia articles, accessed 27 Sep 2026 (Sec. VI-A, p. 8; reference [25], p. 12). [s2]
- Development material named in the text: Iowa Official Register 1894 pp. 126-127 (Delaware County), Iowa Official Register 1925-26 pp. 500-501, Wisconsin Blue Book 1940 (563-row Milwaukee County table) (Sec. I, p. 1; Fig. 1, p. 3; Sec. IV-C, p. 5). [s2]
- Deployment beyond the test bed: eleven Iowa Official Registers (elections of 1889-1898 and 1916) and the Wisconsin Blue Books, 491,359 gated precinct rows added to a 9.3-million-row precinct dataset (Sec. VI-G, p. 11). [s2]
- The number of pages processed in the test bed and in the deployment is not stated (searched full PDF text). [s2]
- No training set: the paper describes no training step for TableVision; the words "train" and "fine-tune" occur only inside other words ("constraints") and in the description of Dewulf et al. (searched full PDF text). [s2]

## Reported results
Rows below are in `results/inbox/L-000026.csv`. [s2]

| System | Data | Metric | Value | Where | Source |
| --- | --- | --- | --- | --- | --- |
| TableVision reader, one stored pass | hard pages (3 pages, 1494 numbers, 77 columns) | % of numbers in correct cell | 99.2 | Table I, p. 1; Table S4, p. 17 | [s2] |
| TableVision reader, one stored pass | hard pages | county columns 100 % correct | 67 of 77 | Table I, p. 1; Table S4, p. 17 | [s2] |
| TableVision reader, one stored pass | hard pages | columns released by the exact-total check (wrong) | 51 (0) | Table S4, p. 17 | [s2] |
| Amazon Textract, stored output | hard pages | % of numbers in correct cell | 0.1 | Table I, p. 1; Table S4, p. 17 | [s2] |
| docTR 1.1, own table | hard pages | % of numbers in correct cell | 19.0 | Table I, p. 1; Table S4, p. 17 | [s2] |
| docTR 1.1 words filed by the TableVision comb stand-in | hard pages | % of numbers in correct cell | 65.8 | Table S4, p. 17 | [s2] |
| docTR 1.1, own table | clean panels (7 panels, 1214 numbers, 30 columns) | % of numbers in correct cell | 83.7 | Table I, p. 1; Table S2, p. 15 | [s2] |
| docTR 1.1 words filed by the TableVision comb stand-in | clean panels | % of numbers in correct cell | 97.9 | Table I, p. 1; Table S2, p. 15 | [s2] |
| docTR 1.1 words filed by the TableVision comb stand-in | clean panels | county columns 100 % correct | 24 of 30 | Table I, p. 1; Table S2, p. 15 | [s2] |
| Amazon Textract | four keyed pages (1356 figures, 34 columns) | % of numbers in correct cell | 99.9 | Table S2, p. 15 | [s2] |
| TableVision gate | Wisconsin test bed, 2201 columns | share of columns EXACT | 92.78 | Sec. VI-B, p. 8 | [s2] |
| TableVision gate | Wisconsin test bed, 934 testable EXACT columns | released sums equal to the official county figure | 933 of 934 | Sec. VI-D, p. 9 | [s2] |

- Not transcribed to result rows (pointers only): Tesseract, EasyOCR, PaddleOCR rows of Table I (p. 1); per-panel cells (Table S1, p. 15); all scores for all readers (Tables S2, p. 15 and S4, p. 17); flagged 5.36 % and withheld 1.86 % of test-bed columns (Sec. VI-B, p. 8); defect rates by volume (Table II, p. 9). [s2]
- Table I "% of Digits Correct" is a recognition score (digits reproduced anywhere on the page); it is outside this knowledge base's scope and is not in the result rows (Table I note, p. 1). [s2]
- On the hard pages, TableVision's 12 wrong cells are seven misread figures, two figures shifted one cell sideways and one dropped figure; the 8 closing columns they fall in all fail the check (supplement "What the hard pages show", p. 16). [s2]
- On the hard pages the open-source readers' output yields 23 releases over every configuration run, none exact; 16 rest on a figure that is not the column's printed total (supplement, p. 16). [s2]
- On comb-filed words of the five distinct open-source readers (clean panels), 100 columns close on their panel and 27 are correct; the check releases 25 of the 27 and 1 of the other 73 (Sec. VI-F, p. 10; supplement, p. 14). [s2]
- Test bed against official returns: in all 35 flagged columns with an official figure the printed total equals the official figure; in 15 of 16 withheld columns with both figures the printed total equals the official figure (Sec. VI-D, p. 9-10). [s2]
- Gate failure rises with column length as 1 - (1 - theta)^R; fitted theta = 1.10 defects per 1000 cells for the four general-election volumes and 4.95 for the 1924 primary volume (Table II and Fig. 2, p. 9). [s2]
- "TEDS, GriTS, and latency were not measured" (Sec. VI-A, p. 8). [s2]
- "The EXACT share is a classification rate, not a measured cell accuracy" (Sec. VI-A, p. 8). [s2]

## Baselines compared
- Text recognizers: Tesseract 5.3.4 (LSTM engine, page-segmentation modes 3, 4, 6, 11, two English models, 16 configurations), EasyOCR 1.7.2, PaddleOCR PP-OCRv4 through RapidOCR 1.4.4, docTR 1.1.0 (DB-ResNet50 detector, CRNN-VGG16 recognizer) (supplement "Readers and configurations", p. 13). [s2]
- Table extractors: img2table 2.0.0 with Tesseract, implicit rows and columns, borderless tables allowed; PP-Structure SLANet-plus through RapidTable 3.0.2, given the PP-OCRv4 text boxes (supplement, p. 13). [s2]
- Commercial: Amazon Textract raw table extraction with no pre- or post-processing, stored earlier output, not re-run for the benchmark (Sec. VI-A, p. 8; supplement "Protocol", p. 15). [s2]
- Humans: two student typists who independently keyed the pages without access to machine output (Sec. VI-A, p. 8). [s2]
- PDF text layer of the 1925 scan read with pdfplumber, scored on p. 455 only (supplement, p. 13; Table S2, p. 15). [s2]
- Each open-source reader is reported at the configuration that files the most cells pooled over the panels, "a choice made on these panels that favors the reader" (supplement, p. 13). [s2]
- The "with TableVision" columns for open-source readers use a stand-in for the column comb fitted to the right edges of the reader's words, plus gate conditions (G1) and (G2) without (G3); the pixel-based comb of Sec. IV-A cannot be measured from a word list (supplement "The comb and the gate on words", p. 13-14). [s2]

## Code and weights
- The paper says "replication materials" (also "the package") reproduce every count, comparison and fit from a data snapshot of 27 Sep 2026, "but neither the recognition run nor the exact-sum classifications themselves" (Sec. VI-A, p. 8). [s2]
- The paper gives no URL for the replication package; the only file path named is `replication/theory/theory_checks.py` (supplement "Proofs of the results of Section V", p. 16; all URLs in the PDF text were listed and none points to a package). [s2]
- No link to code or data on the arXiv abstract page. [s1]
- GitHub repository search for the method name returned no repository. [s3]
- Hugging Face dataset search for "tablevision" returned one dataset with an unrelated name. [s4]
- Harvard Dataverse and Zenodo searches for "TableVision" returned nothing; all four searches used the method name only, so a package published under another name would be missed. [s5]
- No weights: the method trains no model; the reader in the deployment is "Claude-family models", and Claude Sonnet 4.6 for the stored pass on the hard pages (Sec. IV-C, p. 5; Sec. VI-F, p. 11). [s2]
- "Model versions, prompts, raw independent reads, and full image-coordinate traces are incomplete or absent from the audited release" (Sec. VII "Limitations", p. 12). [s2]
- No `check_code` lead proposed: there is no repository to check. [s3]

## Limitations stated by authors
- The test bed is deployment tasks, not a random sample of historical tables; outcomes "need not generalize to handwriting, curved pages, or documents without redundant arithmetic" (Sec. VII, p. 11). [s2]
- Whole-column withholding selects the released data by legibility and table complexity, so excluded counties and candidates are not missing at random (Sec. VII, p. 11). [s2]
- The certificate is about sums, not cells: an EXACT column can still hold a sum-preserving permutation or compensating errors (Sec. VII, p. 11; Proposition 1, p. 6). [s2]
- The segmentation is validated only through its consequences (block sums against official county figures), because the release records no footing counts (Sec. VI-D, p. 10). [s2]
- The workflow's reader is scored only on the three hard pages, from one stored pass (Sec. VII, p. 12). [s2]
- The hard-page reference was read by an AI model of the same family as the reader and checked against printed totals, not keyed by independent typists (Sec. VII, p. 12; supplement "Reference", p. 15). [s2]
- The four frozen inputs of the test bed are the project's own data; "none is an independent gold standard" (Sec. VI-A, p. 8). [s2]
- The defect model treats cells as independent, which the clustering of the 1925 volume's flagged columns contradicts (Sec. VII, p. 11-12). [s2]
- Not measured: the total-misread rate, the footing counts and evidence weights of the segmentation theorems, the reading-error law (Sec. VII, p. 12). [s2]
- The repair log describes the 118 flagged columns as staying withheld, while the final data release them with caution flags; the paper uses final-data membership (Sec. VI-A, p. 8). [s2]

## Open questions
- Where the replication package is published, and under which licence: not stated in the paper. [s2]
- The "companion data descriptor" for the precinct-level dataset is mentioned without a citation or identifier (Sec. I, p. 2). [s2]
- The supplement gives 1417 cells and 77 printed totals for the hard pages, and also says the reference differs from the reader's pass "in 12 of the 1616 cells"; the paper does not say what the 1616 counts (supplement "Reference", p. 15). [s2]
- Table I prints TableVision's hard-page score with "one stored pass ... without the second witness or review"; no number is given for the full workflow (two passes, gate, adjudication) on any page set with an independent reference (Table I note, p. 1; Sec. VII, p. 12). [s2]
- Row and column detection quality of the pixel-based comb (Sec. IV-A) is not scored separately; no detection or grid metric is reported (Sec. VI, p. 8-11). [s2]

## Leads raised
- `leads/inbox/L-000026-1.json`: download_dataset dataset/tablevision-reader-benchmark (no public location found; expected blocked). [s2] [s3]
- `leads/inbox/L-000026-2.json`: read_paper "Towards the extraction of statistical information from digitised numerical tables - The Medical Officer of Health Reports scoping study" (Clausner et al., DATeCH 2019; reference [17], p. 12). [s2]
- `leads/inbox/L-000026-3.json`: read_paper "GriTS: Grid table similarity metric for table structure recognition" (Smock et al., ICDAR 2023; reference [14], p. 12). [s2]
- `leads/inbox/L-000026-4.json`: read_paper "Image-based table recognition: Data, model, and evaluation" (Zhong et al., ECCV 2020; reference [11], p. 12). [s2]
- `leads/inbox/L-000026-5.json`: read_paper arXiv 2210.05391 "PP-StructureV2: A stronger document analysis system" (reference [6], p. 12). [s2]
- `leads/inbox/L-000026-6.json`: check_code code/xavctn-img2table (reference [5], p. 12). [s2]
