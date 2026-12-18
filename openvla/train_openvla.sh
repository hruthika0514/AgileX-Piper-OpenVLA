#!/bin/bash

# ==========================================
# AgileX Piper - OpenVLA Fine-Tuning
# ==========================================

set -e

echo "Starting OpenVLA fine-tuning for Piper..."

# Project paths
OPENVLA_ROOT="/data2/student/Piper_sim/openvla"
DATA_ROOT="/data2/student/Piper_sim/piper_rlds_output"

RUN_ROOT="$OPENVLA_ROOT/runs"
ADAPTER_ROOT="$OPENVLA_ROOT/adapter-tmp"

cd "$OPENVLA_ROOT"

# Python environment
PYTHON="/home/student/miniconda3/envs/openvla/bin/python"

# GPU configuration
export CUDA_VISIBLE_DEVICES=0,1
export TOKENIZERS_PARALLELISM=false

# Fine-tuning
torchrun \
    --standalone \
    --nnodes=1 \
    --nproc-per-node=2 \
    vla-scripts/finetune.py \
    --vla_path "openvla/openvla-7b" \
    --data_root_dir "$DATA_ROOT" \
    --dataset_name "piper_dataset" \
    --run_root_dir "$RUN_ROOT" \
    --adapter_tmp_dir "$ADAPTER_ROOT" \
    --lora_rank 32 \
    --batch_size 1 \
    --grad_accumulation_steps 8 \
    --learning_rate 5e-4 \
    --max_steps 4620 \
    --save_steps 500 \
    --image_aug True \
    --use_lora True \
    --use_quantization False

echo "OpenVLA fine-tuning process completed."
