# Shared settings for E-B5-01 (and read by E-B5-02); sourced by setup.sh and run.sh.
# Paths come only from KB_ROOT and DATA_ROOT. Sources for every value: README.md.
EXPERIMENT_ID="E-B5-01"
ENV="$DATA_ROOT/_envs/e-b5-01"
BASE_ENV="${BASE_ENV:-$DATA_ROOT/_envs/e-b2-04-doclayout-yolo}"   # torch 2.4.1+cu121 reused via a .pth file

TATR_SRC="$DATA_ROOT/_src/table-transformer"
TATR_COMMIT="16d124f616109746b7785f03085100f1f6247575"   # microsoft/table-transformer main (repo archived)

W_DIR="$DATA_ROOT/_weights/tatr"
W_DET="$W_DIR/pubtables1m_detection_detr_r18.pth"
W_STR="$W_DIR/pubtables1m_structure_detr_r18.pth"
REV_V10="ecadece25c0addadaa68b50cfff4a87b98b4c602"      # huggingface.co/bsmock/tatr-pubtables1m-v1.0
SHA_DET="531980d15dc9dbe08a286c454e937aeb44e9d2cfec0abedc8bc64b5344e4d208"
SHA_STR="8df69515aa7a05ffde803be8066bedcc175f48bde3b91b6e98f5c91311ba39d5"
export TORCH_HOME="$DATA_ROOT/_weights/torch"           # ImageNet ResNet-18 that detr/models/backbone.py fetches

PT_RAW="$DATA_ROOT/pubtables-1m/raw"
DET_ROOT="$PT_RAW/PubTables-1M-Detection"                # images/ test/ test_filelist.txt
STR_ROOT="$PT_RAW/PubTables-1M-Structure"                # images/ test/ words/ test_filelist.txt
PRED_ROOT="$DATA_ROOT/_preds/E-B5-01"

export PIP_NO_CACHE_DIR=1 HF_HOME="$DATA_ROOT/_hf_home" TMPDIR="$DATA_ROOT/_tmp"
