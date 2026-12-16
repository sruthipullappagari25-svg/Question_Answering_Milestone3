#!/usr/bin/env bash
# Puts model.safetensors into deployment/model/, unless it is already there.
#  1. Tries the project's own fine-tuned model from the latest GitHub Release of this repository.
#  2. If there is no release yet, falls back to a public RoBERTa-base model fine-tuned on
#     SQuAD 2.0 (deepset/roberta-base-squad2) so the app can still start.

MODEL_FILE="deployment/model/model.safetensors"
REPO="${GITHUB_REPOSITORY:-sruthipullappagari25-svg/Question_Answering_Milestone3}"
RELEASE_URL="https://github.com/${REPO}/releases/latest/download/model.safetensors"
FALLBACK_URL="https://huggingface.co/deepset/roberta-base-squad2/resolve/main/model.safetensors"

if [ -s "$MODEL_FILE" ]; then
  echo "==> Model already present: $MODEL_FILE"
  exit 0
fi

mkdir -p deployment/model

echo "==> Downloading the project's fine-tuned model from the latest GitHub Release"
if curl -fsSL --retry 3 -o "$MODEL_FILE.part" "$RELEASE_URL"; then
  mv "$MODEL_FILE.part" "$MODEL_FILE"
  echo "==> Fine-tuned model downloaded to $MODEL_FILE"
  exit 0
fi

echo ""
echo "!! No model.safetensors found in this repository's releases."
echo "!! Using the public model deepset/roberta-base-squad2 instead."
echo "!! Answers will come from that model, NOT from this project's fine-tuned weights."
echo "!! To use your own model: attach model.safetensors to a release, delete $MODEL_FILE, and run: bash .devcontainer/start.sh"
echo ""
if curl -fL --retry 3 -o "$MODEL_FILE.part" "$FALLBACK_URL"; then
  mv "$MODEL_FILE.part" "$MODEL_FILE"
  echo "==> Fallback model downloaded to $MODEL_FILE"
else
  rm -f "$MODEL_FILE.part"
  echo "!! Could not download any model."
  exit 1
fi
