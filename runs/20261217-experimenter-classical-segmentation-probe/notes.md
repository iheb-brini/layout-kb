# E-B0-01 run notes (2026-12-17)

**What was run.** Five classical page segmentation methods, written for this experiment (`experiments/E-B0-01/`, code commit in `env.txt`), on the 60 probe pages, in two settings: `raw` (as specified) and `noframe` (large sparse components removed first). 600 page-method runs, none failed or timed out. 14 minutes on the DGX with 8 processes, CPU only, machine load about 220 on 48 cores. Method details, sources and every deviation are in `experiments/E-B0-01/README.md`.

**There is no ground truth.** Nothing below says a method is right on a page; it says what the method returned, from the counts in `table.md` and from looking at the overlays (all 6 example sheets in `examples/`, plus paper-02, report-07, print-07, handwriting-05, drawing-01, drawing-05, print-01 during development). E-B0-02 scores the same code on PRImA.

## What each method did

- **XY-cut** works only where clean, page-wide gaps exist. On the born-digital papers and reports it returns columns, paragraphs, tables and captions (median 17 regions on papers). It returns **one region on 33 of 60 pages** (`raw`), 24 after frame removal: every handwritten page, every old print except two, most forms. Any component that spans a gap (a frame, a column rule, one text line running under a table, the photographed page edge) stops all cuts below it. On report-07 one long line merges the text column with both tables.
- **RLSA** never collapses (3 to 406 regions). With Wong et al.'s values converted to our scale, the white rows between text lines are longer than C_h, so on modern pages it returns **lines or pairs of lines, not paragraphs**. On ruled newspapers it merges columns across the rules (al-Ahram: all three columns in one block). On drawings it separates the individual views well.
- **Docstrum** never collapses and returns the most regions (median 123; 23.5 of them are `large` components set aside, the rest blocks of 460 text lines on median). Lines are good on printed text. Two failures of its spacing estimates are common:
  - with wide line spacing, the 5 nearest neighbours are all on the same line, so the between-line spacing d_b comes out too small and lines are not joined into blocks (report-07);
  - on 9 pages (handwriting, Arabic script, the First Folio) the angle histogram peaks near 90 degrees: dots, diacritics and broken strokes outnumber letters, so the nearest neighbours are fragments above and below each other, and the "lines" run vertically. d_b <= d_w on 26 of 60 pages.
  O'Gorman's paper likely removes small components first; ours keeps everything above 4 px. Worth testing in the owner's rebuild or E-B0-02, not tuned here.
- **Voronoi** (Kise et al. via IPOL) never collapses (median 42 regions) and gives the most paragraph-like blocks on born-digital pages (paper-02: columns, caption, notes, table). T1 comes out at 1 to 4 px on every page (the inter-character peak). It fails the other way on pages with a frame, rules or a dark backdrop: one region swallows the page (al-Ahram 6 regions, Gartenlaube, the Quran folio), because components that touch or nearly touch the frame join it under D < T1. Slowest with whitespace: 15 s per page median, 42 s max.
- **Whitespace analysis** gives the cleanest blocks on born-digital pages (paper-02 15 regions: two columns, caption, notes, table; report-07: paragraphs and tables). It returns **one region on 29 pages** (`raw`), 14 after frame removal: for the same reason as XY-cut, its obstacles are component boxes, and a frame's box covers the page. On handwriting it finds no gutter or gap of the required size. 22 s per page median, 87 s max (branch and bound in plain Python).

## By page type

- **Born-digital papers and reports:** every method gives something usable; XY-cut, Voronoi and whitespace give paragraph-level blocks, RLSA and Docstrum mostly lines.
- **Forms:** all methods fragment them into field labels (34 to 89 regions on form-05); whitespace groups the most (12). Rulings are treated as content.
- **Old prints and newspapers:** column rules, stains, show-through and the photographed page edge defeat the top-down methods (XY-cut, whitespace). RLSA and Docstrum give lines.
- **Handwriting:** only RLSA, Docstrum and Voronoi return more than one region; none returns a sensible block structure.
- **Drawings:** after frame removal, RLSA, Docstrum and Voronoi separate the views and title blocks; XY-cut cuts some; whitespace still collapses on drawing-07 (thick grey border not caught by the filter).

## The `noframe` setting

It removed components on 25 pages. Besides frames, drawing borders and photographed page edges, it also removed **table rulings** (form-02, form-05, the Arabic medical table), the **outline of the engraving** on print-05 and, on the torn Cherokee Scout page, torn edges, column rules and part of the masthead joined to them by stains. So it is "large sparse components removed", not a frame detector. It helps XY-cut (collapsed pages 33 to 24) and whitespace (29 to 14) and changes the bottom-up methods little.

## Differences from the papers

- All thresholds are multiples of one per-page character height h (sqrt-area-weighted median of component heights); the papers give pixels at one resolution.
- RLSA values converted with h = 17.5 px at 240 dpi; no block classification.
- XY-cut and whitespace line-gap limits raised from 1.0 h to 1.5 h after report-07 (development page).
- Voronoi regions are taken as groups of components joined by deleted ridges instead of applying the loop condition to the ridges; outlines are convex hulls.
- Whitespace: our limits for gutters and gaps; Breuel's line finding and reading order not done.
- Shared Sauvola binarisation, specks under 4 px dropped, regions under 0.5 h dropped.

Only the Voronoi method was checked against its paper (IPOL 2026). The factors for XY-cut, RLSA, Docstrum and whitespace are UNVERIFIED; the B0 papers have no cards yet (their `read_paper` leads are in the inbox).

## Time per page (`noframe`, median / max, seconds, excluding loading)

XY-cut 0.00 / 0.0; RLSA 0.60 / 2.1; Docstrum 0.25 / 2.0; Voronoi 14.8 / 41.8; whitespace 21.8 / 86.8. Loading and Sauvola binarisation add 0.1 to 1 s.

## Outputs

JSON and PAGE XML per page, method and setting, plus overlays, are archived on Drive: `experiments/E-B0-01/E-B0-01-outputs.tar.zst` (catalogue id `exp-E-B0-01`). The run folder keeps the tables, per-page CSVs and six example sheets (credits in `examples/README.md`).
