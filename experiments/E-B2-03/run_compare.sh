#!/usr/bin/env bash
# E-B2-03 (DocLayNet + M6Doc part): six detectors, one scorer, released input sizes.
#   GPUS="2 3" bash run_compare.sh
# DocLayNet test: the existing test predictions of E-B2-02 / E-B2-04 (same settings, same DGX) are rescored;
# no new inference is needed there. M6Doc test (2,724 pages): new inference on GPUS, then scoring.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
read -r -a G <<< "${GPUS:-2 3}"
DAY="${DAY:-$(date +%Y%m%d)}"
RUN="$KB_ROOT/runs/$DAY-experimenter-detectors-same-protocol"; mkdir -p "$RUN"
DLN_GT="$DL/doclaynet-test-gt/doclaynet/raw/COCO/test.json"
M6="$(dirname "$(find "$DL/ds-m6doc-test" -name instances_test2017.json -not -path '*__MACOSX*' | head -1)")"
M6RAW="$M6/instances_test2017.json"; M6IMG="$M6/test2017"; M6GT="$WORK/m6doc_test_present.json"
MAP="$HERE/m6doc_to_doclaynet.json"
[ -f "$DLN_GT" ] && [ -f "$M6RAW" ] && [ -d "$M6IMG" ] || die "data missing (DocLayNet test.json or M6Doc test)"
SPY="$ENVS/E-B2-02-scorer/bin/python"
# M6Doc test json lists 2,724 images but the release zip has 2,723 files: score only images that exist.
[ -f "$M6GT" ] || "$SPY" "$HERE/views.py" present --gt "$M6RAW" --images "$M6IMG" --out "$M6GT"

# M6Doc image list with DocLayNet category names: what the predictors read (they map classes by name).
M6IN="$WORK/m6doc_gt_dln_ignore.json"
[ -f "$M6IN" ] || "$SPY" "$HERE/views.py" gt-mapped --gt "$M6GT" --map "$MAP" --dln-cats "$DLN_GT" --out "$M6IN" --unmapped ignore

A="docling-heron yolo-doclaynet ours-doclayout-yolo-15ep"; B="aryn-deformable-detr doclayout-yolo ours-rtdetrv2-r50-12ep"
if [ "${#G[@]}" -ge 2 ]; then
  bash "$HERE/predict.sh" m6doc "$M6IN" "$M6IMG" "${G[0]}" "$A" & P1=$!
  bash "$HERE/predict.sh" m6doc "$M6IN" "$M6IMG" "${G[1]}" "$B" & P2=$!
  wait $P1; wait $P2
else
  bash "$HERE/predict.sh" m6doc "$M6IN" "$M6IMG" "${G[0]}" "$A $B"
fi

# D4LA part (batch 2): set D4LA=1 once $WORK/preds/d4la/<method>/pred.json exist (run_d4la.sh).
EXTRA_FOREIGN=()
[ "${D4LA:-0}" = 1 ] && EXTRA_FOREIGN=(--foreign "d4la=$WORK/d4la_test_present.json:$HERE/d4la_to_doclaynet.json")
PRED_ARGS=""
for m in $METHODS_ALL; do p="$(doclaynet_pred "$m")"; [ -f "$p" ] || die "DocLayNet prediction for $m missing ($p)"; PRED_ARGS+="$m=$p,"; done
python3 "$HERE/score_all.py" --work "$WORK" --run "$RUN" --scorer-python "$SPY" --eval-coco "$B202/eval_coco.py" \
  --views "$HERE/views.py" --doclaynet-gt "$DLN_GT" --doclaynet-preds "${PRED_ARGS%,}" --foreign "m6doc=$M6GT:$MAP" "${EXTRA_FOREIGN[@]}"

{ for m in $METHODS_ALL; do echo "## m6doc $m"; cat "$WORK/preds/m6doc/$m/command.txt"; echo "## doclaynet $m (existing predictions)"; doclaynet_pred "$m"; done
  echo "## scoring"; echo "python3 $HERE/score_all.py --work $WORK --run $RUN ..."; } > "$RUN/command.txt"
{ echo "## date"; date -Is; echo "## host"; hostname; nvidia-smi | sed -n 1,12p
  echo "## kb commit"; git -C "$KB_ROOT" rev-parse HEAD
  echo "## shared detector venv"; "$PY" -m pip freeze | grep -iE "^(torch|torchvision|transformers|ultralytics|doclayout|timm|numpy|pycocotools)=="; } > "$RUN/env.txt" 2>&1
cp "$MAP" "$RUN/m6doc_to_doclaynet.json"; [ "${D4LA:-0}" = 1 ] && cp "$HERE/d4la_to_doclaynet.json" "$RUN/"
echo "E-B2-03 done: $RUN"
