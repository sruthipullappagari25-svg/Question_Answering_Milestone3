#!/usr/bin/env bash
# Runs once when the Codespace is created.
set -e

echo "==> Installing CPU-only PyTorch (smaller and faster than the GPU build)"
pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

echo "==> Installing the remaining requirements"
pip install --no-cache-dir -r requirements.txt

bash .devcontainer/get_model.sh || true
