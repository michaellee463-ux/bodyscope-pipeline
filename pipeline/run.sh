#!/usr/bin/env bash
# Build one BODYSCOPE episode end to end:  pipeline/run.sh episodes/<slug>
# Stops at the first failure. Nothing here posts anything.
#   SKIP_SHOTS=1  reuse the 3D plates already in build/shots (after changing only text, timing or fx)
set -euo pipefail
EP="${1:?usage: pipeline/run.sh episodes/<slug>}"
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PY:-python3}"
if [ -n "${BLENDER:-}" ]; then :;
elif command -v blender >/dev/null; then BLENDER=blender;
elif [ -x /Applications/Blender.app/Contents/MacOS/Blender ]; then BLENDER=/Applications/Blender.app/Contents/MacOS/Blender;
else echo "no Blender found (run pipeline/setup.sh)"; exit 1; fi
mkdir -p "$EP/build"
FMT="$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1])).get("format","short"))' "$EP/spec.json")"
if [ "$FMT" = long ]; then export BS_PLATE="${BS_PLATE:-2880x1620}"; fi   # 16:9 plates for long-form

echo "== 1/7 verify spec";            "$PY" "$HERE/verify.py" "$EP"
echo "== 2/7 narration";              "$PY" "$HERE/voice.py" "$EP"
echo "== 3/7 music + mix + audio QC"; "$PY" "$HERE/audio.py" "$EP"
echo "== 4/7 3D plates (about 1.5 min per shot)"
if [ "${SKIP_SHOTS:-0}" != 1 ]; then
  "$BLENDER" -b --factory-startup --disable-autoexec -P "$HERE/shots.py" -- "$EP" > "$EP/build/shots.log" 2>&1 || true
  grep -E "^SHOT" "$EP/build/shots.log" || true
  grep -q "SHOTS DONE" "$EP/build/shots.log" || { grep -E "ERROR|Error|Traceback" -A4 "$EP/build/shots.log" | tail -30; echo "3D render failed"; exit 1; }
fi
if [ "$FMT" = long ]; then
  echo "== 5/7 compose";              "$PY" "$HERE/compose.py" "$EP" --preview --every 15; "$PY" "$HERE/compose.py" "$EP"
else
  echo "== 5/7 compose";              "$PY" "$HERE/compose.py" "$EP" --preview; "$PY" "$HERE/compose.py" "$EP"
fi
echo "== 6/7 video QC";               "$PY" "$HERE/finalize.py" "$EP"
echo "== 6b narration QC (cut-off + captions)"; "$PY" "$HERE/narration_qc.py" "$EP"
echo "== 7/7 thumbnail";              "$PY" "$HERE/thumbnail.py" "$EP"
echo "BUILD OK: $EP/video.mp4  $EP/thumbnail.jpg   (look at $EP/build/contact.jpg before posting)"
