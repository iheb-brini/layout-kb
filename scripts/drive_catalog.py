#!/usr/bin/env python3
"""Google Drive catalogue for layout-kb: what is stored on Drive, where, and how to get it back.

The Drive folder (rclone remote `gdrive:` with --drive-root-folder-id, see DRIVE_ROOT below) is organised as

    datasets/<dataset>/      archives of downloaded/prepared datasets
    models/                  model weights (released checkpoints and our own fine-tuned ones)
    experiments/<E-ID>/      per-experiment outputs: predictions, scores, run work folders, logs
    _infra/                  source snapshots, environment locks, smoke/aborted runs, old top-level logs
    _ledgers/                upload/compress ledgers and checksum files
    _catalog/                CATALOG.md, catalog.csv and per-archive file listings (contents/*.txt.gz)
    _review/                 (when needed) duplicates or empty archives waiting for the owner's keep/delete decision

The hand-written source of truth is resources/drive_catalog.yaml (one entry per thing you may want back: a dataset,
a model, an experiment's outputs). This script joins it with the live Drive listing and the archive listings.

Commands (run from the repository root; needs rclone with the `gdrive` remote, python 3.9+ and PyYAML):
    python scripts/drive_catalog.py inventory            # list Drive -> resources/drive_inventory.csv
    python scripts/drive_catalog.py build                # -> resources/drive_catalog.csv + docs/DRIVE_CATALOG.md
    python scripts/drive_catalog.py check                # Drive files no entry covers, entries whose files are missing
    python scripts/drive_catalog.py reorganize [--apply] # move Drive files to the folders the yaml names (server-side)
    python scripts/drive_catalog.py list-archives        # make file listings for archives that have none (new uploads)
    python scripts/drive_catalog.py pull-listings        # on another machine: fetch the listings from Drive _catalog/
    python scripts/drive_catalog.py publish              # upload catalog + listings to Drive _catalog/
    python scripts/drive_catalog.py list [kind|text]     # quick search in the terminal
    python scripts/drive_catalog.py get ID [--dest DIR] [--dry-run]   # download + extract one entry (md5 checked)
"""
import argparse, csv, fnmatch, gzip, hashlib, json, os, shlex, subprocess, sys, tempfile
from pathlib import Path

DRIVE_ROOT = "1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO"
RC = ["rclone", "--drive-root-folder-id", DRIVE_ROOT, "--tpslimit", "2"]
REPO = Path(__file__).resolve().parent.parent
YAML = REPO / "resources/drive_catalog.yaml"
INV = REPO / "resources/drive_inventory.csv"
OUT_CSV = REPO / "resources/drive_catalog.csv"
OUT_MD = REPO / "docs/DRIVE_CATALOG.md"
OUT_JSON = REPO / "progress/drive-catalog/catalog.json"   # what the catalogue page (progress/drive-catalog/index.html) reads
DATA_ROOT = Path(os.environ.get("DATA_ROOT", "/home/ihebri/data/layout-kb"))
CONTENTS = DATA_ROOT / "_archives/contents"   # <drive path with / -> __>.txt, made by list-archives
KINDS = ["dataset", "model", "experiment", "infra", "ledger", "review"]


def rclone(*args, capture=True):
    r = subprocess.run(RC + list(args), capture_output=capture, text=True)
    if r.returncode:
        sys.exit(f"rclone {' '.join(args)} failed: {r.stderr.strip()[:500]}")
    return r.stdout


def load_yaml():
    import yaml
    cat = yaml.safe_load(YAML.read_text())
    REVERSE_MOVES.update({new: old for old, new in (cat.get("moves") or {}).items()})
    return cat


def read_inventory():
    if not INV.exists():
        sys.exit("no resources/drive_inventory.csv; run `inventory` first")
    with open(INV, newline="") as f:
        return {r["path"]: r for r in csv.DictReader(f)}


def human(n):
    n = float(n)
    for u in ["B", "KB", "MB", "GB", "TB"]:
        if n < 1000 or u == "TB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1000


# ------------------------------------------------------------------------------------------------ inventory
def cmd_inventory(_):
    items = json.loads(rclone("lsjson", "-R", "--files-only", "--hash", "gdrive:"))
    rows = [{"path": i["Path"], "bytes": i["Size"], "md5": (i.get("Hashes") or {}).get("MD5", ""),
             "drive_id": i.get("ID", ""), "modified": i.get("ModTime", "")[:19]} for i in items]
    rows.sort(key=lambda r: r["path"])
    with open(INV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["path", "bytes", "md5", "drive_id", "modified"])
        w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} files, {human(sum(int(r['bytes']) for r in rows))} -> {INV.relative_to(REPO)}")


# ------------------------------------------------------------------------------------------------ helpers
def entry_files(e):
    """Drive paths (target layout) of an entry, in order."""
    return list(e.get("files", []))


REVERSE_MOVES = {}   # target path -> current path, filled by load_yaml (listings may still use pre-move names)


def contents_file(path):
    f = CONTENTS / (path.replace("/", "__") + ".txt")
    if not f.exists():
        for tgt, old in REVERSE_MOVES.items():
            if path in (tgt, tgt.split(".part-")[0] + ".parts"):
                o = old if path == tgt else old.split(".part-")[0] + ".parts"
                g = CONTENTS / (o.replace("/", "__") + ".txt")
                if g.exists():
                    return g
    return f


def file_target_map(cat):
    """current Drive path -> target Drive path, from every entry's `files` + `moved_from`."""
    m = {}
    for e in cat["entries"]:
        for t in entry_files(e):
            m[t] = t
        for old, new in (e.get("moved_from") or {}).items():
            m[old] = new
    for old, new in (cat.get("moves") or {}).items():
        m[old] = new
    return m


def resolve(path, inv, moves):
    """Find a target path in the inventory, also under its pre-move name."""
    if path in inv:
        return inv[path]
    for old, new in moves.items():
        if new == path and old in inv:
            return inv[old]
    return None


def drive_url(row):
    return f"https://drive.google.com/file/d/{row['drive_id']}/view" if row and row.get("drive_id") else ""


# ------------------------------------------------------------------------------------------------ build
def cmd_build(_):
    cat, inv = load_yaml(), read_inventory()
    moves = file_target_map(cat)
    rows, missing = [], []
    for e in cat["entries"]:
        files = entry_files(e)
        found = [resolve(p, inv, moves) for p in files]
        miss = [p for p, r in zip(files, found) if r is None]
        missing += [(e["id"], p) for p in miss]
        size = sum(int(r["bytes"]) for r in found if r)
        rows.append({
            "id": e["id"], "kind": e["kind"], "title": e["title"],
            "experiments": " ".join(e.get("experiments", [])), "block": " ".join(e.get("blocks", [])),
            "status": e.get("status", "current"),
            "size_bytes": e.get("size_bytes", size), "size": human(e.get("size_bytes", size)),
            "unpacked": e.get("unpacked", ""), "format": e.get("format", guess_format(files)),
            "files": " ".join(files), "members": " ".join(e.get("members", [])),
            "drive_url": drive_url(found[0]) if found and found[0] else "",
            "md5": " ".join(r["md5"] for r in found if r) if len(files) <= 2 else f"{len(files)} parts, see inventory",
            "licence": e.get("licence", ""), "source": e.get("source", ""), "card": e.get("card", ""),
            "result_rows": e.get("result_rows", ""), "notes": " ".join(str(e.get("notes", "")).split()),
            "get": f"python scripts/drive_catalog.py get {e['id']}",
        })
    for r, e in zip(rows, cat["entries"]):
        sm = summarize(e)
        r["n_files"] = "" if sm["n_files"] is None else sm["n_files"]
        r["unpacked_bytes"] = "" if sm["bytes_unpacked"] is None else sm["bytes_unpacked"]
        # what a restore transfers: zip members by range reads, everything else the whole archive(s)
        r["download_bytes"] = r["size_bytes"]
        if e.get("members") and sm["bytes_unpacked"] is not None:
            if r["format"] == "zip":
                r["download_bytes"] = sm["bytes_unpacked"]
            r["size_bytes"] = sm["bytes_unpacked"]; r["size"] = human(sm["bytes_unpacked"])
        r["download"] = human(r["download_bytes"])
        r["_top"] = sm["top"]; r["_more"] = sm.get("more", 0)
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=[k for k in rows[0] if not k.startswith("_")], extrasaction="ignore")
        w.writeheader(); w.writerows(rows)
    import datetime
    OUT_JSON.write_text(json.dumps({"generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "drive_folder": f"https://drive.google.com/drive/folders/{DRIVE_ROOT}",
        "n_drive_files": len(inv), "drive_bytes": sum(int(x["bytes"]) for x in inv.values()),
        "entries": [{k.lstrip("_"): v for k, v in r.items()} for r in rows]}, indent=1))
    write_md(cat, rows, inv)
    print(f"{len(rows)} entries -> {OUT_CSV.relative_to(REPO)}, {OUT_MD.relative_to(REPO)}")
    for i, p in missing:
        print(f"  MISSING on Drive: {i}: {p}")


def read_listing(path):
    """(size, member path) for every file entry of an archive listing; None if no listing yet."""
    f = contents_file(path)
    if not f.exists():
        return None
    out = []
    for line in f.read_text(errors="replace").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if "\t" in line:                       # zip / local listing: size<TAB>path[<TAB>offset<TAB>csize<TAB>method<TAB>crc]
            size, name = line.split("\t")[:2]
            if name.endswith("/"):
                continue
            out.append((int(size), name))
        else:                                   # tar -tv: perms owner size date time path [-> target]
            parts = line.split(None, 5)
            if len(parts) < 6 or parts[0].startswith("d"):
                continue
            name = parts[5].split(" -> ")[0]
            out.append((int(parts[2]) if parts[2].isdigit() else 0, name))
    return out


def summarize(e, depth=2, top=8):
    members = e.get("members", [])
    rows, listed, seen = [], False, set()
    for p in entry_files(e):
        if ".part-" in p:
            p = p.split(".part-")[0] + ".parts"
        if p in seen:
            continue
        seen.add(p)
        r = read_listing(p)
        if r is None:
            continue
        listed = True
        rows += [x for x in r if not members or any(fnmatch.fnmatch(x[1], m) or x[1].startswith(m.rstrip("*")) for m in members)]
    if not listed:
        return {"n_files": None, "bytes_unpacked": None, "top": []}
    agg = {}
    for size, name in rows:
        k = "/".join(name.strip("./").split("/")[:depth])
        n, b = agg.get(k, (0, 0)); agg[k] = (n + 1, b + size)
    topl = sorted(agg.items(), key=lambda kv: -kv[1][1])[:top]
    return {"n_files": len(rows), "bytes_unpacked": sum(s for s, _ in rows),
            "top": [{"path": k, "files": n, "bytes": b} for k, (n, b) in topl], "more": max(0, len(agg) - top)}


def guess_format(files):
    if any(".part-" in f for f in files):
        return "tar.zst split parts"
    f = files[0] if files else ""
    for ext in [".tar.zst", ".zip", ".txt", ".tsv", ".lock"]:
        if f.endswith(ext):
            return ext.lstrip(".")
    return "file"


def write_md(cat, rows, inv):
    total = sum(int(r["bytes"]) for r in inv.values())
    L = ["# layout-kb Google Drive catalogue", "",
         "Generated by `scripts/drive_catalog.py build` from `resources/drive_catalog.yaml` and the live Drive listing; "
         "do not edit by hand. Get any entry back with `python scripts/drive_catalog.py get <id>` "
         "(downloads, checks the MD5 and unpacks under `$DATA_ROOT`).", "",
         f"Drive folder: https://drive.google.com/drive/folders/{DRIVE_ROOT} · {len(inv)} files · {human(total)}", ""]
    titles = {"dataset": "Datasets", "model": "Models", "experiment": "Experiment outputs",
              "infra": "Infrastructure (sources, environments, scratch runs)", "ledger": "Ledgers and checksums",
              "review": "Waiting for your decision (duplicates, empty archives)"}
    for k in KINDS:
        rs = [r for r in rows if r["kind"] == k]
        if not rs:
            continue
        L += [f"## {titles[k]}", "", "| id | what | experiments | size | download | licence | notes |", "|---|---|---|---|---|---|---|"]
        for r in rs:
            what = f"[{r['title']}]({r['drive_url']})" if r["drive_url"] else r["title"]
            if r["status"] != "current":
                what += f" **({r['status']})**"
            L.append(f"| `{r['id']}` | {what} | {r['experiments']} | {r['size']} | {r['download']} | {r['licence']} | {r['notes']} |")
        L.append("")
    OUT_MD.write_text("\n".join(L) + "\n")


# ------------------------------------------------------------------------------------------------ check
def cmd_check(_):
    cat, inv = load_yaml(), read_inventory()
    moves = file_target_map(cat)
    covered = set()
    for e in cat["entries"]:
        for p in entry_files(e):
            covered.add(p)
    covered |= set(moves)
    own = {p for p in inv if p.startswith("_catalog/")}
    loose = sorted(p for p in inv if p not in covered and p not in own)
    bad = 0
    for p in loose:
        print(f"NOT CATALOGUED: {p} ({human(inv[p]['bytes'])})"); bad += 1
    for e in cat["entries"]:
        for p in entry_files(e):
            if not resolve(p, inv, moves):
                print(f"MISSING: {e['id']}: {p}"); bad += 1
    print("ok" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


# ------------------------------------------------------------------------------------------------ reorganize
def cmd_reorganize(a):
    cat, inv = load_yaml(), read_inventory()
    plan = [(old, new) for old, new in file_target_map(cat).items() if old != new and old in inv and new not in inv]
    for old, new in plan:
        print(f"{'MOVE' if a.apply else 'would move'}: {old} -> {new}")
        if a.apply:
            rclone("moveto", f"gdrive:{old}", f"gdrive:{new}")
            rename_listing(old, new)
    if a.apply and plan:
        cmd_inventory(a)
    print(f"{len(plan)} move(s){'' if a.apply else ' planned; add --apply to do them'}")


def rename_listing(old, new):
    """Keep the archive listing keyed by the file's new Drive path (split parts share one .parts listing)."""
    if ".part-" in old:
        old, new = old.split(".part-")[0] + ".parts", new.split(".part-")[0] + ".parts"
    src, dst = CONTENTS / (old.replace("/", "__") + ".txt"), CONTENTS / (new.replace("/", "__") + ".txt")
    if src.exists() and not dst.exists():
        src.rename(dst)


# ------------------------------------------------------------------------------------------------ listings
def zip_listing_lines(path, total):
    """Central directory of a zip on Drive by range reads: size, name, local header offset, csize, method, crc."""
    import struct
    def rng(off, n):
        return subprocess.run(RC + ["cat", "--offset", str(off), "--count", str(n), f"gdrive:{path}"],
                              capture_output=True, check=True).stdout
    tail = rng(max(0, total - (1 << 17)), min(total, 1 << 17))
    i = tail.rfind(b"PK\x05\x06")
    n_ent, cd_size, cd_off = struct.unpack("<10xHII", tail[i:i + 20])
    j = tail.rfind(b"PK\x06\x07")
    if j >= 0:
        n_ent, cd_size, cd_off = struct.unpack("<32xQQQ", rng(struct.unpack("<Q", tail[j + 8:j + 16])[0], 56))
    cd, p, out = rng(cd_off, cd_size), 0, []
    while p < len(cd) and cd[p:p + 4] == b"PK\x01\x02":
        method = struct.unpack("<H", cd[p + 10:p + 12])[0]
        crc, csize, usize = struct.unpack("<III", cd[p + 16:p + 28])
        nl, el, cl = struct.unpack("<HHH", cd[p + 28:p + 34]); (lho,) = struct.unpack("<I", cd[p + 42:p + 46])
        name = cd[p + 46:p + 46 + nl].decode("utf-8", "replace"); extra = cd[p + 46 + nl:p + 46 + nl + el]; q = 0
        while q + 4 <= len(extra):
            hid, hl = struct.unpack("<HH", extra[q:q + 4])
            if hid == 1:
                v, k = extra[q + 4:q + 4 + hl], 0
                if usize == 0xFFFFFFFF: usize = struct.unpack("<Q", v[k:k + 8])[0]; k += 8
                if csize == 0xFFFFFFFF: csize = struct.unpack("<Q", v[k:k + 8])[0]; k += 8
                if lho == 0xFFFFFFFF: lho = struct.unpack("<Q", v[k:k + 8])[0]
                break
            q += 4 + hl
        out.append(f"{usize}\t{name}\t{lho}\t{csize}\t{method}\t{crc:08x}")
        p += 46 + nl + el + cl
    return out


def cmd_list_archives(a):
    """Make listings for archives on Drive that have none (tar.zst: streamed once; zip: central directory only)."""
    inv = read_inventory(); CONTENTS.mkdir(parents=True, exist_ok=True)
    todo = [r for r in inv.values() if r["path"].endswith((".tar.zst", ".zip")) and int(r["bytes"]) > 200
            and (a.redo or not (CONTENTS / (r["path"].replace("/", "__") + ".txt")).exists())]
    for r in sorted(todo, key=lambda r: int(r["bytes"])):
        out = CONTENTS / (r["path"].replace("/", "__") + ".txt"); tmp = out.with_suffix(".txt.part")
        print(f"listing {r['path']} ({human(r['bytes'])})", flush=True)
        if r["path"].endswith(".zip"):
            tmp.write_text("\n".join(zip_listing_lines(r["path"], int(r["bytes"]))) + "\n")
        else:
            cmd = f"{' '.join(map(shlex.quote, RC))} cat {shlex.quote('gdrive:' + r['path'])} | zstd -dc | tar -tvf - > {shlex.quote(str(tmp))}"
            subprocess.run(["bash", "-o", "pipefail", "-c", cmd], check=True)
        tmp.rename(out)
    print(f"{len(todo)} listing(s) made in {CONTENTS}" + ("" if todo else " (all archives already listed)"))


def cmd_pull_listings(_):
    """Fetch the archive listings published on Drive (_catalog/contents/*.txt.gz) into DATA_ROOT/_archives/contents."""
    CONTENTS.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        rclone("copy", "gdrive:_catalog/contents", t)
        n = 0
        for f in Path(t).glob("*.txt.gz"):
            (CONTENTS / f.name[:-3]).write_bytes(gzip.decompress(f.read_bytes())); n += 1
    print(f"{n} listing(s) -> {CONTENTS}")


# ------------------------------------------------------------------------------------------------ publish
def cmd_publish(_):
    with tempfile.TemporaryDirectory() as t:
        t = Path(t); (t / "contents").mkdir()
        for src in [OUT_CSV, OUT_MD, OUT_JSON, INV, YAML]:
            (t / src.name).write_bytes(src.read_bytes())
        n = 0
        for f in sorted(CONTENTS.glob("*.txt")):
            with open(f, "rb") as i, open(t / "contents" / (f.name + ".gz"), "wb") as raw, \
                    gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as o:   # deterministic: unchanged = same md5
                o.write(i.read()); n += 1
        (t / "README.txt").write_text(
            "Catalogue of this Drive folder. DRIVE_CATALOG.md is the readable index, drive_catalog.csv the same as a table,\n"
            "contents/ holds the file list of every archive (gzip). Source: layout-kb repository, scripts/drive_catalog.py.\n")
        rclone("copy", "--checksum", str(t), "gdrive:_catalog")   # only files whose md5 changed are sent
    print(f"published catalog + {n} listings to gdrive:_catalog/")


# ------------------------------------------------------------------------------------------------ list
def cmd_list(a):
    if not OUT_CSV.exists():
        sys.exit("run `build` first")
    q = (a.query or "").lower()
    with open(OUT_CSV, newline="") as f:
        for r in csv.DictReader(f):
            hay = " ".join(r.values()).lower()
            if q in KINDS and r["kind"] != q or q not in KINDS and q and q not in hay:
                continue
            print(f"{r['id']:<42} {r['kind']:<10} {r['size']:>9}  {r['title'][:90]}")


# ------------------------------------------------------------------------------------------------ get
def cmd_get(a):
    cat, inv = load_yaml(), read_inventory()
    moves = file_target_map(cat)
    e = next((x for x in cat["entries"] if x["id"] == a.id), None)
    if not e:
        sys.exit(f"no entry {a.id}; try: python scripts/drive_catalog.py list")
    dest = Path(a.dest or e.get("restore_to") or DATA_ROOT).expanduser()
    files = entry_files(e)
    rows = [resolve(p, inv, moves) for p in files]
    if any(r is None for r in rows):
        sys.exit(f"{a.id}: some files are not on Drive (run inventory/check)")
    paths = [r["path"] for r in rows]
    members = e.get("members", [])
    fmt = e.get("format", guess_format(files))
    print(f"{a.id}: {e['title']}\n  {len(paths)} file(s), {human(sum(int(r['bytes']) for r in rows))} -> {dest}"
          + (f"\n  only: {' '.join(members)}" if members else ""))
    if fmt.startswith("tar.zst"):
        # split parts form one stream; separate archives are unpacked one by one; .sha256/.md5 sidecars are skipped
        arch = [(p, r) for p, r in zip(paths, rows) if p.endswith(".tar.zst") or ".tar.zst.part-" in p]
        groups = [arch] if any(".part-" in p for p, _ in arch) else [[x] for x in arch]
        for g in groups:
            sel = ""
            if members:   # exact member names from the archive listing; skip archives that hold none of them
                key = g[0][0].split(".part-")[0] + ".parts" if len(g) > 1 else g[0][0]
                lst = read_listing(key)
                if lst is None:
                    sys.exit(f"no listing for {key}; cannot select members")
                names = [n for _, n in lst if any(fnmatch.fnmatch(n, m) or n.startswith(m.rstrip("*")) for m in members)]
                if not names:
                    print(f"  skip {key}: none of the members are in it"); continue
                print(f"  {len(names)} member(s) from {key}")
                lf = dest / f".{a.id}.members"
                if not a.dry_run:
                    dest.mkdir(parents=True, exist_ok=True); lf.write_text("\n".join(names) + "\n")
                sel = f" -T {shlex.quote(str(lf))}"
            cats = " ; ".join(f"{' '.join(map(shlex.quote, RC))} cat {shlex.quote('gdrive:' + p)}" for p, _ in g)
            md5f = dest / f".{a.id}.stream.md5"
            cmd = (f"set -o pipefail; mkdir -p {shlex.quote(str(dest))}; ( {cats} ) | tee >(md5sum > {shlex.quote(str(md5f))}) "
                   f"| zstd -dc | tar -xf - -C {shlex.quote(str(dest))}{sel}")
            print("  $ " + cmd)
            if a.dry_run:
                continue
            subprocess.run(["bash", "-c", cmd], check=True)
            subprocess.run(["sleep", "2"])
            got = md5f.read_text().split()[0]; md5f.unlink()
            (dest / f".{a.id}.members").unlink(missing_ok=True)
            want = e.get("stream_md5") if len(g) > 1 else g[0][1]["md5"]
            print(f"  stream md5 {got} " + ("OK" if got == want else f"(expected {want or 'unknown'})"))
            if want and got != want:
                sys.exit(1)
    elif fmt == "zip" and members:
        fetch_zip_members(paths[0], members, dest, a.dry_run)
    elif fmt == "zip":
        tmp = dest / f".{a.id}.zip"
        print(f"  $ rclone copyto gdrive:{paths[0]} {tmp} && unzip -q -o {tmp} {' '.join(members)} -d {dest}")
        if a.dry_run:
            return
        dest.mkdir(parents=True, exist_ok=True)
        rclone("copyto", f"gdrive:{paths[0]}", str(tmp))
        h = hashlib.md5()
        with open(tmp, "rb") as f:
            for b in iter(lambda: f.read(1 << 24), b""):
                h.update(b)
        if h.hexdigest() != rows[0]["md5"]:
            sys.exit(f"md5 mismatch {h.hexdigest()} != {rows[0]['md5']} (kept {tmp})")
        subprocess.run(["unzip", "-q", "-o", str(tmp), *members, "-d", str(dest)], check=True)
        tmp.unlink()
    else:
        for p in paths:
            print(f"  $ rclone copy gdrive:{p} {dest}")
            if not a.dry_run:
                rclone("copy", f"gdrive:{p}", str(dest))
    print("  done")


def zip_index(path):
    """name -> (size, local header offset, compressed size, method, crc) from a zip listing made with offsets."""
    f = contents_file(path)
    if not f.exists():
        sys.exit(f"no listing for {path}; run the listing job (DATA_ROOT/_tmp/drivecat/list_all.sh)")
    idx = {}
    for line in f.read_text(errors="replace").splitlines():
        p = line.split("\t")
        if len(p) >= 6 and not p[1].endswith("/"):
            idx[p[1]] = (int(p[0]), int(p[2]), int(p[3]), int(p[4]), p[5])
    if not idx:
        sys.exit(f"listing for {path} has no offsets; re-list it")
    return idx


def fetch_zip_members(path, members, dest, dry_run):
    """Fetch selected members of a zip on Drive with range reads: no full download."""
    import struct, zlib
    idx = zip_index(path)
    names = [n for n in idx if any(fnmatch.fnmatch(n, m) or n.startswith(m.rstrip("*")) for m in members)]
    total = sum(idx[n][2] for n in names)
    print(f"  {len(names)} member(s), {human(total)} by range reads from gdrive:{path}")
    if dry_run:
        for n in names[:20]:
            print("   ", n)
        return
    for n in names:
        size, lho, csize, method, crc = idx[n]
        hdr = subprocess.run(RC + ["cat", "--offset", str(lho), "--count", "30", f"gdrive:{path}"], capture_output=True, check=True).stdout
        nlen, elen = struct.unpack("<HH", hdr[26:30])
        start = lho + 30 + nlen + elen
        raw = subprocess.run(RC + ["cat", "--offset", str(start), "--count", str(csize), f"gdrive:{path}"], capture_output=True, check=True).stdout
        data = raw if method == 0 else zlib.decompressobj(-15).decompress(raw)
        if f"{zlib.crc32(data) & 0xffffffff:08x}" != crc or len(data) != size:
            sys.exit(f"crc/size mismatch for {n}")
        out = dest / n
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        print(f"   ok {n} ({human(size)})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("inventory"); sp.add_parser("build"); sp.add_parser("check"); sp.add_parser("publish")
    sp.add_parser("pull-listings"); la = sp.add_parser("list-archives"); la.add_argument("--redo", action="store_true")
    r = sp.add_parser("reorganize"); r.add_argument("--apply", action="store_true")
    l = sp.add_parser("list"); l.add_argument("query", nargs="?")
    g = sp.add_parser("get"); g.add_argument("id"); g.add_argument("--dest"); g.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    sys.exit({"inventory": cmd_inventory, "build": cmd_build, "check": cmd_check, "publish": cmd_publish,
              "reorganize": cmd_reorganize, "list": cmd_list, "get": cmd_get,
              "list-archives": cmd_list_archives, "pull-listings": cmd_pull_listings}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
