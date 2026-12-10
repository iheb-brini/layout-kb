# E-B3-05 — kraken baselines, muharaf, finetune

## What was run
- kraken 7.2, `segment -bl`, fine-tuned from blla.mlmodel: /home/ihebri/data/layout-kb/muharaf-pagexml/work/e-b3-05/models/ft-ep50-lim0-val0-seed42/best_0.4603.safetensors, device cuda:0, native JSON output.
- Test pages: 66 (LIMIT=0). Splits used: splits/*.txt; counts: prepare_summary.json.
- Fine-tuning: ketos segtrain --load blla.mlmodel, 50 epochs, 1100 train / 50 val pages, settings in ketos_experiment.yml; kept checkpoints in checkpoints.json.
- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3, txt input, dynamic tolerance, no region filter
  (except `*_region_UNVERIFIED`). Numbers: metrics.json; per-page values: eval/*.txt.

## Dataset notes
- **Licence:** CC-BY-NC-SA-4.0, research use only (owner approval 2026-11-28). Overlays are kept in
  /home/ihebri/data/layout-kb/muharaf-pagexml/work/e-b3-05/examples/20261129-experimenter-kraken-muharaf-finetune, not in this folder; nothing goes to probe/.
- **Contamination:** the default model was trained on 1,011 Muharaf pages (model card), including
  53 of the 66 set0 test pages. Clean zero-shot numbers: `blla_test_all` (all Muharaf pages
  in the model's own test split) and the `blla_*` subsets of set0 test (small).

## Checks
- `sanity_*` rows (GT against itself) must read 1.0.
- Compare `pages_loaded` with `pages_total` in metrics.json; failed pages (if any): failed_pages.txt.
- peak GPU memory: nvidia-smi memory.used on the visible GPU, sampled every 2 s.

## How this run differed from the pack (2026-11-29/30, DGX)
- **Data.** public_data_files_corrected.tar.bz2 was downloaded by the owner by hand and extracted under
  `$DATA_ROOT/muharaf-pagexml/raw/`.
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
- **GPU.** CUDA_VISIBLE_DEVICES=4, one A100-40GB, not shared with another training job. The pack ran its
  four datasets in parallel on GPUs 0, 1, 3 and 4. `APPROVE_OVER_6H=1` was set by the owner for the pack.
- **Smoke runs.** A LIMIT=10 run per dataset came first (moved to `$DATA_ROOT/_smoke_runs/E-B3-05/`); its 10
  zero-shot predictions were reused by the full run (same model, same images).
- **GPU 4** was lent by its owner on 2026-11-29.
- **Time.** 4.10 GPU-hours for 50 epochs (1,100 train / 50 val pages), peak 15.9 GB.
- **No overlays here** (licence, see Dataset notes).
- **Replication.** Predictions are kept (kraken JSON) in `$DATA_ROOT/muharaf-pagexml/work/e-b3-05/pred/ft-ep50-lim0-val0-seed42/`; `eb305.py convert`
  and the evaluator jar rescore them without a GPU (command.txt has the exact calls).

## Comparison with reported numbers (fill in later, from read_paper leads)
| subset | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| test | | | | | | |
