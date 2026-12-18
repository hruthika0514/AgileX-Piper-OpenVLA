```bash
#!/bin/bash

# ==========================================
# AgileX Piper - OpenVLA API Deployment
# ==========================================

set -e

echo "Starting OpenVLA API deployment..."

# Project directory on college GPU server
OPENVLA_ROOT="/data2/student/Piper_sim/openvla"

# Fine-tuned and merged model directory
MODEL_PATH="$OPENVLA_ROOT/runs/47a0ec7fc4ec123775a391911046cf33cf9ed83f+piper_dataset+b8+lr-0.0005+lora-r32+dropout-0.0--image_aug"

# Python environment
PYTHON="/home/student/miniconda3/envs/openvla/bin/python"

# API port
PORT=8000

# Move to OpenVLA project directory
cd "$OPENVLA_ROOT"

# Check model directory
if [ ! -d "$MODEL_PATH" ]; then
    echo "ERROR: Fine-tuned model directory not found."
    exit 1
fi

# Check Python environment
if [ ! -x "$PYTHON" ]; then
    echo "ERROR: OpenVLA Python environment not found."
    exit 1
fi

# Start OpenVLA API
echo "Model: $MODEL_PATH"
echo "Port: $PORT"

exec "$PYTHON" vla-scripts/deploy.py \
    --openvla_path "$MODEL_PATH" \
    --port "$PORT"
```
