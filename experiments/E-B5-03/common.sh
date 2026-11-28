# Shared settings for E-B5-03; sourced by setup.sh and run.sh. Paths come only from KB_ROOT and DATA_ROOT.
# Sources for every value: README.md, "Sources".

EXPERIMENT_ID="E-B5-03"
ENV="$DATA_ROOT/_envs/tatr"

# Code (commit = head of the default branch, read with the GitHub API on 2026-11-28).
TATR_SRC="$DATA_ROOT/_src/table-transformer"
TATR_COMMIT="16d124f616109746b7785f03085100f1f6247575"     # microsoft/table-transformer main (repo archived)
GLOSAT_SRC="$DATA_ROOT/_src/glosat_table_dataset"
GLOSAT_COMMIT="5cb52d2abbdf09a3a2430c4c42fbec8e550627c5"   # stuartemiddleton/glosat_table_dataset main

# Weights (Hugging Face repos linked from the table-transformer README; revisions = repo sha from the HF API).
W_DIR="$DATA_ROOT/_weights/tatr"
REV_V10="ecadece25c0addadaa68b50cfff4a87b98b4c602"        # bsmock/tatr-pubtables1m-v1.0
REV_V11_ALL="30e6112ea20d72cc9fb8f443e34ca119d497cfe6"    # bsmock/TATR-v1.1-All
REV_V11_PUB="865c1f9c024e038952ee4c8156b82a606384b33d"    # bsmock/TATR-v1.1-Pub
REV_V11_FIN="07b1843f8a682335b63b513ac76a47a328b0aae3"    # bsmock/TATR-v1.1-Fin
W_DET="$W_DIR/pubtables1m_detection_detr_r18.pth"
str_weights() {
  case "$1" in
    v1.0) echo "$W_DIR/pubtables1m_structure_detr_r18.pth" ;;
    v1.1-all) echo "$W_DIR/TATR-v1.1-All-msft.pth" ;;
    v1.1-pub) echo "$W_DIR/TATR-v1.1-Pub-msft.pth" ;;
    v1.1-fin) echo "$W_DIR/TATR-v1.1-Fin-msft.pth" ;;
    *) echo "unknown-structure-model-$1" ;;
  esac
}
# Crop margin around the ground-truth table box for structure inference.
# v1.1: model cards say "trained to work best on tightly cropped table images (5 pixels or less)".
# v1.0: no stated value; 10 = src/inference.py objects_to_crops default padding (UNVERIFIED as the
# training-time margin). Fine-tuned models: 10 (inside the 10/30 px TightAnnotationCrop range of training).
str_pad() {
  case "$1" in v1.1-*) echo 5 ;; *) echo 10 ;; esac
}
export TORCH_HOME="$DATA_ROOT/_weights/torch"

GLOSAT_RAW="$DATA_ROOT/glosat/raw"
PREP="$DATA_ROOT/glosat/prepared"
EDGE_TOL="${EDGE_TOL:-15}"
EVAL_COCO="$KB_ROOT/experiments/E-B2-02/eval_coco.py"
CKPT_ROOT="$DATA_ROOT/_checkpoints/E-B5-03"
PRED_ROOT="$DATA_ROOT/_preds/E-B5-03"
