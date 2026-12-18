# E-B3-03 smoke test — Orli on 5 cBAD 2019 test pages, GPU 3

`SMOKE=1 LIMIT=5 DEVICE=cuda:0 THREADS=4 CUDA_VISIBLE_DEVICES=3 bash experiments/E-B3-03/run.sh`, orli 0.0.2,
kraken 7.0.3, torch 2.9.1+cu126. All three scorings run end to end; no page without EOS; GT-vs-GT sanity
1.0 under both scorers (`eval/*sanity*.json`). Numbers in `table.md` are for 5 pages only and say nothing
about the full test set. Earlier smoke attempts with orli git head f495aee (768 lines per page) are
described in experiments/E-B3-03/README.md "Deviations"; the CPU attempt in
`../20261217-experimenter-orli-cbad2019-smoke-cpu-aborted/notes.md`.
