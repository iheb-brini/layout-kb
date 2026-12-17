"""Run table-transformer src/main.py --mode eval unchanged, with the read-only hooks of tatr_hooks.py (E-B5-01).

Usage: cd <table-transformer>/src && python run_eval.py <main.py arguments...>
(run.sh calls it with the pack directory on PYTHONPATH-free sys.path via an absolute path.)

* multiprocessing start method "spawn": src/eval.py forks a Pool for GriTS after CUDA and DataLoader threads
  exist; E-B5-03 saw the forked workers deadlock on the DGX (experiments/E-B5-03/run.sh).
* The COCO stats that src/eval.py prints are also written to $E_B5_01_PRED_DIR/<data_type>-coco-stats.json.
"""
import json
import multiprocessing
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    multiprocessing.set_start_method("spawn")
    sys.path.insert(0, os.getcwd())                 # table-transformer/src
    sys.path.insert(1, os.path.join(os.getcwd(), "..", "detr"))
    sys.path.append(HERE)
    import main as tatr_main                        # src/main.py (its own sys.path.append("../detr"))
    import eval as tatr_eval
    import tatr_hooks

    data_type = sys.argv[sys.argv.index("--data_type") + 1]
    tatr_hooks.install(data_type)

    orig_evaluate = tatr_eval.evaluate

    def evaluate(*a, **k):
        t0 = time.time()
        stats, coco_evaluator = orig_evaluate(*a, **k)
        names = ["AP", "AP50", "AP75", "AP_small", "AP_medium", "AP_large",
                 "AR1", "AR10", "AR100", "AR_small", "AR_medium", "AR_large"]
        out = {"coco_eval_bbox": dict(zip(names, stats["coco_eval_bbox"])),
               "num_images": len(a[5]) if len(a) > 5 else None,
               "evaluate_wall_s": time.time() - t0,
               "per_category": {}}
        ce = coco_evaluator.coco_eval["bbox"]
        # per-category AP from the same accumulated COCOeval (precision[T,R,K,A,M]); -1 = no GT
        import numpy as np
        prec = ce.eval["precision"]
        for k, cat in enumerate(ce.params.catIds):
            p = prec[:, :, k, 0, -1]
            if (p > -1).any():
                out["per_category"][str(cat)] = {"AP": float(np.mean(p[p > -1])),
                                                 "AP50": float(np.mean(p[0][p[0] > -1]))}
        with open(os.path.join(os.environ["E_B5_01_PRED_DIR"], f"{data_type}-coco-stats.json"), "w") as f:
            json.dump(out, f, indent=1)
        return stats, coco_evaluator

    tatr_eval.evaluate = evaluate

    if os.environ.get("E_B5_01_DEFER_TSR") == "1" and data_type == "structure":
        # Deferred mode only stores eval_tsr_sample's inputs (cheap), so run it in-process instead of through
        # src/eval.py's multiprocessing.Pool: sending ~10k tables of torch tensors to a pool at once exhausted
        # torch's shared-memory file descriptors on the DGX ("unable to mmap ... Cannot allocate memory").
        class _Done:
            def __init__(self, v):
                self.v = v

            def get(self):
                return self.v

        class SerialPool:
            def __init__(self, *a, **k):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

            def starmap_async(self, fn, args):
                return _Done([fn(*x) for x in args])

        import types
        tatr_eval.multiprocessing = types.SimpleNamespace(Pool=SerialPool)
    sys.argv = ["main.py"] + sys.argv[1:]
    tatr_main.main()
