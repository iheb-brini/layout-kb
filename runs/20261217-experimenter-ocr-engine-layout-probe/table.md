# E-B0-03 tables

Layout stage of open OCR engines on the 60 probe pages, next to E-B0-01's classical methods. **No ground truth**: counts, times and agreement, not scores. Regions whose longer side is under 0.5 h are dropped for every engine, as in E-B0-01 (h from E-B0-01's code on the same page). `collapsed` = pages with one region or none. OCRopus (ocropy, kraken) finds text lines only, so it has no region count. Seconds are wall-clock per page on the loaded DGX CPUs, 7 processes, one thread each: the segmentation call alone for Tesseract (AnalyseLayout), kraken and Gamera; the whole `ocropus-gpageseg` process for ocropy (interpreter start and line-image writing included). Binarisation is separate, except for Tesseract, which binarises inside AnalyseLayout.

## Engines

| Engine | Pages run | Refused / failed | Regions, median (min to max) | Collapsed | Lines, median (min to max) | Pages with 0 lines | s / page, median (max) | Binarise s, median |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | ---: |
| tesseract-psm1 | 60 | 0 / 0 | 33.5 (2 to 390) | 0 | 51.5 (0 to 618) | 4 | 0.68 (5.28) | - |
| tesseract-psm3 | 60 | 0 / 0 | 33.5 (2 to 390) | 0 | 51.5 (0 to 618) | 4 | 0.42 (5.31) | - |
| ocropy-default | 33 | 27 / 0 | - | - | 71 (21 to 183) | 0 | 3.92 (14.85) | 8.22 |
| ocropy-nocheck | 60 | 0 / 0 | - | - | 84 (21 to 469) | 0 | 7.22 (83.68) | 8.22 |
| kraken-legacy | 55 | 5 / 0 | - | - | 79 (22 to 407) | 0 | 3.51 (26.57) | 3.29 |
| gamera-xycut | 60 | 0 / 0 | 7 (1 to 211) | 15 | - | - | 0.03 (0.09) | 0.02 |
| gamera-rlsa | 60 | 0 / 0 | 104 (4 to 1771) | 0 | - | - | 0.08 (0.21) | 0.02 |
| gamera-bbox | 60 | 0 / 0 | 6 (1 to 441) | 23 | - | - | 0.19 (5.04) | 0.01 |
| gamera-kise | 58 | 0 / 2 | 29.5 (1 to 350) | 1 | - | - | 1.07 (42.69) | 0.01 |

Pages where one region's box covers at least 80% of the page (whatever else is returned inside it), engines with regions:

- tesseract-psm1: 11 (pullout_image 3, flowing_image 7, table 1): drawing-01-vessel-54, drawing-07-lock-gates, drawing-08-steam-engine, drawing-10-mud-machine, form-06-gsa-sf95, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-06-church-register, handwriting-09-technical-notebook, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- tesseract-psm3: 11 (pullout_image 3, flowing_image 7, table 1): drawing-01-vessel-54, drawing-07-lock-gates, drawing-08-steam-engine, drawing-10-mud-machine, form-06-gsa-sf95, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-06-church-register, handwriting-09-technical-notebook, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- gamera-xycut: 28: drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-07-lock-gates, drawing-08-steam-engine, drawing-09-otis-elevator, form-02-irs-1065-balance, form-05-gsa-sf1449, form-06-gsa-sf95, form-08-invoice-salonica, form-10-invoice-typed, handwriting-01-arabic-medical-table, handwriting-02-arabic-alchemy, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-08-arabic-dictionary, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- gamera-rlsa: 19: drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-07-lock-gates, drawing-08-steam-engine, form-06-gsa-sf95, handwriting-01-arabic-medical-table, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-08-arabic-dictionary, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- gamera-bbox: 25: drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-07-lock-gates, drawing-08-steam-engine, drawing-09-otis-elevator, form-01-irs-1040, form-02-irs-1065-balance, form-04-irs-941, form-05-gsa-sf1449, form-06-gsa-sf95, handwriting-01-arabic-medical-table, handwriting-04-lincoln-letter, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-08-arabic-dictionary, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- gamera-kise: 24: drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-07-lock-gates, drawing-08-steam-engine, drawing-09-otis-elevator, form-06-gsa-sf95, form-09-invoice-kingston, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-07-al-ahram, print-08-arabic-dictionary, print-09-cherokee-scout, print-10-santa-fe-new-mexican

Tesseract extras (median per page): `tesseract-psm1`: 17.5 text blocks of 33.5, 35.5 TSV paragraphs, recognition 1.24 s; `tesseract-psm3`: 18 text blocks of 33.5, 35.5 TSV paragraphs, recognition 1.3 s

- `tesseract-psm1` text blocks only (block types 1 to 8, separators and images left out): median 17.5 (0 to 148); 6 pages with at most one text block: drawing-08-steam-engine, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-07-food-notebook, handwriting-09-technical-notebook
- `tesseract-psm3` text blocks only (block types 1 to 8, separators and images left out): median 18 (0 to 148); 6 pages with at most one text block: drawing-08-steam-engine, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-07-food-notebook, handwriting-09-technical-notebook
- PSM 1 and PSM 3 give different region or line counts on 5 pages: drawing-04-kennecott-site, drawing-06-dam-6-piling, handwriting-01-arabic-medical-table, handwriting-02-arabic-alchemy, report-10-fs-barcharts
- `tesseract-psm1` block types over all pages (after the size filter): horz_line 1609, flowing_text 996, vert_line 953, vertical_text 143, flowing_image 123, pullout_text 118, heading_text 67, pullout_image 67, table 54, caption_text 32, heading_image 5
- `tesseract-psm3` block types over all pages (after the size filter): horz_line 1571, vert_line 1002, flowing_text 989, vertical_text 143, flowing_image 125, pullout_text 119, heading_text 67, pullout_image 66, table 55, caption_text 31, heading_image 5
- `ocropy-default` refusals: over 300 lines 1, too many components 25, scale under 12 1
- `kraken-legacy` refusals: too many components 5

## E-B0-01 classical methods (from its run folder, same pages)

| Method (setting) | Regions, median (min to max) | Collapsed | Lines, median | s / page, median (max) |
| --- | --- | ---: | --- | --- |
| xycut (raw) | 1 (1 to 40) | 33 | - | 0 (0.03) |
| rlsa (raw) | 47 (2 to 245) | 0 | - | 0.5 (1.79) |
| docstrum (raw) | 123 (18 to 1100) | 0 | 460.5 | 0.19 (2.31) |
| voronoi (raw) | 41.5 (5 to 564) | 0 | - | 15.94 (39.92) |
| whitespace (raw) | 2 (1 to 26) | 29 | - | 15.31 (97.36) |
| xycut (noframe) | 4 (1 to 114) | 24 | - | 0 (0.03) |
| rlsa (noframe) | 67.5 (3 to 406) | 0 | - | 0.6 (2.12) |
| docstrum (noframe) | 123 (18 to 1099) | 0 | 460.5 | 0.25 (2) |
| voronoi (noframe) | 42.5 (5 to 689) | 0 | - | 14.77 (41.76) |
| whitespace (noframe) | 4 (1 to 26) | 14 | - | 21.79 (86.76) |

E-B0-01 times exclude its loading and Sauvola binarisation (0.1 to 1 s per page).

## Median regions per page by category

| Method | drawing | form | handwriting | paper | print | report |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| tesseract-psm1 | 119.5 | 67 | 20.5 | 26 | 50 | 25 |
| tesseract-psm3 | 127.5 | 67 | 21 | 26 | 50 | 25 |
| gamera-xycut | 5.5 | 5.5 | 1 | 27 | 2 | 35 |
| gamera-rlsa | 205.5 | 40 | 578.5 | 38 | 182.5 | 68 |
| gamera-bbox | 3 | 1 | 1 | 8.5 | 1.5 | 9 |
| gamera-kise | 41 | 42 | 9.5 | 22 | 48.5 | 32.5 |
| xycut (E-B0-01 raw) | 1 | 1 | 1 | 17 | 1 | 6 |
| rlsa (E-B0-01 raw) | 59 | 44.5 | 20.5 | 50 | 19.5 | 63.5 |
| docstrum (E-B0-01 raw) | 263 | 64 | 305.5 | 38 | 297.5 | 93.5 |
| voronoi (E-B0-01 raw) | 49.5 | 42.5 | 55.5 | 23.5 | 52 | 30 |
| whitespace (E-B0-01 raw) | 1 | 1 | 1 | 13 | 1 | 7 |

## Median text lines per page by category

| Method | drawing | form | handwriting | paper | print | report |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| tesseract-psm1 | 59.5 | 59 | 12.5 | 55.5 | 93.5 | 56 |
| tesseract-psm3 | 55.5 | 59 | 4 | 55.5 | 93.5 | 56 |
| ocropy-nocheck | 122 | 71 | 103 | 73.5 | 108.5 | 81 |
| kraken-legacy | 114 | 69 | 109.5 | 74 | 83 | 78 |
| docstrum (E-B0-01 raw) | 547 | 181.5 | 653 | 135.5 | 1145.5 | 183.5 |

## Agreement between methods, page by page

Spearman rank correlation of the per-page counts over the pages both ran (E-B0-01 `raw`), and the median ratio first / second. Collapse overlap: pages where both return one region.

| First (count) | Second (count) | Pages | Spearman | Median ratio | Both collapsed / first / second |
| --- | --- | ---: | ---: | ---: | --- |
| gamera-xycut (regions) | xycut (E-B0-01) (regions) | 60 | 0.64 | 2.00 | 15 / 15 / 33 |
| gamera-rlsa (regions) | rlsa (E-B0-01) (regions) | 60 | 0.17 | 1.42 | 0 / 0 / 0 |
| gamera-kise (regions) | voronoi (E-B0-01) (regions) | 58 | 0.45 | 0.92 | 0 / 1 / 0 |
| tesseract-psm3 (regions) | voronoi (E-B0-01) (regions) | 60 | 0.36 | 0.97 | 0 / 0 / 0 |
| tesseract-psm3 (text_regions) | voronoi (E-B0-01) (regions) | 60 | 0.13 | 0.44 | 0 / 6 / 0 |
| tesseract-psm3 (text_regions) | whitespace (E-B0-01) (regions) | 60 | 0.06 | 4.29 | 5 / 6 / 29 |
| tesseract-psm1 (regions) | tesseract-psm3 (regions) | 60 | 1.00 | 1.00 | 0 / 0 / 0 |
| tesseract-psm3 (lines) | docstrum (E-B0-01) (lines) | 60 | -0.07 | 0.15 | - |
| ocropy-nocheck (lines) | docstrum (E-B0-01) (lines) | 60 | 0.51 | 0.29 | - |
| ocropy-nocheck (lines) | tesseract-psm3 (lines) | 60 | 0.41 | 1.71 | - |
| ocropy-nocheck (lines) | kraken-legacy (lines) | 55 | 0.98 | 1.00 | - |
| gamera-rlsa (regions) | ocropy-nocheck (lines) | 60 | 0.26 | 1.15 | - |

## Collapsed pages

- tesseract-psm1 (0): none
- tesseract-psm3 (0): none
- gamera-xycut (15): drawing-01-vessel-54, drawing-05-hayden-bridge, drawing-08-steam-engine, form-08-invoice-salonica, handwriting-01-arabic-medical-table, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-09-cherokee-scout, print-10-santa-fe-new-mexican
- gamera-rlsa (0): none
- gamera-bbox (23): drawing-01-vessel-54, drawing-03-kennecott-title, drawing-05-hayden-bridge, drawing-07-lock-gates, drawing-08-steam-engine, form-01-irs-1040, form-02-irs-1065-balance, form-03-irs-1099misc, form-04-irs-941, form-05-gsa-sf1449, form-06-gsa-sf95, handwriting-01-arabic-medical-table, handwriting-04-lincoln-letter, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-04-quebec-almanac, print-06-gartenlaube, print-09-cherokee-scout, print-10-santa-fe-new-mexican, report-05-eia-charts
- gamera-kise (1): report-05-eia-charts

## Pages with no text line

- tesseract-psm1: 4 with no line: drawing-08-steam-engine, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-09-technical-notebook
- tesseract-psm3: 4 with no line: drawing-08-steam-engine, handwriting-01-arabic-medical-table, handwriting-03-quran-folio, handwriting-09-technical-notebook
- ocropy-default: 0 with no line; refused 27: drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-07-lock-gates, form-01-irs-1040, form-07-invoice-zuber, handwriting-03-quran-folio, handwriting-06-church-register, handwriting-08-recipe-book, handwriting-09-technical-notebook, handwriting-10-lab-notebook, paper-01-hep-table, paper-02-astro-figure-table, paper-03-ml-title, paper-04-nlp-charts, paper-08-engineering-photos, paper-09-speech-title, print-01-gutenberg-genesis, print-02-first-folio, print-03-gazette-cologne, print-05-illustrirte-zeitung, print-06-gartenlaube, print-07-al-ahram, print-09-cherokee-scout, print-10-santa-fe-new-mexican, report-03-usgs-factsheet, report-05-eia-charts
- ocropy-nocheck: 0 with no line
- kraken-legacy: 0 with no line; refused 5: drawing-03-kennecott-title, print-02-first-folio, print-06-gartenlaube, print-09-cherokee-scout, report-03-usgs-factsheet
