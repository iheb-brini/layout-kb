# E-B3-01 — Classical text-line / baseline finders on cBAD 2017

**Question:** how far do three learning-free line finders (projection profile, Docstrum, RLSA) get on the
cBAD 2017 test split under the official cBAD baseline metric, next to the learned segmenters already
scored on the same pages (E-B3-02 kraken blla)?

CPU only (8 processes). No training. Parameters were chosen on train pages only.

## Run

```bash
export KB_ROOT=... DATA_ROOT=...   # PY = python3 with numpy, scipy, opencv-python, Pillow; JOBS = 8
DAY=20261217 bash run.sh           # fetch data, evaluator, grid on train, test, scores, summary (~25 min on the loaded DGX)
```

Run folder: `runs/<DAY>-experimenter-classical-baselines-cbad2017/` (`metrics.json`, `table.md`,
`tuning.md`, `eval/`, `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `notes.md`). Predictions
(evaluator txt per page) stay in `$DATA_ROOT/_work/E-B3-01/` and are archived to Drive
`experiments/E-B3-01/`. No cBAD page image goes into the repository.

## Files

| File | What it does |
| --- | --- |
| `fetch.sh`, `fetch_cbad.py` | Restore test + train of cBAD 2017 from the Drive copy `datasets/cbad-2017/cbad-2017.zip` (7.5 GB, catalogue `ds-cbad-2017`) without the zip: the archive listing in `$DATA_ROOT/_archives/contents/` shows each split is one contiguous byte range, so two `rclone cat --offset --count` streams are parsed member by member (CRC-32 and size checked against the listing). The 3.4 GB of E-B3-02 kraken predictions in the same zip are never downloaded. File counts checked as in E-B3-02 (539/1010 test, 216/270 train, images = PAGE XML) |
| `lines.py` | The three line finders and the baseline rule (module docstring has every rule) |
| `run_cbad.py` | Runs variants over a work folder, one process per page, restartable; writes evaluator txt |
| `score.py` | Transkribus BaseLineEvaluationScheme v0.1.3 jar per (setting, variant), parsed with E-B3-02's `cbad_eval.py parse` |
| `tune_grid.json` | The 18 variants tried on train pages |
| `summarize.py` | `metrics.json`, `table.md`, `tuning.md` |
| `run.sh` | Everything above in order |

Reused, not copied: `experiments/E-B0-01/common.py` (Sauvola binarisation, components, character height
h, page-frame filter), `experiments/E-B0-01/docstrum.py` (unchanged), `experiments/E-B0-01/rlsa.py`
(`smear_rows`), `experiments/shared/arabic_lines/alines.py` (`baseline_from_polygon`, rule
`polygon_lower_quarter_v1`), `experiments/E-B3-02/cbad_eval.py` (`prepare`, `parse`).

## Method

Shared steps (all three methods):
1. Grey page shrunk so the longer side is at most 3000 px (pages are up to 6664 px; h stays at 20 to 60 px).
2. E-B0-01 preprocessing with `drop_frames` (page edges and frames out). Components taller than 3 h or
   wider than 15 h are set aside (pictures, rules, stains), as E-B0-01's Docstrum does.
3. **Zones.** Track A, setting `regions`: each ground-truth `TextRegion` is a zone (components whose
   centroid lies inside it); this is the competition's Track A, where text regions are given. Track A
   `page` and Track B: the whole page is one zone (no region information; comparable with E-B3-02).
4. Each method groups a zone's components into lines. A line's polygon is the convex hull of its member
   boxes; its baseline comes from that polygon by `polygon_lower_quarter_v1` (PCA axis, 75 % of the way
   from the 5th to the 95th percentile across the axis, per bin), the rule E-B3-06 used for polygon-only
   methods. Lines shorter than 1.5 h, or whose baseline chord is steeper than 30 degrees (a single tall
   component gives a vertical "line" under the PCA axis), are dropped.
5. Baselines are scaled back to the original image and written in the evaluator's txt format.

Methods:
- **pp** — projection profile: deskew per zone (angle in [-5, 5] deg maximising profile variance), smoothed
  row profile, peaks = lines, minima between peaks = band limits, components to bands by centroid, a band
  is cut at horizontal gaps wider than `gap_h` * h (columns, marginalia).
- **docstrum** — E-B0-01's Docstrum unchanged (k = 5 nearest neighbours, ±30 degree sectors, lines =
  transitive closure of along-line pairs closer than `f_t` * d_w); its line polygons are used, its
  blocks are not. Zones with fewer than 6 components, where it finds no line, become one line.
- **rlsa** — horizontal run-length smoothing with C = `c_h` * h, opening with a 1 x h horizontal
  element (cuts thin vertical bridges between lines), connected components at least h wide = line
  cores, every ink component joins the core it overlaps most.

Parameter choice: `tune_grid.json` on every third train page (72 Track A, 90 Track B), three columns
(A regions, A page, B page); per method the variant with the highest mean F is used on test:
pp `gap_h` 8, docstrum `f_t` 8 (k 5), rlsa `c_h` 3 (`tuning.md` in the run folder).

Scoring: Transkribus BaseLineEvaluationScheme v0.1.3 prebuilt jar (repository commit 7a2c86abcb41,
sha256 checked, self-test F 0.8058), txt input, dynamic tolerance, no `-r`: identical to E-B3-02. P
and R are page averages, F is computed from them. GT against itself on 20 pages per track = 1.0.

## Sources

- Data: https://zenodo.org/records/1491441 (cBAD 2017 v4, CC-BY-SA-4.0; facts in experiments/E-B3-02/README.md); Drive copy `datasets/cbad-2017/cbad-2017.zip`.
- Evaluator: https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme (LGPL-3.0), arXiv 1705.03311.
- Methods: as written for E-B0-01 (experiments/E-B0-01/README.md: O'Gorman 1993 Docstrum; Wong, Casey and Wahl 1982 RLSA; their factors UNVERIFIED against the papers). Projection profile is the textbook method (no single source followed); its factors are ours.
- Baseline rule: experiments/shared/arabic_lines/README.md "Derived geometry".
