#!/usr/bin/env bash
# Downloads model.safetensors from the latest GitHub Release of this repository
# into deployment/model/, unless it is already there.

MODEL_FILE="deployment/model/model.safetensors"
REPO="${GITHUB_REPOSITORY:-sruthipullappagari25-svg/Question_Answering_Milestone3}"
URL="https://github.com/${REPO}/releases/latest/download/model.safetensors"

if [ -s "$MODEL_FILE" ]; then
  echo "==> Model already present: $MODEL_FILE"
  exit 0
fi

echo "==> Downloading the trained model from $URL"
mkdir -p deployment/model
if curl -fL --retry 3 -o "$MODEL_FILE.part" "$URL"; then
  mv "$MODEL_FILE.part" "$MODEL_FILE"
  echo "==> Model downloaded to $MODEL_FILE"
else
  rm -f "$MODEL_FILE.part"
  echo ""
  echo "!! Could not download model.safetensors."
  echo "!! Attach model.safetensors to a release of this repository"
  echo "!! (Releases > Create a new release), then run: bash .devcontainer/start.sh"
  exit 1
fi
