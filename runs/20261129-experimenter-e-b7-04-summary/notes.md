# E-B7-04 summary

Jobs: 18, failed: 0 (jobs.tsv; per-job logs lane*_*.log). Per-run folders:
runs/20261129-experimenter-e-b7-04-<method>-<ms>-n<pages>-s<seed>/. The table (table.md) groups runs by manuscript,
method and training-set size; for 3 pages it gives mean ± population std over subset seeds.

Note: summarize collects every run folder with the prefix 20261129-experimenter-e-b7-04-, including runs from
earlier invocations on the same date (check the "runs" column). Smoke runs (id ending in
"-smoke") go only into the smoke summary.

## Reading the numbers
- "official" = average over test pages of the DIVA tool's per-page Mean IU (4 classes,
  NaN classes skipped by the tool). "port, pooled" = confusion counts summed over pages.
- Baseline F: Transkribus scheme; "in GT region" keeps predicted baselines whose midpoint is
  inside the GT TextRegion (competition Task 2 scope); "all" keeps every prediction.

## Comparison with reported numbers (fill in later, from read_paper leads)

## Execution and totals
- 33 runs (15 kraken, 15 U-Net, 3 kraken0), all ok (jobs_all.tsv). jobs.tsv = kraken phase (run.sh); jobs_unet_gpu{1,4,6,7}.tsv + jobs_unet_gpu1_first.tsv = U-Net lanes (the first U-Net job, CB55 n3 s0, ran under an earlier single-lane loop that was stopped by PID after the switch to claim lanes; its child finished normally; jobs_unet.tsv is that loop's empty log).
- Measured GPU-hours (wall time per job on its GPU): kraken 7.20, U-Net 2.45, kraken0 0.13, total 9.79. Longest run 0.91 GPU-h (kraken CB55 n3 s2).
- All runs: port_mismatch_pages empty, pages_scored_by_tool 10 per split, line sanity F = 1.0.

## Surprises / problems
Shared by all E-B7-04 runs of 2026-11-29 (DGX):
- Environment: the E-B3-02 kraken venv had been deleted to free space. It was rebuilt from
  `$DATA_ROOT/_envs/kraken.requirements.lock` (python3.10, torch 2.14.0+cu126 from the cu126 index,
  `pip freeze` identical to the lock, 6.9 GB), then `experiments/E-B3-02/setup.sh` re-created
  Java (/usr/bin/java, OpenJDK 11) and the cBAD jar (self-test F_1 0.8058). U-Net venv: torch
  2.14.1+cu126 / torchvision 0.29.1+cu126 (setup.sh `U_TORCH_INDEX`), numpy 2.2.6 instead of 2.5.4
  (Python 3.10 on the DGX; numpy 2.5.4 needs >= 3.12); 6.4 GB.
- Pack fixes: setup.sh pins torch/torchvision by exact local version when `U_TORCH_INDEX` is set;
  run.sh `SUM_ID=...$( [ "$SMOKE" = 1 ] && echo -smoke || true)`. Without the `|| true`, set -e made
  run.sh exit silently with status 1 whenever SMOKE=0.
- Dataset: Zenodo returned 403 twice to this host. The owner downloaded DIVAHisDB.tar.gz by hand
  (size and md5 as in setup.sh). The tarball is a mirror of the lab website. The dataset zips sit
  under `hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/diva-hisdb/hisdoc/`, and `all.zip` and
  `all-privateTest.zip` repeat the per-manuscript zips. The indexer therefore sees every page twice
  (150 "2 images, 2 pixel GT" problems). The doubles are byte-identical (md5 checked), and the counts
  are 20/10/10/10 per manuscript, with line GT on every page. The 120 "XML only" problems are spare
  `*_TEST` Task-2 XML copies and are not used.
- U-Net init: ImageNet ResNet-34 encoder (smp-hub/resnet34.imagenet). The owner approved it and
  placed the weights file by hand at `$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors`.
  The agent's own `ACCEPT_IMAGENET_WEIGHTS=1` fetch was blocked by the permission system. sha256
  6549ccd4...1103e was checked, and the weights load into smp.Unet(resnet34). All 15 U-Net runs
  used it; none used random init. The smoke test U-Net used random init (before the weights arrived).
- Scheduling: kraken + kraken0 ran through `run.sh` (METHODS=kraken, ZERO_SHOT=1) on GPU 3. The 15
  U-Net runs ran on GPUs 1, 4, 6 and 7 through `run_one.sh` directly, in claim-based lanes (mkdir
  claim per job, so no run was done twice), with CPU_JOBS=4 for the scorer in those lanes. GPUs 4, 6
  and 7 were started by the coordinating session under the owner's direct grant. Job records:
  summary `jobs.tsv` (kraken) and `jobs_unet_gpu*.tsv` (U-Net), merged in `jobs_all.tsv`.
- Timing: kraken is CPU-bound, not GPU-bound. About 7 s per epoch on CB55 even with 3 pages,
  because each epoch restarts the DataLoader workers and decodes full-resolution JPEGs. The GPU sat
  near 0 % most of the time, and the machine was CPU- and memory-loaded (swap full). The pack's
  epoch scaling (334 epochs for 3 pages) multiplies that per-epoch cost. kraken runs took
  0.24-0.91 GPU-h (README estimate 0.25-0.5), the U-Net runs 0.15-0.19 GPU-h, kraken0 about 0.04.
  The whole experiment took 9.79 GPU-h (README 6-12).
- GPU memory (nvidia-smi peak, A100 40 GB): kraken about 4.3 GB, kraken0 about 1.9 GB, U-Net about 7.8 GB
  (torch peak allocated 4.6 GB).
- Polygon tracing: many GT baselines have their midpoint outside every traced region polygon
  (CB55 741, CSG18 531, CSG863 602 lines over 50 pages each) and are attached to the nearest region
  (diva_data.py kraken-xml, as designed). The main-text "regions" traced from the pixel GT are
  fragmented (CB55 about 10 maintext components per page), so they are not the single text block that
  kraken's line-in-region model expects. That probably costs kraken region IU. Not changed.
- kraken0 (default model) predicts only a `text` region type, so it has no region score (baselines only, as designed).
- Comparison with reported numbers: results/results.csv rows r-0175..r-0178 (arXiv 2508.19162 Table 3,
  connectivity-aware UNet++, DIVA-HisDB baseline detection, cBAD-style F, mean of CB55/CSG18/CSG863,
  evaluation split and tolerance unstated, images downsampled x3):
  3 random pages UNet++ 87.65, +connectivity loss 89.79, +post-processing 95.58, and 20 pages 95.40.
  This pack's kraken, "in GT region" F on the private test set, mean over the three manuscripts:
  3 pages 87.7 (seed-mean per manuscript 97.9 / 89.7 / 75.5), all 20 pages 97.6 (99.1 / 96.7 / 97.0).
  That is close at 3 pages and higher at 20, but the protocols differ: their split and tolerance are
  unstated, and here predictions are filtered to the GT region. Not equal conditions. No reported
  Task-1 pixel mean IU is in results.csv, so the region numbers are not compared.
