#!/usr/bin/env python3
"""Small helpers for E-B3-07 run scripts (standard library only).

Subcommands
  datasets     read experiments/shared/arabic_lines/datasets.json; print one line per dataset:
               name, prepared (1/0), licence, examples allowed (1/0)
  ids          page ids of one split of a prepared dataset (test, val, fewshot k/seed)
  split-file   copy of splits.json with the test list cut to --test-limit pages (smoke runs)
  jobs         check every requested (dataset, k, seed) draw and print the job list
  estimate     GPU-hour estimate per job and in total; exit 3 above the budget gate
  kraken-exp   add early stopping to the experiment file written by E-B3-05's `eb305.py expfile`
  metrics      assemble a run's metrics.json from score.py output and training summaries
  truncate-log copy a log, keeping head and tail if it is larger than --max-bytes
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

KS = ("1", "3", "5")
SEEDS = ("s0", "s1", "s2")


def die(msg, code=1):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- datasets.json
def dataset_entries(path):
    """Accepts {"datasets": [...]}, a list, or a dict keyed by name; entries are names or dicts
    with one of name/id/slug/dataset. Returns [(name, entry_dict)]. (UNVERIFIED: the exact schema
    of the shared file, which another pack writes.)"""
    d = json.loads(Path(path).read_text())
    if isinstance(d, dict) and isinstance(d.get("datasets"), (list, dict)):
        d = d["datasets"]
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            out.append((str(k), v if isinstance(v, dict) else {}))
    elif isinstance(d, list):
        for v in d:
            if isinstance(v, str):
                out.append((v, {}))
            elif isinstance(v, dict):
                name = next((v[k] for k in ("slug", "id", "dataset", "name") if v.get(k)), None)
                if name:
                    out.append((str(name), v))
    return out


def licence_of(entry):
    for k in ("licence", "license", "licence_id", "license_id", "licence_spdx", "license_spdx"):
        v = entry.get(k)
        if isinstance(v, dict):
            v = v.get("id") or v.get("spdx") or v.get("name")
        if v:
            return str(v)
    return ""


def examples_allowed(lic):
    """Only for a stated licence without a non-commercial term (README "Examples")."""
    return bool(lic) and not re.search(r"\bNC\b|non[- ]?commercial|research[- ]only|unknown|unclear", lic, re.I)


def ds_dir(data_root, name):
    return Path(data_root) / "arabic-lines" / name


def is_prepared(data_root, name):
    d = ds_dir(data_root, name)
    return (d / "splits.json").is_file() and (d / "images").is_dir() and (d / "gt").is_dir()


def cmd_datasets(a):
    for name, e in dataset_entries(a.file):
        if e.get("available") is False:
            continue
        lic = licence_of(e)
        print(f"{name}\t{int(is_prepared(a.data_root, name))}\t{lic or '-'}\t{int(examples_allowed(lic))}")
    return 0


# ---------------------------------------------------------------- splits
def load_splits(data_root, name):
    p = ds_dir(data_root, name) / "splits.json"
    if not p.is_file():
        die(f"{p} missing: run experiments/E-B3-06/setup.sh (it runs shared/arabic_lines/prepare.py)")
    return json.loads(p.read_text())


def split_ids(sp, which, k=None, seed=None):
    if which in ("test", "val"):
        return list(sp.get(which) or [])
    if which == "fewshot":
        return list(((sp.get("fewshot") or {}).get(str(k)) or {}).get(seed) or [])
    die(f"unknown split {which}")


def cmd_ids(a):
    sp = load_splits(a.data_root, a.dataset)
    ids = split_ids(sp, a.which, a.k, a.seed)
    if a.limit and a.limit > 0:
        ids = ids[:a.limit]
    if not ids and a.which != "val":
        die(f"{a.dataset}: split {a.which} {a.k or ''} {a.seed or ''} is empty")
    Path(a.out).write_text("\n".join(ids) + ("\n" if ids else ""))
    print(len(ids))
    return 0


def cmd_split_file(a):
    sp = json.loads(Path(a.src).read_text())
    if a.test_limit and a.test_limit > 0:
        sp["test"] = list(sp.get("test") or [])[:a.test_limit]
    Path(a.out).write_text(json.dumps(sp, indent=1))
    return 0


def cmd_jobs(a):
    ok = True
    jobs = []
    for ds in a.datasets.split():
        sp = load_splits(a.data_root, ds)
        test = set(sp.get("test") or [])
        if not test:
            print(f"ERROR: {ds}: empty test split", file=sys.stderr); ok = False; continue
        d = ds_dir(a.data_root, ds)
        for k in a.ks.split():
            for s in (getattr(a, f"seeds_k{k}", None) or a.seeds).split():
                ids = split_ids(sp, "fewshot", k, s)
                if len(ids) != int(k):
                    print(f"ERROR: {ds}: fewshot[{k}][{s}] has {len(ids)} pages, expected {k}", file=sys.stderr)
                    ok = False; continue
                if set(ids) & test:
                    print(f"ERROR: {ds}: fewshot[{k}][{s}] overlaps the test split", file=sys.stderr)
                    ok = False; continue
                miss = [i for i in ids if not (d / "gt" / f"{i}.xml").is_file()]
                if miss:
                    print(f"ERROR: {ds}: no GT for few-shot pages {miss}", file=sys.stderr); ok = False; continue
                for m in a.methods.split():
                    jobs.append((m, ds, k, s))
    if not ok:
        return 1
    order = {"kraken-ft": 0, "unetpp-cc": 1, "unet": 2}
    jobs.sort(key=lambda j: (order.get(j[0], 9), j[1], int(j[2]), j[3]))
    Path(a.out).write_text("".join(" ".join(j) + "\n" for j in jobs))
    print(len(jobs))
    return 0


# ---------------------------------------------------------------- estimate
def job_hours(m, k, n_val, n_test, c):
    k = int(k)
    if m == "kraken-ft":
        rep = math.ceil(c["KRAKEN_EPOCH_PAGES"] / k)
        epochs = math.ceil(c["KRAKEN_STEPS"] / (k * rep))
        s = (epochs * k * rep * c["SEC_KRAKEN_STEP"] + epochs * c["SEC_KRAKEN_EPOCH"]
             + epochs * n_val * c["SEC_KRAKEN_VAL_PAGE"] + n_test * c["SEC_KRAKEN_TEST_PAGE"])
    elif m == "unet":
        nv = math.ceil(c["UNET_STEPS"] / c["UNET_VAL_EVERY"])
        s = c["UNET_STEPS"] * c["SEC_UNET_STEP"] + nv * n_val * c["SEC_PIX_VAL_PAGE"] + n_test * c["SEC_PIX_TEST_PAGE"]
    elif m == "unetpp-cc":
        spe = max(1, c["UNETPP_EPOCH_PATCHES"] // 8)
        e1, e2 = c["UNETPP_EPOCHS1"], c["UNETPP_EPOCHS2"]
        s = ((e1 + e2) * spe * c["SEC_UNETPP_STEP"] + e2 * spe * c["SEC_CC_STEP"]
             + (e1 + e2 + 2) * n_val * c["SEC_PIX_VAL_PAGE"] + n_test * c["SEC_PIX_TEST_PAGE"])
    else:
        die(f"unknown method {m}")
    return s / 3600.0


def cmd_estimate(a):
    c = {}
    for kv in a.const:
        k, v = kv.split("=", 1)
        c[k] = float(v)
    jobs = [ln.split() for ln in Path(a.jobs).read_text().splitlines() if ln.strip()]
    counts, rows, tot = {}, [], 0.0
    per = {}
    for m, ds, k, s in jobs:
        if ds not in counts:
            sp = load_splits(a.data_root, ds)
            nt, nv = len(sp.get("test") or []), len(sp.get("val") or [])
            if a.test_limit > 0:
                nt = min(nt, a.test_limit)
            if a.val_limit > 0:
                nv = min(nv, a.val_limit)
            counts[ds] = (nv, nt)
        h = job_hours(m, k, counts[ds][0], counts[ds][1], c)
        tot += h
        per[(m, ds)] = per.get((m, ds), 0.0) + h
        rows.append(h)
    print("UNVERIFIED estimate (upper bound: no early stopping; speeds from README 'Time'):")
    for ds, (nv, nt) in counts.items():
        print(f"  {ds}: {nt} test pages, {nv} validation pages")
    for (m, ds), h in sorted(per.items()):
        print(f"  {m:10s} {ds:14s} {h:6.2f} GPU-h")
    big = max(rows) if rows else 0.0
    print(f"  total {tot:.1f} GPU-h for {len(jobs)} jobs; largest single job {big:.2f} GPU-h")
    Path(a.out).write_text(json.dumps({"total_gpu_hours": round(tot, 2), "max_job_gpu_hours": round(big, 2),
                                       "jobs": len(jobs), "counts": counts, "constants": c}, indent=1))
    if tot > a.budget or big > a.max_job:
        return 3
    return 0


# ---------------------------------------------------------------- kraken
def cmd_kraken_exp(a):
    exp = json.loads(Path(a.src).read_text())   # eb305.py expfile writes JSON (valid YAML)
    st = exp["segtrain"]
    st.update({"quit": a.quit, "epochs": a.epochs, "cos_t_max": a.epochs, "freq": a.freq})
    if a.quit == "early":
        st.update({"min_epochs": a.min_epochs, "lag": a.lag})
    if a.workers is not None:
        exp["num_workers"] = a.workers
    Path(a.out).write_text(json.dumps(exp, indent=2) + "\n")
    print(json.dumps({k: st[k] for k in ("quit", "epochs", "cos_t_max", "freq") } | (
        {"min_epochs": a.min_epochs, "lag": a.lag} if a.quit == "early" else {})))
    return 0


# ---------------------------------------------------------------- metrics.json
def cmd_metrics(a):
    out = {"experiment": "E-B3-07", "status": "complete", "method": a.method, "dataset": a.dataset,
           "k": int(a.k), "seed": a.seed, "smoke": bool(a.smoke),
           "score_source": "experiments/shared/arabic_lines/score.py (output kept verbatim under 'score')"}
    p = Path(a.score)
    if not p.is_file():
        die(f"no score output at {p}")
    out["score"] = json.loads(p.read_text())
    for item in a.json or []:
        k, path = item.split("=", 1)
        if Path(path).is_file():
            try:
                out[k] = json.loads(Path(path).read_text())
            except ValueError:
                out[k] = {"unreadable": path}
    for item in a.extra or []:
        k, v = item.split("=", 1)
        try:
            v = json.loads(v)
        except ValueError:
            pass
        out[k] = v
    Path(a.out).write_text(json.dumps(out, indent=1))
    return 0


def cmd_truncate_log(a):
    src, dst = Path(a.src), Path(a.dst)
    data = src.read_bytes() if src.is_file() else b""
    if len(data) > a.max_bytes:
        h = a.max_bytes // 2
        mark = f"\n\n[... {len(data) - 2 * h} bytes removed from the middle; full log: {src} ...]\n\n".encode()
        data = data[:h] + mark + data[-h:]
    dst.write_bytes(data)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("datasets"); p.add_argument("--file", required=True); p.add_argument("--data-root", required=True)
    p = sp.add_parser("ids"); p.add_argument("--data-root", required=True); p.add_argument("--dataset", required=True)
    p.add_argument("--which", required=True, choices=["test", "val", "fewshot"])
    p.add_argument("--k"); p.add_argument("--seed"); p.add_argument("--limit", type=int, default=0)
    p.add_argument("--out", required=True)
    p = sp.add_parser("split-file"); p.add_argument("--src", required=True); p.add_argument("--out", required=True)
    p.add_argument("--test-limit", type=int, default=0)
    p = sp.add_parser("jobs"); p.add_argument("--data-root", required=True); p.add_argument("--datasets", required=True)
    p.add_argument("--methods", required=True); p.add_argument("--ks", required=True); p.add_argument("--seeds", required=True)
    for k in KS:
        p.add_argument(f"--seeds-k{k}", default=None, help=f"draws for k={k} (default: --seeds)")
    p.add_argument("--out", required=True)
    p = sp.add_parser("estimate"); p.add_argument("--jobs", required=True); p.add_argument("--data-root", required=True)
    p.add_argument("--val-limit", type=int, default=0); p.add_argument("--test-limit", type=int, default=0)
    p.add_argument("--budget", type=float, default=40.0); p.add_argument("--max-job", type=float, default=6.0)
    p.add_argument("--const", nargs="+", required=True); p.add_argument("--out", required=True)
    p = sp.add_parser("kraken-exp"); p.add_argument("--src", required=True); p.add_argument("--out", required=True)
    p.add_argument("--quit", choices=["early", "fixed"], default="early"); p.add_argument("--epochs", type=int, required=True)
    p.add_argument("--min-epochs", type=int, default=1); p.add_argument("--lag", type=int, default=10)
    p.add_argument("--freq", type=float, default=1.0); p.add_argument("--workers", type=int)
    p = sp.add_parser("metrics"); p.add_argument("--out", required=True); p.add_argument("--method", required=True)
    p.add_argument("--dataset", required=True); p.add_argument("--k", required=True); p.add_argument("--seed", required=True)
    p.add_argument("--smoke", type=int, default=0); p.add_argument("--score", required=True)
    p.add_argument("--json", nargs="*"); p.add_argument("--extra", nargs="*")
    p = sp.add_parser("truncate-log"); p.add_argument("--src", required=True); p.add_argument("--dst", required=True)
    p.add_argument("--max-bytes", type=int, default=200 * 1024)
    a = ap.parse_args()
    return {"datasets": cmd_datasets, "ids": cmd_ids, "split-file": cmd_split_file, "jobs": cmd_jobs,
            "estimate": cmd_estimate, "kraken-exp": cmd_kraken_exp, "metrics": cmd_metrics,
            "truncate-log": cmd_truncate_log}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
