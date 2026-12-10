# E-B3-05 — kraken baselines, diva, zeroshot

## What was run
- kraken 7.2, `segment -bl`, stock default model (kraken/blla.mlmodel, kraken 7.2), device cuda:0, native JSON output.
- Test pages: 30 (LIMIT=0). Splits used: splits/*.txt; counts: prepare_summary.json.

- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3, txt input, dynamic tolerance, no region filter
  (except `*_region_UNVERIFIED`). Numbers: metrics.json; per-page values: eval/*.txt.

## Dataset notes
- DIVA-HisDB baselines are the release's own two-point Baseline elements (private-test PAGE GT).
  Test = the ICDAR 2017 private test; public test is not used. `*_region_UNVERIFIED` restricts
  hypotheses to the GT text region (-r), see README. DIVA-HisDB is not in the default model's lists.

## Checks
- `sanity_*` rows (GT against itself) must read 1.0.
- Compare `pages_loaded` with `pages_total` in metrics.json; failed pages (if any): failed_pages.txt.
- peak GPU memory: nvidia-smi memory.used on the visible GPU, sampled every 2 s.

## How this run differed from the pack (2026-11-29/30, DGX)
- **Data.** DIVAHisDB.tar.gz (Zenodo 19127869) was downloaded by the owner by hand and extracted under
  `$DATA_ROOT/diva-hisdb/raw/tar/`. The pack's unpacker found 0 train/val PAGE files in it, because the release
  ships train/val/public-test as one zip per manuscript (fix 4).
- **Archives deleted.** After extraction the zip/tar files were removed, at the owner's request; only the
  extracted files under `$DATA_ROOT/<dataset>/raw/` remain.
- **eb305.py fixes.** Four changes were made to `experiments/E-B3-05/eb305.py` during the pack and committed
  with these results: (1) strip leading/trailing spaces inside PAGE `points` (BADAM writes `"682,539 694,676 "`;
  kraken's `parse_page_coords` splits on single spaces and drops the line as having no baseline);
  (2) remove `custom="0"` from DIVA-HisDB PAGE files (kraken's `parse_page_custom` fails on it and ketos drops
  every page); (3) read the extra-testset key file one key per line (Muharaf page names contain spaces);
  (4) unpack DIVA-HisDB's whole-manuscript zips (`PAGE-gt-<ms>.zip`, `img-<ms>.zip`, split as a folder inside,
  CSG18/CSG863 named CS18/CS863). eb305.py is re-read on every call, so runs started before a fix used the fixed
  code from the step after the edit on.
- **GPU.** CUDA_VISIBLE_DEVICES=3, one A100-40GB, not shared with another training job. The pack ran its
  four datasets in parallel on GPUs 0, 1, 3 and 4. `APPROVE_OVER_6H=1` was set by the owner for the pack.
- **Smoke runs.** A LIMIT=10 run per dataset came first (moved to `$DATA_ROOT/_smoke_runs/E-B3-05/`); its 10
  zero-shot predictions were reused by the full run (same model, same images).
- **Test GT does not match the training GT.** The private-test PAGE GT holds main-text lines only (875 lines on
  30 pages, about 29 per page). The train, validation and public-test PAGE GT have about 100 lines per page,
  glosses (comment class) included. kraken finds the glosses as well, so recall is high and precision low.
  `test_region_UNVERIFIED` (hypotheses kept only inside the GT text region) is the fairer number.
- **Time.** 20 new pages segmented in 128 s.
- **Public-test check (added 2026-12-01).** `experiments/E-B3-05/public_test_diva.sh` scored both DIVA models on
  the ICDAR 2017 public test (30 pages, 2,897 GT lines, about 97 per page, glosses included like the training GT;
  no page shared with the private test). Results are `public_test*` in metrics.json and eval/:
  zero-shot P 0.912 / R 0.862 / F 0.887, fine-tuned P 0.903 / R 0.920 / F 0.911 (+0.025, from recall).
  With the GT convention of the training data, fine-tuning helps; the private-test drop is a GT-convention
  effect. GT-against-GT sanity on these lists read 1.0. 7 min on GPU 3 for both models; predictions in
  `$DATA_ROOT/diva-hisdb/work/e-b3-05/pred/{blla-7.2,ft-ep50-lim0-val0-seed42}-public_test/`.
- **Replication.** Predictions are kept (kraken JSON) in `$DATA_ROOT/diva-hisdb/work/e-b3-05/pred/blla-7.2/`; `eb305.py convert`
  and the evaluator jar rescore them without a GPU (command.txt has the exact calls).

## Comparison with reported numbers (fill in later, from read_paper leads)
| subset | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| test | | | | | | |
