#!/usr/bin/env bash
# One-time (per cloud run) environment setup for BODYSCOPE. Safe to re-run.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
PIP="$PY -m pip install --quiet --break-system-packages"

# Python deps (voice, audio, compositing, encode, thumbnail)
$PIP kokoro-onnx soundfile librosa pyloudnorm imageio-ffmpeg pillow numpy opencv-python-headless

# Blender (headless). apt on cloud Linux; a local Blender.app also works.
if ! command -v blender >/dev/null && [ ! -x /Applications/Blender.app/Contents/MacOS/Blender ]; then
  if command -v apt-get >/dev/null; then
    if [ "$(id -u)" = 0 ]; then SUDO=""; elif sudo -n true 2>/dev/null; then SUDO=sudo; else SUDO=""; fi
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq blender unzip >/dev/null || true
  fi
  command -v blender >/dev/null || { echo "ERROR: Blender is not installed"; exit 1; }
fi

# Kokoro model files: ONLY from the kokoro-onnx GitHub release (never Hugging Face)
mkdir -p "$ROOT/models"
REL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$ROOT/models/kokoro-v1.0.onnx" ] || curl -sSLf -o "$ROOT/models/kokoro-v1.0.onnx" "$REL/kokoro-v1.0.onnx"
[ -s "$ROOT/models/voices-v1.0.bin" ]  || curl -sSLf -o "$ROOT/models/voices-v1.0.bin"  "$REL/voices-v1.0.bin"

# 3D anatomy atlas: Z-Anatomy (CC BY-SA 4.0), pinned to one commit and checked by hash.
# Fetched with git (a blobless clone pulls only the one file we ask for). It is NOT stored in this repo.
ATLAS="$ROOT/assets/atlas"
ATLAS_REPO=https://github.com/Z-Anatomy/The-blend
ATLAS_COMMIT=d27dd6f0e6e7248827573148de9b55d13c4a0ad2
ATLAS_ZIP_SHA256=e029688545627bd0214b269e1063143abb580aad72b2c2445d6d8a9a0d9da736
mkdir -p "$ATLAS"
if [ ! -s "$ATLAS/Startup.blend" ]; then
  rm -rf "$ATLAS/src"
  git clone --quiet --filter=blob:none --no-checkout "$ATLAS_REPO" "$ATLAS/src"
  git -C "$ATLAS/src" show "$ATLAS_COMMIT:Z-Anatomy.zip" > "$ATLAS/Z-Anatomy.zip"
  echo "$ATLAS_ZIP_SHA256  $ATLAS/Z-Anatomy.zip" | sha256sum -c - >/dev/null || { echo "ERROR: atlas hash mismatch"; exit 1; }
  # Only the .blend is extracted. The add-on scripts in the zip are never unpacked or run.
  (cd "$ATLAS" && unzip -o -q -j Z-Anatomy.zip "Z-Anatomy/Startup.blend")
  rm -rf "$ATLAS/src" "$ATLAS/Z-Anatomy.zip"
fi
echo "setup ok"
