#!/usr/bin/env bash
# E-B7-04 U-Net jobs, several GPUs: each lane walks the same 15-job list (run.sh order) and
# takes a job only if it can atomically create its claim directory (mkdir), so no job runs
# twice. Results go to a per-lane file <summary>/jobs_unet_gpu<G>.tsv (no shared writes).
set -euo pipefail
: "${KB_ROOT:?}" "${DATA_ROOT:?}" "${GPU:?}"
HERE="$KB_ROOT/experiments/E-B7-04"
WF="$DATA_ROOT/_weights/smp-resnet34-imagenet/model.safetensors"
echo "6549ccd46a2d20a0a74fca866cfc5c6f9b3672d468b0a92aa94a58545a61103e  $WF" | sha256sum -c - || exit 1
export SMOKE=0 OVERWRITE=1 RUN_DATE=20261129 UNET_STEPS=3000 UNET_INIT=auto CPU_JOBS="${CPU_JOBS:-4}"
SUM_DIR="$KB_ROOT/runs/20261129-experimenter-e-b7-04-summary"
CLAIMS="$DATA_ROOT/diva-hisdb/work/unet_claims"
mkdir -p "$CLAIMS"
JL="$SUM_DIR/jobs_unet_gpu${GPU}.tsv"
[ -f "$JL" ] || printf 'lane\tgpu\tjob\tstatus\tseconds\n' > "$JL"
for ms in CB55 CSG18 CSG863; do
  for n in 3 10 all; do
    if [ "$n" = 3 ]; then seeds="0 1 2"; else seeds="0"; fi
    for s in $seeds; do
      mkdir "$CLAIMS/${ms}_${n}_${s}" 2>/dev/null || continue
      echo "gpu$GPU $(date -Is)" > "$CLAIMS/${ms}_${n}_${s}/by"
      used=$(nvidia-smi -i "$GPU" --query-gpu=memory.used --format=csv,noheader,nounits)
      if [ "$used" -gt 500 ]; then echo "[unet lane $GPU] GPU busy ($used MiB); releasing ${ms}_${n}_${s} and stopping"; rm -rf "$CLAIMS/${ms}_${n}_${s}"; exit 4; fi
      j="unet $ms $n $s"; t0=$(date +%s)
      if CUDA_VISIBLE_DEVICES="$GPU" bash "$HERE/run_one.sh" unet "$ms" "$n" "$s" > "$SUM_DIR/lane_unet_${ms}_${n}_${s}.log" 2>&1; then st=ok; else st=FAILED; fi
      printf 'u%s\t%s\t%s\t%s\t%s\n' "$GPU" "$GPU" "$j" "$st" "$(( $(date +%s) - t0 ))" >> "$JL"
      echo "[unet lane $GPU] $j -> $st ($(( $(date +%s) - t0 )) s)"
    done
  done
done
echo "[unet lane $GPU] done"
