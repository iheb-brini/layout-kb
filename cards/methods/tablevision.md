---
id: method/tablevision
type: method
title: "TableVision"
aliases: ["exact-total gate", "column comb", "county-block segmentation by arithmetic"]
blocks: [B5, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s1: Sec. III 'Problem formulation' (III-A to III-D, Eq. 1-3), p. 3-4"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s2: Sec. IV opening paragraph and Sec. IV-A 'Page geometry at native resolution', p. 4"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s3: Sec. IV-B 'County-block segmentation by arithmetic', Eq. 4-5, Lemma 1, p. 4-5"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s4: Sec. IV-C 'Reading with several witnesses', p. 5"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s5: Sec. IV-D 'Typing and structural constraints', p. 5"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s6: Sec. IV-E 'The exact-total gate' and Sec. IV-F 'Adjudication and release', p. 5-6"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s7: Sec. IV-G 'Diagnosing structural failures', Eq. 6, p. 6"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s8: Sec. V 'A theory of the sum check' (Propositions 1-7, Theorems 1-3, Lemmas 2-3), p. 6-8"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s9: Table I and its note, p. 1; Sec. VI-F, p. 10-11; supplement Tables S2 (p. 15) and S4 (p. 17); supplement 'Protocol', p. 15"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s10: Sec. VI-A and VI-B, p. 8; Sec. VI-D, p. 9-10; Sec. VII, p. 11-12; Sec. I, p. 2"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s11: supplement 'The comb and the gate on words', p. 13-14; Table S3 'Failure modes', p. 16"
  - url: https://arxiv.org/abs/2610.17448v1
    where: "s12: arXiv abstract page (title, authors, v1 submitted 12 Oct 2026); read 2026-11-28"
links:
  - paper/arxiv-2610.17448
  - dataset/tablevision-reader-benchmark
  - dataset/tablevision-wisconsin-test-bed
  - metric/numbers-in-correct-cell
  - metric/county-columns-exact
  - metric/exact-total-released-columns
  - metric/exact-state-share
  - metric/accepted-sum-official-agreement
  - method/amazon-textract
  - method/doctr
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- A workflow that turns scanned printed register tables (election returns by county) into rows, columns and county blocks, and then releases each county-by-candidate column only with a stated verification state. [s1]
- Input is a "volume table": "the sequence of printed lines ... of one contest's tables in one volume, in reading order"; segmentation runs once per volume table, so a block may cross a page break. [s1] [s2]
- The printed total line of each block is used as evidence twice: as the objective that locates the blocks and as the check that decides release. [s10]
- The authors state "None of the tools is new"; the stated contributions are the formulation, the theory of the sum check and the design conclusion. [s10]
- Authors: Todd Y. Zhou and James M. Snyder Jr., arXiv 2610.17448 v1, 12 Oct 2026 (see paper/arxiv-2610.17448). [s12]

## Paradigm
- other: rule-based page geometry (projection profiles) + dynamic-programming segmentation with an arithmetic objective + hard structural constraints; cells are read by generative/VLM passes. [s2] [s3] [s4]
- The paper describes no training step; "What follows is the procedure, not a particular recognizer." [s2]

## Inputs / outputs
- Input image: the bitonal scan embedded in the PDF, at native resolution (the Iowa development registers are 150-dpi scans with figures about nine pixels tall). [s2]
- Declared inputs: page orientation; number of columns C, fixed by the table header; number of blocks K (99 counties in Iowa, 71 in Wisconsin). [s1] [s2]
- Optional input: the PDF text layer, used as a third witness only in columns it covers almost completely. [s4]
- Output (i): a cut of the constituent lines into K county blocks. [s1]
- Output (ii): for every block and column a "verification column" with a state in {EXACT, SOURCE DISCREPANCY, WITHHELD, UNVERIFIED}. [s1]
- Output (iii): one record per (constituent line, column) of every released column, with the column's state and a provenance trace to its cell where one exists. [s1]
- No bounding boxes, polygons or cell coordinates are named as an output format; the released data are records, and "full image-coordinate traces are incomplete or absent from the audited release". [s10]

## Key idea (≤5 lines)
- A column's residual d_c = (sum of its cell readings) - (reading of its total) splits into a source term (the book's own arithmetic), a scope term (wrong rows in the block) and a reading term; only the last is a recognition error. [s1]
- Blocks are located by maximising, over all cuts of the line sequence into K blocks, the number of columns that sum exactly to each block's last line. [s3]
- A column is "verified" (EXACT) only if all cells are read, the cells sum exactly to the total with no tolerance, and the total reading is corroborated. [s1] [s6]
- No value is written to make a sum close: "a value chosen to make the column foot would void its certificate". [s6]

## Steps
### 1. Page geometry (row and column grid)
- Skew: the lag Delta that best aligns the ink profiles of the left and right halves of the table region (centres W apart) gives the skew angle arctan(Delta / W); in the sideways registers Delta is about 20 pixels, a little over one degree. [s2]
- Rows: row centres are the local maxima of the smoothed horizontal projection profile of a band, at least half a pitch apart; the pitch comes from the autocorrelation of the profile and is refined to the median row spacing. [s2]
- Columns: the vertical projection profile gives the column rules as maximal runs of inked image columns; the intervals between rules form the "column comb" W_1 ... W_C. [s2]
- Comb guards: (a) the number of windows must equal the header's column count C; (b) no rule run may be wider than a guard width g, deployed at 26 pixels; on a violation the comb is re-measured and the page is held until both pass. [s2]
- A 28-pixel double rule that shifted a whole comb and filed one candidate's total under another's name was exposed by the 26-pixel width guard. [s5]

### 2. Line typing and structural constraints
- Line types: unit, subtotal, total, heading, absentee, comparative, footnote, other; assigned from the line's label and position. [s1] [s5]
- (S1) Width: a unit line has exactly C parsed cells; a line with more or fewer is flagged, not read. [s5]
- (S2) Hierarchy: every ward line has a parent municipality label in scope, inherited from the nearest preceding parent label, across a page break if necessary. [s5]
- (S3) Continuation: a page without a header inherits the previous page's header if and only if the volume, the contest title, C and the comb positions (within one pitch) agree. [s5]
- (S4) Exclusion: only unit lines are constituents of a sum. [s5]
- (S5) Identity: column c carries the header's c-th entry under the guarded comb; a comb that fails a guard carries no identity. [s5]
- (S6) Edge: a window whose right boundary falls outside the page's image box is unread on that page. [s5]

### 3. Block segmentation by arithmetic (multi-page table grouping)
- The constituent and total lines of a volume table form one sequence of N typed lines to be cut into K county blocks; headings and footnotes are treated as unreliable cues. [s3]
- Footing count phi(i, j): for a candidate block of lines i..j whose last line j is taken as the total line, the number of columns in which line j is read, no cell of lines i..j-1 is unread, and the sum of lines i..j-1 equals the reading on line j. [s3]
- Block score S(i, j) = phi(i, j) + lambda_h * h_i + lambda_f * f_j + lambda_t * eta_j, with h_i = 1 if a heading line immediately precedes line i, f_j = 1 if a footnote follows line j, eta_j = 1 if the label of line j reads "Total"; the weights are small against one footing column. [s3]
- Recursion: F(k, j) = max over i of [F(k-1, i) + S(i+1, j)], for max(0, j-L) <= i <= j-2, F(0, 0) = 0; the cut is recovered by backtracking from F(K, N); every block is between 2 and L lines long. [s3]
- The recursion returns a global maximiser over all such K-cuts (Lemma 1). [s3]
- Stated condition for the maximiser to be the true segmentation: every county block foots in more columns than any block ending off a county's total line, and no other block ending on a county's total line foots in more columns than that county; cue weights below 1/(3K). [s3]
- Stated weak point: columns with many zero entries threaten the first condition. [s3]
- A block that foots in no column is "unanchored": its position rests on cues alone and all its columns are WITHHELD until diagnosed. [s3]
- Under a stated page model the footing-count objective without cue terms is a maximum-likelihood cut (Theorem 2). [s8]

### 4. Cell reading (out of scope here; listed because the verification depends on it)
- Two transcription passes read each column from identical images without seeing each other's output; where they disagree or either is unread the cell goes to a magnified re-read at five to eight times; values are never averaged. [s4]
- A reader is a vision-language-model pass ("Claude-family models in this deployment") prompted to return the table as JSON with its printed total line. [s4]
- "Magnification" is nearest-neighbour upsampling of the same pixels; first-pass cells are read at native resolution. [s2]
- A glyph distance to per-volume digit templates ranks a page's columns for review and enters no gate. [s4]

### 5. Exact-total gate (what "verified" means)
- (G1) Complete: the total and every cell of the column have a reading. [s1]
- (G2) Exact: residual d_c = 0; "counts are integers, and a tolerance would only hide the small errors". [s1]
- (G3) Credible total: a magnified re-read of the total cell returns the same value, or no re-read was requested because the total lies within the range of the other read totals of its party block (the "coherence screen"). [s6]
- EXACT = G1 and G2 and G3. [s1]
- SOURCE DISCREPANCY = complete, residual not zero, and every cell re-read from the page by a second reader and confirmed; the residual is logged. [s1] [s6]
- WITHHELD = neither; the column is absent from the release, not zero, and its printed total is not released on its own. [s1]
- UNVERIFIED = material with no printed total to check against; none in the test bed. [s1]
- The release is EXACT plus SOURCE DISCREPANCY columns. [s1]

### 6. Structural diagnostics after a failed gate
- Omit1 screen (missing row): all column residuals <= 0, at least one < 0, and a gap (two consecutive detected rows more than 1.4 pitches apart with a label line between them). [s7]
- Dup1 screen (duplicated or wrongly included row): all column residuals >= 0 and at least one > 0. [s7]
- A candidate line is restored only if it is a constituent line on the page and its magnified readings equal the negative residuals in the complete columns; the block is then re-gated. [s7]
- Example: in the 1894 Iowa register four counties with nothing released were each missing one printed line that the row classifier had taken for a heading or never detected. [s7]
- Review order for a failed column: row-dominance test (a cell larger than the total), magnified re-read of the total, omitted-row test, then a second reader's re-read of every cell. [s6]

## What the sum check cannot see (stated by the authors)
- Any permutation of a column's entries, and any error pattern whose cell errors sum to the total's error, pass (G2) (Proposition 1). [s8]
- A column filed under a neighbouring header, or a block under the wrong county, leaves the residual at zero; these are left to constraints S1-S6. [s1]
- With separately printed subtotals, a permutation is detected unless it preserves every group sum (Corollary 1). [s8]
- Probability that a column passes while containing a defect is at most C(R, 2) * theta_e^2 * kappa for R cells, numeric-defect rate theta_e and cancellation probability kappa <= 1/2 (Proposition 5, Lemma 3). [s8]
- Design consequence stated: verify against printed sums over blocks of about (gamma * theta)^(-1/2) rows, not whole counties; at the fitted Wisconsin general-election rate the best single block is 31 rows. [s8] [s10]

## Reported results
- Rows in `results/inbox/L-000026.csv` (to be merged into results/results.csv by the curator). [s9]
- Hard pages (3 pages of 1888 Iowa returns, 1494 numbers, 77 county columns): one stored pass of the workflow's reader files 99.2 % of numbers in the correct cell, 67 of 77 county columns fully correct, 51 columns released by the check and 0 of them wrong. [s9]
- That pass is Claude Sonnet 4.6 on one full-page image at 1568 pixels on the long edge, returning every table as JSON, "without the second witness or review"; it was not re-run for the benchmark. [s9]
- Clean panels (7 panels, 1214 numbers, 30 county columns): docTR 1.1 words filed by a stand-in for the comb put 97.9 % of numbers in the correct cell and 24 of 30 columns fully correct, against 83.7 % and 11 of 30 for docTR's own table. [s9]
- The comb stand-in used on word lists is not the pixel comb of step 1: it centres C windows on the right edges that most figures share, and applies (G1) and (G2) without (G3). [s11]
- Wisconsin test bed (2201 columns): 2042 EXACT (92.78 %), 118 SOURCE DISCREPANCY (5.36 %), 41 WITHHELD (1.86 %). [s10]
- Official county returns confirm the released sum in 933 of 934 testable EXACT columns. [s10]
- "TEDS, GriTS, and latency were not measured." [s10]
- No separate score is reported for row detection, the column comb or the block segmentation; the segmentation "is validated only through its consequences". [s10]

## Code / weights
- No code card: the paper names "replication materials" / "the package" without a URL. [s10]
- The replication materials reproduce counts, comparisons and fits from a data snapshot of 27 Sep 2026 "but neither the recognition run nor the exact-sum classifications themselves". [s10]
- No weights exist for the method itself (nothing is trained); the reader is a hosted vision-language model. [s4] [s9]

## Compute
- Segmentation recursion: O(N L (C + K)) time and O(N L + K N) space beyond the O(N C) readings and their prefix sums (Lemma 1). [s3]
- Parameters, GPU memory and speed: not stated; latency was not measured. [s10]
- Stated deployment constants: guard width g = 26 pixels; gap threshold 1.4 row pitches; magnified re-read at 5-8 times. [s2] [s7] [s4]

## Failure modes listed by the authors (Table S3)
- Sideways pages and skew over half a row pitch (Iowa 1894, 1895): disposition "rotate, deskew; one page, two counties, not attempted". [s11]
- Column comb shifted by a 28-pixel double rule (Iowa): comb re-measured. [s11]
- Data row taken for a heading or never detected (six rows in five counties, Iowa 1894): row read off the page and block re-gated in four counties. [s11]
- Sub-heading given a reading from the column rule (eight rows, Wisconsin 1940): readings set absent. [s11]
- Last column clipped by the scan edge (Wisconsin 1940, 1956): columns withheld. [s11]
- Printed arithmetic that does not close: no cell changed; column withheld or flagged. [s11]
