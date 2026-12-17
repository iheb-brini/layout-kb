"""E-B5-01 CPU phase of a deferred structure run.

Reads the tsr-inputs-*.pkl files written by tatr_hooks.eval_tsr_sample_defer during the GPU phase and calls
src/eval.py eval_tsr_sample on each (through tatr_hooks.eval_tsr_sample_saving, which also writes the cells
for E-B5-02), in a multiprocessing pool, exactly as src/eval.py evaluate() does. Then src/eval.py
compute_metrics_summary and print_metrics_summary, and the per-table list as --metrics_save_filepath would.

Run from <table-transformer>/src:  python score_tsr.py --pred DIR --pool 8 [--subset N --seed 0]
"""
import argparse
import glob
import json
import multiprocessing
import os
import pickle
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def load_records(pred_dir):
    recs = []
    for p in sorted(glob.glob(os.path.join(pred_dir, "tsr-inputs-*.pkl"))):
        with open(p, "rb") as f:
            while True:
                try:
                    recs.append(pickle.load(f))
                except EOFError:
                    break
    return recs


RECS = []  # filled before the fork; workers read it copy-on-write (no tensors through pipes: torch would
           # share each one through a file descriptor, which ran out on the DGX)


def _work(i):
    import tatr_hooks
    rec = RECS[i]
    return tatr_hooks.eval_tsr_sample_saving(rec["target"], rec["pred_logits"], rec["pred_bboxes"], rec["mode"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pred", required=True)
    ap.add_argument("--pool", type=int, default=8)
    ap.add_argument("--subset", type=int, default=0, help="score a random subset of N tables (0 = all)")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    sys.path.insert(0, os.getcwd())
    sys.path.insert(1, os.path.join(os.getcwd(), "..", "detr"))
    sys.path.append(HERE)
    os.environ["E_B5_01_PRED_DIR"] = a.pred
    import eval as tatr_eval

    t0 = time.time()
    recs = load_records(a.pred)
    recs.sort(key=lambda r: r["target"]["img_path"])
    ids = [r["target"]["img_path"].split("/")[-1].split(".")[0] for r in recs]
    assert len(ids) == len(set(ids)), "duplicate tables in tsr-inputs"
    print(f"loaded {len(recs)} tables in {time.time() - t0:.0f} s", flush=True)
    if a.subset and a.subset < len(recs):
        recs = random.Random(a.seed).sample(recs, a.subset)
        print(f"random subset: {len(recs)} tables (random.Random({a.seed}).sample over tables sorted by id)")
    with open(os.path.join(a.pred, "tsr-scored-ids.txt"), "w") as f:
        f.write("\n".join(sorted(r["target"]["img_path"].split("/")[-1].split(".")[0] for r in recs)) + "\n")

    t1 = time.time()
    metrics = []
    RECS.extend(recs)
    with multiprocessing.get_context("fork").Pool(a.pool) as pool:
        for i, m in enumerate(pool.imap_unordered(_work, range(len(RECS)), chunksize=8), 1):
            metrics.append(m)
            if i % 2000 == 0 or i == len(recs):
                el = time.time() - t1
                print(f"scored {i}/{len(recs)}  {el:.0f} s  eta {el / i * (len(recs) - i):.0f} s", flush=True)
    clean = [{k: (float(v) if hasattr(v, "item") else v) for k, v in m.items()} for m in metrics]
    with open(os.path.join(a.pred, "structure-per-table-metrics.json"), "w") as f:
        json.dump(clean, f)
    summary = tatr_eval.compute_metrics_summary(metrics, "eval")
    tatr_eval.print_metrics_summary(summary)
    print(f"Total GriTS scoring time for {len(metrics)} samples: {time.time() - t1:.0f} s")


if __name__ == "__main__":
    main()
