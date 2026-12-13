# E-B3-07 summary

Jobs this invocation: 108; rows in jobs.tsv not ok: 7 (per-job logs lane*_*.log; a job that
finished earlier is reported ok and skipped). Per-run folders:
runs/<date>-experimenter-<method>-<dataset>-k<k>-<seed>/. table.md: method x dataset x k,
mean ± population std over the seeded draws, next to E-B3-06 zero-shot rows (k = 0) when their
run folders are in runs/. long.csv and metrics.json hold every metric.

estimate.txt is the UNVERIFIED budget estimate made before the jobs ran; compare it with the
train_seconds in each run's metrics.json and correct README "Time".

## Comparison with reported numbers (fill in later, from read_paper leads)
