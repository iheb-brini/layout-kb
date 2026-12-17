# Notes — E-B5-01 detection smoke (200 pages)

Smoke test of the full pipeline on 200 test pages chosen by the repository's own `--test_max_size 200`
(`random.shuffle` of the sorted page ids after `main.py` seeds `random` with 42). AP 0.971, AP50 0.987,
AP75 0.987, AR 0.985. 200 pages in 11 s of evaluation (26 s wall with start-up), i.e. ~0.05 s per page on GPU 3;
the full split (57,125 pages) was estimated at well under 1 GPU-hour and took 0.36 GPU-hours.
Not a result to cite: see `runs/20261217-experimenter-table-transformer-pubtables-detection`.
