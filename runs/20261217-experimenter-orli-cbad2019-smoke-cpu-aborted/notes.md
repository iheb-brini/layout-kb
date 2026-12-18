# E-B3-03 CPU smoke test (aborted) — why the full run needs a GPU

- 2026-12-17 17:49: `SMOKE=1 LIMIT=3 DEVICE=cpu THREADS=8 bash experiments/E-B3-03/run.sh` with orli git head
  f495aee. `orli test` on 3 pages had not finished after 42 min and was stopped by hand (own PIDs).
  This first version later turned out not to work with the released weights at all (768 lines per page,
  no EOS, on GPU too; experiments/E-B3-03/README.md "Deviations"), so its CPU time is not a fair figure.
- Fair CPU timing, orli 0.0.2 (the version used for the results), `infer.py --device cpu`, precision
  bf16-true, 4 threads, page cPAS-0003: **842 s for one page** (33 lines, EOS reached). The AMD EPYC 7352
  has no native bf16, so bfloat16 is emulated. 1511 pages would take about 350 CPU-process hours: not
  feasible within the 2-hour CPU limit. The same page takes about 2 s on one A100.
- The full run used GPU 3: runs/20261217-experimenter-orli-cbad2019/.
