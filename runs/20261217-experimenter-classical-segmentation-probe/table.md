# E-B0-01 tables

No ground truth: these are counts and times, not scores. `collapsed` = pages where the method returned a single region. Times are wall-clock seconds per page on the loaded DGX CPUs (one process per page, 8 at a time), excluding image loading and binarisation.

## Setting `raw`

| Method | Pages ok | Failed | Regions (median) | Min | Max | Collapsed | Lines (median) | s / page (median) | s / page (max) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 60 | 0 | 1.0 | 1 | 40 | 33 | - | 0.00 | 0.0 |
| rlsa | 60 | 0 | 47.0 | 2 | 245 | 0 | - | 0.50 | 1.8 |
| docstrum | 60 | 0 | 123.0 | 18 | 1100 | 0 | 460.5 | 0.19 | 2.3 |
| voronoi | 60 | 0 | 41.5 | 5 | 564 | 0 | - | 15.94 | 39.9 |
| whitespace | 60 | 0 | 2.0 | 1 | 26 | 29 | - | 15.31 | 97.4 |

Median regions per page by category (`raw`):

| Method | drawing | form | handwriting | paper | print | report |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 1 | 1 | 1 | 17 | 1 | 6 |
| rlsa | 59 | 44.5 | 20.5 | 50 | 19.5 | 63.5 |
| docstrum | 263 | 64 | 305.5 | 38 | 297.5 | 93.5 |
| voronoi | 49.5 | 42.5 | 55.5 | 23.5 | 52 | 30 |
| whitespace | 1 | 1 | 1 | 13 | 1 | 7 |

Collapsed pages (`raw`):

- xycut (33): drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-08-steam-engine, drawing-09-otis-elevator, form-01-irs-1040, form-02-irs-1065-balance, form-03-irs-1099misc, form-05-gsa-sf1449, form-06-gsa-sf95, form-07-invoice-zuber, form-08-invoice-salonica, form-09-invoice-kingston, handwriting-01-arabic-medical-table, handwriting-02-arabic-alchemy, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-02-first-folio, print-03-gazette-cologne, print-04-quebec-almanac, print-06-gartenlaube, print-07-al-ahram, print-09-cherokee-scout, print-10-santa-fe-new-mexican, report-05-eia-charts
- rlsa (0): none
- docstrum (0): none
- voronoi (0): none
- whitespace (29): drawing-01-vessel-54, drawing-02-morison-bridges, drawing-03-kennecott-title, drawing-04-kennecott-site, drawing-05-hayden-bridge, drawing-06-dam-6-piling, drawing-08-steam-engine, drawing-09-otis-elevator, form-01-irs-1040, form-02-irs-1065-balance, form-03-irs-1099misc, form-05-gsa-sf1449, form-06-gsa-sf95, form-09-invoice-kingston, handwriting-01-arabic-medical-table, handwriting-02-arabic-alchemy, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, print-02-first-folio, print-03-gazette-cologne, print-04-quebec-almanac, print-06-gartenlaube, print-09-cherokee-scout, print-10-santa-fe-new-mexican, report-05-eia-charts

## Setting `noframe`

| Method | Pages ok | Failed | Regions (median) | Min | Max | Collapsed | Lines (median) | s / page (median) | s / page (max) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 60 | 0 | 4.0 | 1 | 114 | 24 | - | 0.00 | 0.0 |
| rlsa | 60 | 0 | 67.5 | 3 | 406 | 0 | - | 0.60 | 2.1 |
| docstrum | 60 | 0 | 123.0 | 18 | 1099 | 0 | 460.5 | 0.25 | 2.0 |
| voronoi | 60 | 0 | 42.5 | 5 | 689 | 0 | - | 14.77 | 41.8 |
| whitespace | 60 | 0 | 4.0 | 1 | 26 | 14 | - | 21.79 | 86.8 |

Median regions per page by category (`noframe`):

| Method | drawing | form | handwriting | paper | print | report |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| xycut | 11.5 | 1 | 1 | 17 | 1 | 6 |
| rlsa | 144 | 53 | 33 | 50 | 105.5 | 63.5 |
| docstrum | 261 | 64 | 305 | 38 | 296.5 | 93.5 |
| voronoi | 57.5 | 42.5 | 35.5 | 23.5 | 57 | 30 |
| whitespace | 7.5 | 3.5 | 1 | 13 | 2.5 | 7 |

Collapsed pages (`noframe`):

- xycut (24): drawing-09-otis-elevator, form-01-irs-1040, form-02-irs-1065-balance, form-03-irs-1099misc, form-07-invoice-zuber, form-08-invoice-salonica, form-09-invoice-kingston, handwriting-01-arabic-medical-table, handwriting-02-arabic-alchemy, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, handwriting-09-technical-notebook, print-01-gutenberg-genesis, print-02-first-folio, print-03-gazette-cologne, print-04-quebec-almanac, print-06-gartenlaube, print-07-al-ahram, print-09-cherokee-scout, report-05-eia-charts
- rlsa (0): none
- docstrum (0): none
- voronoi (0): none
- whitespace (14): form-01-irs-1040, form-03-irs-1099misc, handwriting-02-arabic-alchemy, handwriting-03-quran-folio, handwriting-04-lincoln-letter, handwriting-05-newton-notes, handwriting-06-church-register, handwriting-07-food-notebook, handwriting-08-recipe-book, print-02-first-folio, print-03-gazette-cologne, print-04-quebec-almanac, print-09-cherokee-scout, report-05-eia-charts

## Pages where the `noframe` filter removed something

drawing-01-vessel-54 (3), drawing-02-morison-bridges (3), drawing-03-kennecott-title (3), drawing-04-kennecott-site (3), drawing-05-hayden-bridge (3), drawing-06-dam-6-piling (2), drawing-07-lock-gates (1), drawing-08-steam-engine (2), drawing-09-otis-elevator (2), drawing-10-mud-machine (1), form-02-irs-1065-balance (1), form-05-gsa-sf1449 (1), form-06-gsa-sf95 (1), form-09-invoice-kingston (1), handwriting-01-arabic-medical-table (2), handwriting-04-lincoln-letter (1), handwriting-06-church-register (1), handwriting-07-food-notebook (1), handwriting-08-recipe-book (1), print-01-gutenberg-genesis (1), print-04-quebec-almanac (1), print-05-illustrirte-zeitung (1), print-06-gartenlaube (1), print-09-cherokee-scout (1), print-10-santa-fe-new-mexican (1)
