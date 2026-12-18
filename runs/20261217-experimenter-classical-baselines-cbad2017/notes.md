# E-B3-01 — classical line finders on cBAD 2017 test (2026-12-17, DGX, CPU only)

## What was run
- Code: `experiments/E-B3-01/` (`run.sh`, README has every rule). Projection profile (pp), E-B0-01's
  Docstrum (unchanged, line step only) and a horizontal-RLSA line finder; no learning.
- Data: cBAD 2017 v4 (Zenodo 1491441, CC-BY-SA-4.0), restored from Drive `datasets/cbad-2017/cbad-2017.zip`
  by streaming two byte ranges (test + train only; per-file CRC checked; counts 539/1010 test, 216/270 train).
- Baselines: one rule for all methods, `polygon_lower_quarter_v1` (as E-B3-06) on the convex hull of
  each line's component boxes; lines shorter than 1.5 h or steeper than 30 degrees dropped.
- Parameters chosen on every third **train** page (72 Track A + 90 Track B), highest mean F over three
  settings: pp `gap_h` 8, Docstrum `f_t` 8 (k 5), RLSA `c_h` 3 (`tuning.md`). Test pages were not used
  for any choice.
- Scorer: Transkribus BaseLineEvaluationScheme v0.1.3 jar, txt input, dynamic tolerance, no `-r`, exactly
  as E-B3-02. Sanity GT vs GT (20 pages per track) = 1.0; all pages loaded, no page failed.
- Time: 166 s (Track A, both settings) and 236 s (Track B) wall clock with 8 processes; 0.2 to 0.5 s
  per page per method plus 0.4 s shared preprocessing. Whole run.sh incl. train grid: 13 min.

## Results (test)

| track | zones | method | P | R | F |
| --- | --- | --- | ---: | ---: | ---: |
| A (simple, 539 p.) | GT text regions | pp | 0.7019 | 0.8773 | **0.7799** |
| A | GT text regions | docstrum | 0.3687 | 0.6950 | 0.4818 |
| A | GT text regions | rlsa | 0.4450 | 0.7583 | 0.5608 |
| A | whole page | pp | 0.5169 | 0.8553 | **0.6444** |
| A | whole page | docstrum | 0.3225 | 0.6031 | 0.4202 |
| A | whole page | rlsa | 0.3347 | 0.7559 | 0.4640 |
| B (complex, 1010 p.) | whole page | pp | 0.3605 | 0.8044 | **0.4978** |
| B | whole page | docstrum | 0.3493 | 0.5608 | 0.4305 |
| B | whole page | rlsa | 0.2964 | 0.7236 | 0.4206 |

Full table with line counts: `table.md`; per-page P/R/F: `eval/*.txt.gz`.

## Comparison

| track | best classical (ours) | learned, reproduced on the same pages and scorer | reported in results.csv |
| --- | ---: | ---: | ---: |
| A | pp 0.7799 (regions given), 0.6444 (whole page) | kraken 7.2 blla stock 0.9545 (r-0197, whole page); 0.9575 with `-r` region filter (E-B3-02 variant) | ARU-Net 0.978 (r-0132), Jia et al. 2021 0.972 (r-0134), both quoted by a review, split unstated |
| B | pp 0.4978 | kraken 7.2 blla stock 0.8677 (r-0198) | ARU-Net 0.922 (r-0133), Jia et al. 2021 0.938 (r-0135), same caveat |

E-B3-05's learned rows are on cBAD 2019 (kraken stock 0.9181, fine-tuned 0.9152), a different test set, so
they are context only.

## Findings
1. The best classical method (projection profile) reaches F 0.78 on Track A when the text regions are
   given, 0.64 without them, and 0.50 on Track B. kraken's stock model is 0.17 to 0.37 F higher on the
   same pages; the reported learned methods are higher still. The gap is widest on complex pages
   (multi-column, marginalia, tables, rotated text), where a page-level profile mixes columns.
2. **Recall is not the problem, precision is.** pp keeps R at 0.80 to 0.88 on every setting; P is
   0.36 to 0.70. Classical finders produce too many baselines (Docstrum 2.9x and RLSA 3.0x the GT count
   on Track A with regions; RLSA 2.2x on Track B).
3. **Why fragmentation costs so much under this metric** (`eval/metric_probe.txt`, 72 train pages of
   Track A): cutting every GT baseline into three pieces gives P 0.333, R 0.998, F 0.50; moving every GT
   baseline 15 px up gives F 0.958. The cBAD P effectively divides by the number of hypothesis lines,
   so a line split into k pieces costs about a factor k in P, while a few pixels of vertical error cost
   little. This is why the methods that merge most along the line (pp with a wide gap, larger RLSA
   smearing) win, and why Docstrum (k = 5 neighbours: word gaps in handwriting are often not among them)
   loses even with a large `f_t`. Larger k does not help: neighbours from the lines above and below
   then fall inside the ±30 degree sector and lines merge (k = 12 drops R to 0.24 on train).
4. Region information is worth +0.14 F for pp on Track A (0.64 to 0.78), almost all of it in P: the
   regions remove marginal noise and stop lines from running across columns.
5. Parameter choice on train carried over: test F is within 0.035 of the train F for every chosen
   variant (pp A-regions 0.803 train vs 0.780 test, B 0.482 vs 0.498; largest gap Docstrum B 0.396 vs 0.431).

## Deviations and caveats
- Single baseline rule (lower quarter of the hull of component boxes): it puts baselines a little above
  the GT on handwriting with tall ascenders; finding 3 shows this costs little.
- The page is shrunk to at most 3000 px on its longer side before binarisation (pages reach 6664 px);
  baselines are scaled back.
- Track A "regions" uses the GT TextRegion polygons as zones (the competition's Track A gives them); it
  is scored without `-r`. kraken's `-r` row in the comparison is E-B3-02's UNVERIFIED variant.
- Dataset v4, the competition used v3 (E-B3-02 README).
- The 30 degree tilt filter and 1.5 h length filter are our rules, the same for all methods; the
  method factors from E-B0-01 remain UNVERIFIED against the original papers.
- No cBAD image or overlay is in this folder (licence of redistribution of derived images not checked).

## Archive
Predictions (evaluator txt per page for test and the train grid, page records, eval output, metric-probe
files): Drive `experiments/E-B3-01/E-B3-01-outputs.tar.zst` (see `$DATA_ROOT/_archives/UPLOAD.tsv`).
