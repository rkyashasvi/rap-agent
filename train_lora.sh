#!/usr/bin/env bash
set -euo pipefail

MODEL=${1:-"meta-llama/Llama-2-7b"}
DATA=${2:-"data/lora_data.jsonl"}
OUTDIR=${3:-"outputs/lora_run"}
EPOCHS=${4:-1}
BATCH=${5:-4}

# Example using accelerate + train_lora.py
accelerate launch --num_processes 1 train_lora.py \  --model_name_or_path "$MODEL" \  --dataset_path "$DATA" \  --output_dir "$OUTDIR" \  --num_train_epochs "$EPOCHS" \  --per_device_train_batch_size "$BATCH"
