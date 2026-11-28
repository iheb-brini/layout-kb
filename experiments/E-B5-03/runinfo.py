#!/usr/bin/env python3
"""Run-folder helpers for E-B5-03 (HANDOVER 6.6). Standard library only.

  runinfo.py config  OUT key=value ...       -> config.yaml (values parsed as JSON when possible)
  runinfo.py metrics OUT [--main FILE] [--json name=FILE ...] [--glosat name=FILE ...] [--set key=value ...]
      --main    scorer output whose keys are lifted to the top level of metrics.json
      --json    any JSON file, stored under its name
      --glosat  stdout of a GloSAT dla/src/eval_*.py script, parsed into numbers (the raw text is kept too)
  runinfo.py epochs LOG OUT                  -> per-epoch val AP table from a src/main.py training log
"""
import json
import re
import sys

NUM = r"([-+0-9.eE]+|None)"


def val(v):
    try:
        return json.loads(v)
    except ValueError:
        return v


def yaml_lines(d, ind=0):
    out = []
    for k, v in d.items():
        if isinstance(v, dict):
            out.append("  " * ind + f"{k}:")
            out += yaml_lines(v, ind + 1)
        else:
            out.append("  " * ind + f"{k}: {json.dumps(v)}")
    return out


def num(s):
    return None if s == "None" else float(s)


def parse_glosat(text):
    """Lines printed by GloSAT eval_ICDAR.py, eval_ICDAR_wF1.py, eval_rows_n_cols_only.py."""
    r = {"raw": text.strip().splitlines()[-6:]}
    m = re.search(r"F1 scores\s+" + NUM, text)
    if m:
        r["weighted_avg_f1"] = num(m.group(1))
    for name in ("Table", "Cell", "row", "col"):
        m = re.search(rf"^{name}:\s*Precision:\s*{NUM}\s*Recall:\s*{NUM}", text, re.M)
        if m:
            p, q = num(m.group(1)), num(m.group(2))
            r[name.lower()] = {"precision": p, "recall": q,
                               "f1": (2 * p * q / (p + q)) if p and q else (0.0 if p is not None and q is not None else None)}
    m = re.search(r"row F1\s+" + NUM + r"\s+col F1\s+" + NUM, text)
    if m:
        r["row_f1"], r["col_f1"] = num(m.group(1)), num(m.group(2))
    return r


def main():
    cmd, out, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd == "config":
        d = {}
        for kv in rest:
            k, v = kv.split("=", 1)
            d[k] = val(v)
        open(out, "w").write("\n".join(yaml_lines(d)) + "\n")
    elif cmd == "metrics":
        d, i = {}, 0
        while i < len(rest):
            flag, arg = rest[i], rest[i + 1]
            i += 2
            if flag == "--main":
                d.update(json.load(open(arg)))
            elif flag == "--json":
                k, p = arg.split("=", 1)
                d[k] = json.load(open(p))
            elif flag == "--glosat":
                k, p = arg.split("=", 1)
                d.setdefault("glosat_protocol", {})[k] = parse_glosat(open(p).read())
            elif flag == "--set":
                k, v = arg.split("=", 1)
                d[k] = val(v)
            else:
                sys.exit(f"unknown flag {flag}")
        json.dump(d, open(out, "w"), indent=2)
    elif cmd == "epochs":
        # src/main.py prints per epoch: "pubmed: AP50: x, AP75: y, AP: z, AR: w" (val split)
        rows = []
        log, dest = out, rest[0]
        for m in re.finditer(r"pubmed: AP50: ([0-9.]+), AP75: ([0-9.]+), AP: ([0-9.]+), AR: ([0-9.]+)", open(log).read()):
            rows.append({"epoch": len(rows) + 1, "val_AP50": float(m.group(1)), "val_AP75": float(m.group(2)),
                         "val_AP": float(m.group(3)), "val_AR": float(m.group(4))})
        json.dump(rows, open(dest, "w"), indent=1)
        print(f"{len(rows)} epochs parsed")
    else:
        sys.exit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()
