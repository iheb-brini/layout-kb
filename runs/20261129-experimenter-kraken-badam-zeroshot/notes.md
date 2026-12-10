# E-B3-05 — kraken baselines, badam, zeroshot

## What was run
- kraken 7.2, `segment -bl`, stock default model (kraken/blla.mlmodel, kraken 7.2), device cuda:0, native JSON output.
- Test pages: 80 (LIMIT=0). Splits used: splits/*.txt; counts: prepare_summary.json.

- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3, txt input, dynamic tolerance, no region filter
  (except `*_region_UNVERIFIED`). Numbers: metrics.json; per-page values: eval/*.txt.

## Dataset notes
- BADAM GT PAGE files are repaired before use: the Metadata block in the release is not well-formed
  XML and imageFilename points to the .path file. Validation split: seeded (SEED=42) 10% of train,
  listed in splits/val.txt. BADAM is not in the default model's training lists (checked by file name).

## Checks
- `sanity_*` rows (GT against itself) must read 1.0.
- Compare `pages_loaded` with `pages_total` in metrics.json; failed pages (if any): failed_pages.txt.
- peak GPU memory: nvidia-smi memory.used on the visible GPU, sampled every 2 s.

## How this run differed from the pack (2026-11-29/30, DGX)
- **Data.** BADAM was downloaded by the owner by hand (Zenodo refuses the DGX network) into `$DATA_ROOT/badam/raw/`.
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
- **GPU.** CUDA_VISIBLE_DEVICES=1, one A100-40GB, not shared with another training job. The pack ran its
  four datasets in parallel on GPUs 0, 1, 3 and 4. `APPROVE_OVER_6H=1` was set by the owner for the pack.
- **Smoke runs.** A LIMIT=10 run per dataset came first (moved to `$DATA_ROOT/_smoke_runs/E-B3-05/`); its 10
  zero-shot predictions were reused by the full run (same model, same images).
- **Fix 1 and scoring.** GT for scoring is read by eb305.py, not by kraken; it has 2,712 lines before and after
  the fix (same count in the fine-tune run), so this zero-shot number is unaffected.
- **Time.** 70 new pages segmented in 193 s; scoring on CPU.
- **Replication.** Predictions are kept (kraken JSON) in `$DATA_ROOT/badam/work/e-b3-05/pred/blla-7.2/`; `eb305.py convert`
  and the evaluator jar rescore them without a GPU (command.txt has the exact calls).

## Comparison with reported numbers (fill in later, from read_paper leads)
| subset | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| test | | | | | | |
