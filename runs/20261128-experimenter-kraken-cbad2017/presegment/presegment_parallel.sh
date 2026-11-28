#!/usr/bin/env bash
# Parallel pre-segmentation for E-B3-02 across several GPUs.
# Uses the exact kraken call of experiments/E-B3-02/run.sh
#   kraken -I "<chunk>/*.[jJ][pP][gG]" -o .json -n --device cuda:0 segment -bl
# and writes into the same prediction folders ($WORK/<track>/pred), so run.sh afterwards
# skips every page that already has a prediction and only converts, scores and writes the run folder.
# Usage: presegment_parallel.sh <gpu> <shard-file>   (shard file: lines "<track>\t<key>")
set -euo pipefail
GPU="$1"; SHARD="$2"; CHUNK="${CHUNK:-100}"
: "${DATA_ROOT:?}"
source "$DATA_ROOT/_envs/kraken/bin/activate"
KVER="$(python -c 'import importlib.metadata as m; print(m.version("kraken"))')"
WORK="$DATA_ROOT/cbad-2017/work/kraken-$KVER"
export CUDA_VISIBLE_DEVICES="$GPU"
log() { printf '[preseg gpu%s %(%H:%M:%S)T] %s\n' "$GPU" -1 "$*"; }

for track in simple complex; do
  mapfile -t KEYS < <(awk -F'\t' -v t="$track" '$1==t {print $2}' "$SHARD")
  [ "${#KEYS[@]}" -gt 0 ] || continue
  TW="$WORK/$track"; PRED="$TW/pred"; mkdir -p "$PRED"
  pending=(); for k in "${KEYS[@]}"; do [ -s "$PRED/$k.json" ] || pending+=("$k"); done
  log "track $track: ${#KEYS[@]} keys, ${#pending[@]} to segment"
  t0=$(date +%s); i=0
  while [ "$i" -lt "${#pending[@]}" ]; do
    CH="$TW/chunk_gpu$GPU"; rm -rf "$CH"; mkdir -p "$CH"
    for k in "${pending[@]:$i:$CHUNK}"; do
      src=$(find "$TW/img" -maxdepth 1 -name "$k.*" | sed -n 1p)
      ln -s "$(readlink -f "$src")" "$CH/$(basename "$src")"
    done
    kraken -I "$CH/*.[jJ][pP][gG]" -o .json -n --device cuda:0 segment -bl \
      || log "kraken batch exited non-zero; run.sh will retry missing pages one by one"
    for out in "$CH"/*.json; do [ -s "$out" ] && mv "$out" "$PRED/"; done
    rm -rf "$CH"
    i=$((i + CHUNK))
    log "track $track: $(( i < ${#pending[@]} ? i : ${#pending[@]} ))/${#pending[@]} done"
  done
  log "track $track: $(( $(date +%s) - t0 )) s for ${#pending[@]} pages"
done
log "finished"
