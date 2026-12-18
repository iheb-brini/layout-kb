# E-B3-03: Orli base model on cBAD 2019 test, reproduced from the released weights (2026-12-17/18, DGX)

## What was run
- Code: `experiments/E-B3-03/` (`run.sh`; `finish.sh` for the scoring after inference, see "Timeline").
  orli 0.0.2 (PyPI) with `orli_base.safetensors` (Zenodo 10.5281/zenodo.20558179), kraken 7.0.3, torch 2.9.1+cu126.
- Data: cBAD 2019 test split, 1511 pages (Zenodo 3568023, CC-BY-4.0), from Drive `datasets/cbad-2019`.
- Three scorings:
  - (a) the paper's protocol: `orli compile -r 1920 1440` + `orli test`, bf16-mixed;
  - (a2) `orli/metrics.py` on infer.py's saved predictions (bf16-true), all 1511 pages;
  - (b) the Transkribus BaseLineEvaluationScheme v0.1.3 jar on the same predictions, as every other cBAD row here.
- Sanity: GT against GT on 20 pages gives 1.0 under both scorers.

## Results

| scorer | pages | P | R | F |
| --- | ---: | ---: | ---: | ---: |
| reported (r-0084, `orli test`) | ? | 0.9378 | 0.9302 | 0.9340 |
| **(a) `orli test`, paper protocol** | 1467 | **0.9417** | **0.9363** | **0.9390** |
| (a2) orli/metrics.py, infer.py predictions | 1511 | 0.9082 | 0.9018 | 0.9050 |
| (a2), pages with GT lines only | 1467 | 0.9354 | 0.9289 | 0.9321 |
| (b) Transkribus jar | 1511 | 0.8855 | 0.9171 | 0.9010 |
| (b), pages with GT lines only | 1467 | 0.9121 | 0.9146 | 0.9134 |
| kraken 7.2 blla stock, jar (r-0205) | 1511 | 0.9135 | 0.9228 | 0.9181 |

## Findings
1. **The reported number reproduces.** The paper's own protocol gives F 0.9390 against the reported 0.9340 (+0.005).
2. **Why (a) and (a2) differ: the page set.** `orli compile --allow-textless` keeps 1467 pages: it drops the 44 test pages that have no GT baseline.
   - On those 44 pages any prediction scores P = 0 (250 predicted lines in all), and they pull (a2) down to 0.905.
   - Restricted to the same 1467 pages, (a2) gives 0.932, within 0.002 of the reported 0.934.
   - The remaining gap of 0.007 to (a) is precision (bf16-mixed vs bf16-true) plus how `orli test` builds its GT. It reports 61.1 GT lines per page against 66.3 from the PAGE XML on the same pages, so it likely caps or merges some GT lines. Not checked further.
3. **Under the KB's usual scorer, Orli is not better than kraken on this set.** The jar gives Orli F 0.901 on all 1511 pages, against kraken's stock model at 0.918 on the same pages and jar. Excluding empty pages raises Orli to 0.913; kraken was not rescored that way.
   - Kraken's stock model was trained on 1,268 of these 1,511 test pages (r-0205), so its number is optimistic.
   - Orli has no cBAD-specific training ("without dataset-specific adaptation", r-0084).
4. **Truncation:** 14 of 1467 pages in (a), and 17 of 1511 for infer.py, end without EOS. These are the pages with the most lines; one GT page has 3393 lines.

## Timeline and timing (wall clock)
- `orli test` on GPU 3: 12,581 s (3.5 h), mostly the CPU pair-matching loop in `orli.metrics.match_baselines` (~200 µs per pred × GT pair).
- infer.py: pre-run as two shards on GPUs 0 and 1 (17 Dec 21:59–22:25; 1531 s and 1467 s; logs `$DATA_ROOT/_logs/E-B3-03-infer-shard{0,1}.log`).
  - run.sh's own infer step then found every prediction present. So `infer_seconds=13` in `eval/timing.txt` and `metrics.json` is not an inference time.
- (a2) in run.sh: one process, started 17 Dec 23:11. It was stopped on 18 Dec at 07:24 after 8 h 13 min with no output (machine load ~81, 48 cores).
  - `finish.sh` reran (a2) as 16 single-threaded shards and (b) beside it: (a2) 3,356 s, jar 137 s. The sharded and single-process outputs were identical on a 3-page check.
  - finish.sh's last step (summarize.py) crashed on the hand-written `infer_seconds=n/a` line in timing.txt. The parser now skips non-numeric values; summarize.py was rerun by hand.
- GPU: about 3.5 GPU-h for (a) plus about 0.8 GPU-h for inference (A100-40GB).

## Deviations
- infer.py uses bf16-true: kraken's CLI with bf16-mixed runs in float32 and never stops (README "Deviations").
- orli git head f495aee does not work with the released weights; orli 0.0.2 from PyPI was used.
- Smoke runs: `../20261217-experimenter-orli-cbad2019-smoke/` (5 pages, GPU) and `../20261217-experimenter-orli-cbad2019-smoke-cpu-aborted/` (why CPU is not feasible).

## Archive
Predictions (infer.py JSON per page, evaluator txt), test.arrow manifest, metric shards, per-page jar output, logs:
Drive `experiments/E-B3-03/E-B3-03-outputs.tar.zst` (see `$DATA_ROOT/_archives/UPLOAD.tsv`). No cBAD images inside.
`gpu_mem.csv.gz` is the GPU memory log, gzipped.
