#!/usr/bin/env python3
"""Score <out>/<setting>/<variant>/*.txt against the work folder's gt_txt with the Transkribus
BaseLineEvaluationScheme v0.1.3 jar (txt input, dynamic tolerance, no region filter: as E-B3-02).

Writes <evaldir>/<name>.txt (full tool output, per-page P/R/F) and <name>.json (parsed by
experiments/E-B3-02/cbad_eval.py `parse`). Several (setting, variant) pairs run in parallel.

usage: score.py --work W --out O --evaldir E --jar J [--java java] [--jobs 4] --pairs setting/variant ... [--prefix name_]
"""
import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

CBAD_EVAL = Path(__file__).resolve().parent.parent / "E-B3-02" / "cbad_eval.py"


def one(a, pair):
    st, var = pair.split("/")
    name = f"{a.prefix}{st}__{var}"
    ev = Path(a.evaldir).resolve()
    ev.mkdir(parents=True, exist_ok=True)
    keys = Path(a.out, "keys.txt").read_text().split()
    lst = ev / "lists"
    lst.mkdir(exist_ok=True)
    t, r = lst / f"{name}.truth.lst", lst / f"{name}.reco.lst"
    t.write_text("".join(str(Path(a.work, "gt_txt", f"{k}.txt").resolve()) + "\n" for k in keys))
    r.write_text("".join(str(Path(a.out, st, var, f"{k}.txt").resolve()) + "\n" for k in keys))
    with open(ev / f"{name}.txt", "w") as fp:
        subprocess.run([a.java, "-Xmx6g", "-Djava.awt.headless=true", "-jar", a.jar, str(t), str(r), "-no_s"],
                       stdout=fp, stderr=subprocess.STDOUT, cwd=ev, check=False)
    subprocess.run([sys.executable, str(CBAD_EVAL), "parse", "--eval-out", str(ev / f"{name}.txt"),
                    "--out", str(ev / f"{name}.json")], check=True, stdout=subprocess.DEVNULL)
    d = json.loads((ev / f"{name}.json").read_text())
    return name, d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--evaldir", required=True)
    ap.add_argument("--jar", required=True)
    ap.add_argument("--java", default="java")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--prefix", default="")
    ap.add_argument("--pairs", nargs="+", required=True)
    a = ap.parse_args()
    with ThreadPoolExecutor(a.jobs) as ex:
        for name, d in ex.map(lambda p: one(a, p), a.pairs):
            print(f"{name}\tP {d['P']}\tR {d['R']}\tF {d['F']}\tloaded {d['pages_loaded']}/{d['pages_total']}\t"
                  f"hypo {d['hypo_lines']} gt {d['gt_lines']}", flush=True)


if __name__ == "__main__":
    main()
