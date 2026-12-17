# E-B0-04 run notes (2026-12-17)

**What was run.** The vector text layer of the 26 born-digital probe pages (10 papers, 10 reports, 6 blank forms), read with PyMuPDF 1.28.2 and pdfplumber 0.11.10, compared with the five E-B0-01 image-based methods run on the same pages' 200 dpi images (both settings, 260 page-method runs, none failed). CPU only, about 4 minutes of compute. Method and measures: `experiments/E-B0-04/README.md`; numbers: `table.md`, `metrics.json`, `per-page-*.csv`, `tables.csv`; four overlays in `examples/`.

**No ground truth.** PyMuPDF's text blocks serve as the reference for the block scores, but a block is whatever the PDF producer and PyMuPDF's grouping make of the content stream (report-07 has one block per text line, the forms one per field label). Scores against them measure agreement, not correctness.

## Alignment

Image pixel = PDF point x 200/72, top-left origin, on all 26 pages (no rotation, no mediabox offset, cropbox = mediabox). Rendering each PDF again reproduces the probe image exactly in size (26/26) with at most 0.5 px phase shift and 0.25 to 1.95 grey levels mean difference (JPEG). Word boxes sit on their ink: median left and right ink margins 0.36 and 0.38 px. pdfplumber uses the same frame; its word boxes are shorter in height than PyMuPDF's.

## Findings

1. **Every one of the 26 PDFs has a complete text layer, so the "scanned-in PDF" failure case does not occur in the probe set.** 70,555 characters (PyMuPDF; pdfplumber 70,501), none invisible (render mode 3, the OCR-layer case), 3 stroked, none at opacity 0, 24 U+FFFD (unmapped glyphs) on three maths-heavy papers (paper-07: 19). The 34 other probe pages are images only. A test on scanned PDFs needs other pages.
2. **Vector words cover almost all text-like ink**: median 98.8 % of the text-like ink per page lies inside a PyMuPDF word box (pooled 95.8 %), 99.4 % outside raster images. What is not covered is **text inside raster images** (figure axis labels in paper-02 and paper-04, photos in paper-08, the rating symbols of report-01's table, 80 small images, maps in report-03: there 99 to 100 % of the uncovered text-like ink lies in PDF image blocks) and **vector-drawn chart content** (report-05: 71 % of its uncovered ink is outside image blocks: plot lines and markers, small enough to pass as text-like). Only 75 % of all ink (median) is inside word boxes: the rest is rules, frames, plots and pictures, which the vector text layer does not describe (PyMuPDF does report 105 image blocks and the drawing paths).
3. **The two libraries agree on characters, not on words or lines.** On the LaTeX papers, pdfplumber merges words that have no space character between them (paper-01: 546 PyMuPDF words, 262 pdfplumber; paper-02: 611 vs 270); on 7 pages fewer than 90 % of PyMuPDF's words have a pdfplumber counterpart. pdfplumber's `extract_text_lines()` joins lines across column gutters: 465 lines wider than 60 % of the page against PyMuPDF's 162; on the 2-column pages paper-04 and report-03, 11 and 18 such lines against 0.
4. **Image-based blocks vs PyMuPDF blocks.** Docstrum and Voronoi come closest: region counts about 1.3x the block count (median), rank correlation across pages 0.30 to 0.38, object F1 at IoU 0.5 of 0.41 and 0.39 to 0.40, pixel F1 0.64 to 0.68. XY-cut and whitespace return 0.2x to 0.4x as many regions: 80 to 86 % of the blocks sit in a region that merges several, rank correlation is negative, object F1 0.27 to 0.31. RLSA splits blocks into lines (pixel recall 0.52 to 0.55). **Docstrum's text lines match PyMuPDF's lines well**: pixel F1 0.944, object F1 0.76. The `noframe` setting helps XY-cut and whitespace a little (object F1 +0.04 and +0.02) and changes the bottom-up methods little.
5. **Content order is usable but not reliable.** Kendall tau between PyMuPDF's stream order of blocks and a top-to-bottom sort has median 0.81, and with XY-cut's order 0.74 (XY-cut returned one region on 4 pages, so no comparison there). 35 up-left jumps on 13 pages, 10 of them on report-05 (chart labels emitted series by series) and 7 on report-08. Running heads and footers are emitted out of place: report-07's running head comes last (tau with XY-cut -0.13), report-06 and report-08 emit the page footer right after the header (report-06: 0.01). On the 2-column papers the stream follows the columns (paper-02 tau 1.0 / 0.93, paper-04 0.56 / 0.97: the top-to-bottom sort is the wrong order there, XY-cut's order agrees with the stream).
6. **Tables: both libraries' default finders follow rulings, so they miss rule-less tables and find "tables" that are not.** A table was found on 4 of the 10 pages whose manifest mentions one (paper-01, paper-10, report-06, report-07); missed on paper-02, paper-08, report-01, report-02, report-04 ("tables without rules"), report-09. Both also call form grids (all 6 forms) and chart grids (report-05, report-10) tables. PyMuPDF found 18, pdfplumber 47 (it splits more); 15 of PyMuPDF's 18 have a pdfplumber table at IoU >= 0.5. Among the image methods, XY-cut and whitespace keep a table whole but merged with its surroundings (median 0.5 regions inside a table, a region straddling the edge on 9 and 10 of 18 tables); Docstrum (24) and Voronoi (17.5) cut tables into cells and rows.
7. **Multi-column pages (7):** the image methods rarely merge across the gutter there (0.4 to 1.6 side-by-side merges per page, against 1.4 to 6.9 on the other pages, mostly forms where fields sit side by side), and their object F1 is higher there than on the other pages (Voronoi 0.54 against 0.36, XY-cut 0.45 against 0.23 to 0.28, whitespace 0.45 against 0.22 to 0.25). The vector layer's own risk on these pages is pdfplumber's line joining (finding 3), not PyMuPDF's blocks.

## What this means for the pipeline

On born-digital PDFs the text layer gives exact words and lines for free and aligns to the rendered page with a single scale factor. Layout still has to come from somewhere else: PyMuPDF blocks are producer-dependent, the stream order needs checking, tables without rulings are not found, and text inside raster figures is missing. An image-based or hybrid layout step remains necessary; the vector words can then be assigned to its regions.

## Limits

- 26 pages, chosen for variety; no scanned-in or OCR-layer PDF among them.
- PyMuPDF blocks and stream order are not ground truth; the probe set has none.
- "Text-like" ink is a size filter: it includes small non-text marks (plot markers, map speckle; report-03's satellite maps) and excludes very large letters.
- The table finders were used with default settings only.
- The runs were made on the uncommitted E-B0-04 code; the commit in `env.txt` is the branch head at run time.

## Outputs

The block scores use E-B0-02's `regionscore.py` with its final ignore rule (a region mostly outside the text blocks is ignored only if it holds no significant part of a block); `log.txt` step 5 is that rerun.


The extraction JSON, the classical methods' JSON and PAGE XML for the 26 pages (both settings) and the comparison CSVs are archived on Drive: `experiments/E-B0-04/E-B0-04-outputs.tar.zst` (777,046 bytes, md5 423b5a7a92fa90534fa966abfe025f24, 558 files; https://drive.google.com/file/d/15UbI1w3byw9df8cgILV1TfTZLcIkjC2s/view). The run folder keeps the tables, per-page CSVs, `metrics.json` and four example overlays (credits in `examples/README.md`).
