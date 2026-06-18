#!/bin/bash
# Install dependencies untuk ParallelBench
# Tested on Ubuntu/Debian

set -e

echo "=== Installing ParallelBench Dependencies ==="
echo ""

# Build tools
echo "[*] Installing build tools..."
sudo apt-get update -qq
sudo apt-get install -y -qq build-essential cmake g++ 2>/dev/null || echo "  (some packages may already be installed)"

# CUDA toolkit (optional, for GPU support)
if command -v nvidia-smi &> /dev/null; then
    echo "[*] NVIDIA GPU detected!"
    echo "    To install CUDA toolkit:"
    echo "    sudo apt-get install -y nvidia-cuda-toolkit"
    echo "    or download from: https://developer.nvidia.com/cuda-downloads"
fi

# AMD ROCm (optional)
if command -v rocminfo &> /dev/null; then
    echo "[*] AMD GPU detected! ROCm is available."
fi

# Python deps
echo "[*] Installing Python dependencies..."
pip3 install matplotlib numpy jinja2 --quiet 2>/dev/null || python3 -m pip install matplotlib numpy jinja2 --quiet 2>/dev/null || echo "  (install python3-pip first)"

echo ""
echo "=== Done! ==="
echo "Run './scripts/build.sh' untuk build project"
