#!/usr/bin/env python3
"""Small helpers that write the run-folder files of HANDOVER section 6.6. Standard library only.

  runinfo.py config  OUT key=value ...        -> config.yaml (values parsed as JSON when possible)
  runinfo.py metrics OUT [--score split=FILE ...] [--set key=value ...]
                                              -> metrics.json

metrics.json keeps the scorer output of each split as it is (under "scores"), so nothing is lost
whatever keys ../E-B2-02/eval_coco.py writes, and lifts the usual summary keys to the top level
when it finds them. Metric slugs from cards/metrics/ were not defined when this was written;
the curator maps them.
"""
import json
import sys


def parse_value(v):
    try:
        return json.loads(v)
    except ValueError:
        return v


def yaml_scalar(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if v is None:
        return "null"
    if isinstance(v, (int, float)):
        return repr(v)
    return json.dumps(str(v))  # a JSON string is a valid YAML double-quoted scalar


def write_yaml(d, indent=0):
    lines = []
    for k, v in d.items():
        pad = "  " * indent
        if isinstance(v, dict):
            lines.append(f"{pad}{k}:")
            lines.extend(write_yaml(v, indent + 1))
        elif isinstance(v, list):
            lines.append(f"{pad}{k}: [{', '.join(yaml_scalar(x) for x in v)}]")
        else:
            lines.append(f"{pad}{k}: {yaml_scalar(v)}")
    return lines


def nested_set(d, key, value):
    parts = key.split(".")
    for p in parts[:-1]:
        d = d.setdefault(p, {})
    d[parts[-1]] = value


SUMMARY_KEYS = {  # possible scorer keys -> top-level name
    "mAP": "map_50_95", "map": "map_50_95", "mAP@[.5:.95]": "map_50_95", "map_50_95": "map_50_95",
    "mAP@0.5": "map_50", "mAP50": "map_50", "map_50": "map_50", "AP50": "map_50",
    # keys actually written by ../E-B2-02/eval_coco.py (checked 2026-12-10)
    "coco-map": "map_50_95", "coco-map-50": "map_50",
}


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("config", "metrics"):
        sys.exit(__doc__)
    mode, out, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if mode == "config":
        d = {}
        for kv in rest:
            k, v = kv.split("=", 1)
            nested_set(d, k, parse_value(v))
        with open(out, "w") as f:
            f.write("\n".join(write_yaml(d)) + "\n")
        return

    d = {"scores": {}}
    i = 0
    while i < len(rest):
        flag, kv = rest[i], rest[i + 1]
        i += 2
        k, v = kv.split("=", 1)
        if flag == "--score":
            try:
                with open(v) as f:
                    s = json.load(f)
            except (OSError, ValueError) as e:
                d["scores"][k] = {"status": "missing", "file": v, "error": str(e)}
                continue
            d["scores"][k] = s
            if isinstance(s, dict):
                for sk, name in SUMMARY_KEYS.items():
                    if sk in s and isinstance(s[sk], (int, float)):
                        d.setdefault(k, {})[name] = s[sk]
        elif flag == "--set":
            nested_set(d, k, parse_value(v))
        else:
            sys.exit(f"unknown flag {flag}")
    with open(out, "w") as f:
        json.dump(d, f, indent=1)


if __name__ == "__main__":
    main()
