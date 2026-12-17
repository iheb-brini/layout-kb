# Notes — E-B5-01 structure: released TATR v1.0 on PubTables-1M test

## Result

Structure-object detection (all 93,834 test tables, repository COCO evaluation over the 6 structure classes):

| Metric | Reproduced | Paper, Table 3 (TSR + FA, DETR) | README (TATR-v1.0) |
| --- | --- | --- | --- |
| AP | 0.902 | 0.912 | 0.902 |
| AP50 | 0.970 | 0.971 | 0.970 |
| AP75 | 0.941 | 0.948 | 0.941 |
| AR | 0.935 | 0.942 | 0.935 |

TSR metrics (20,000 tables, fixed random subset, seed 0; 95% bootstrap CI in brackets):

| Tables | Metric | Reproduced | Paper, Table 4 (Canonical, DETR) | README (TATR-v1.0) |
| --- | --- | --- | --- | --- |
| all (20,000) | AccCon | 0.8287 [0.8232, 0.8338] | 0.8138 | 0.8243 |
| all | GriTS_Top | 0.9853 [0.9845, 0.9859] | 0.9845 | 0.9849 |
| all | GriTS_Con | 0.9854 [0.9847, 0.9861] | 0.9846 | 0.9850 |
| all | GriTS_Loc | 0.9792 [0.9781, 0.9801] | 0.9781 | 0.9786 |
| all | AdjCon (DAR, blanks ignored) | 0.9788 [0.9776, 0.9798] | 0.9774 | -- |
| simple (9,480) | AccCon / GriTS_Top / Con / Loc / AdjCon | 0.9535 / 0.9949 / 0.9939 / 0.9922 / 0.9895 | 0.9468 / 0.9949 / 0.9938 / 0.9922 / 0.9893 | -- |
| complex (10,520) | AccCon / GriTS_Top / Con / Loc / AdjCon | 0.7163 / 0.9765 / 0.9778 / 0.9675 / 0.9691 | 0.6944 / 0.9752 / 0.9763 / 0.9654 / 0.9667 | -- |

- **Reproduced: the README numbers exactly.** Structure-object AP/AP50/AP75/AR equal the README's TATR-v1.0
  row to the third decimal on the full split, and every README TSR number lies inside the 95% CI of the
  20,000-table subset.
- **Against the paper (Table 4) the released model is slightly better.** On simple tables GriTS agrees to
  4 decimals; on complex tables and for AccCon the released checkpoint is higher (AccCon all +0.015, complex
  +0.022). The paper's AccCon 0.8138 lies outside the CI; its GriTS values sit at the lower CI edge. The
  structure-object AP is 0.010 below the paper's (0.902 vs 0.912) and equal to the README's. Our reading:
  the paper's numbers come from an earlier training run than the released weights; the README row (written
  for the released weights) is the one this run reproduces. Neither source says this explicitly.
- AdjCon: `src/eval.py dar_con_original` (blank cells ignored, Göbel et al. 2013, the metric the paper cites)
  matches the paper within 0.002 on every group; the variant counting blank cells (`dar_con`) is 0.003 lower.
- Simple/complex use `src/eval.py`'s definition (a GT cell spanning >1 row or column, after `objects_to_cells`;
  projected row headers count as spanning). In the subset 52.6% of tables are complex. 39,400 of the 93,834
  test XML files (42%) contain a `table spanning cell` object; the difference is the projected-row-header
  cells. The paper does not give the split, so the "all" mean is comparable only if the paper used the same
  definition (it uses the same code).

## Setting

- `src/main.py --mode eval --data_type structure` at `16d124f`, unchanged config, batch 2 (loader 4), 2 DataLoader
  workers, `RandomMaxResize(1000, 1000)`, class thresholds 0.5, cell text from the PubTables-1M table words.
  Weights `pubtables1m_structure_detr_r18.pth` (sha256 `8df69515…ba39d5`, HF `bsmock/tatr-pubtables1m-v1.0`
  @ `ecadece2`, restored from Drive `m-tatr`). torch 2.4.1+cu121 (pin: 1.13.1).
- Two phases (pack README): GPU phase on all 93,834 tables (4,007 s = 1.11 GPU-hours on GPU 3, incl. ~8 min of
  XML indexing; GPU 3 went from the idle 425 MiB to 1,071–3,083 MiB, other GPUs unchanged), storing the inputs
  of `eval_tsr_sample`; CPU phase `score_tsr.py`: the original `eval_tsr_sample` on 20,000 tables
  (`random.Random(0).sample`, ids in `tsr-scored-ids.txt` of the archive), 8 processes, 3,354 s.
- Why a subset: GriTS cost ~2.7 CPU-s per table at the smoke test (DGX load ~130), i.e. ~9 h for all tables
  with 8 processes; later the load fell and 20,000 tables took 56 min (0.17 s per table wall). The full split
  needs ~4.5 h at that rate: `TSR_SUBSET` unset, from the archived `tsr-inputs-*.pkl`, no GPU needed.
- The summary `main.py` prints in the GPU phase is NaN by design (placeholders); the real summary is the one
  printed by `score_tsr.py` at the end of `log.txt`. The `OSError: [Errno 16] Device or resource busy: '.nfs…'`
  tracebacks in the log come from multiprocessing removing its temp dir on NFS at DataLoader shutdown; harmless.

## Incident (first attempt, 12:22–12:39 UTC)

The first full attempt sent the stored tables to `src/eval.py`'s `multiprocessing.Pool` (2 workers) in blocks of
10,000; torch shares every tensor through a file descriptor, and the second block failed with
`RuntimeError: unable to mmap 48 bytes ... Cannot allocate memory (12)`. Fixed by running the cheap deferred
step in-process (`run_eval.py` SerialPool) and by passing table indices, not tensors, to the GriTS workers
(`score_tsr.py`). The run was restarted from scratch; no output of the first attempt is used.

## Files

`metrics.json` (COCO stats, TSR means per group, precision/recall means, bootstrap CIs, timings), `table.md`,
`log.txt`, `command.txt` (both phases), `env.txt`, `config.yaml`. Per-table metrics, GT and predicted cells
(`structure-part-*.jsonl`) and the stored raw outputs of all 93,834 tables (`tsr-inputs-*.pkl`) are in Drive
`experiments/E-B5-01/E-B5-01-outputs.tar.zst`.
