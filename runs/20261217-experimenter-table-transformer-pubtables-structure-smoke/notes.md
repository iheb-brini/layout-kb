# Notes — E-B5-01 structure smoke (200 tables)

Smoke test on 200 test tables (repository `--test_max_size 200`, seed 42 in `main.py`). Run twice:
first with GriTS inside the GPU loop as in `src/eval.py`, then in the two-phase mode used for the full run
(GPU phase stores the inputs of `eval_tsr_sample`; `score_tsr.py` runs the same function on CPU). Both gave
identical numbers: AccCon 0.8350, GriTS_Top 0.9873, GriTS_Con 0.9875, GriTS_Loc 0.9822 (simple 88 /
complex 112 tables); structure-object AP 0.911, AP50 0.976, AP75 0.950, AR 0.940. This folder holds the
two-phase run.

Timing: GPU phase 38 s wall for 200 tables (mostly start-up); GriTS 68 s for 200 tables with 8 CPU processes,
i.e. ~2.7 CPU-s per table on the loaded DGX (load average ~130 on 48 cores), ~9 h for all 93,834 tables.
Hence the full run scores GriTS on a fixed random subset of 20,000 tables (see the pack README).
Not a result to cite: see `runs/20261217-experimenter-table-transformer-pubtables-structure`.
