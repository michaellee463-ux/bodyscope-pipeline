#!/usr/bin/env bash
# Join the rendered pieces with the mix: <episode>/video.mp4 (under 100 MB for GitHub).
set -euo pipefail
EP="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
WORK="${BS_WORK:-/tmp/bs_render/$(basename "$EP")}"
cd "$WORK"
NEED=$(python3 -c "import json,math; t=json.load(open('$EP/build/timeline.json')); print(math.ceil(round(t['total']*t['fps'])/150))")
GOT=$(ls segs/seg_*.mp4 | grep -vc part || true)
[ "$GOT" -eq "$NEED" ] || { echo "REFUSED: $GOT pieces rendered, the video needs $NEED"; exit 1; }
ls segs/seg_*.mp4 | sort | sed "s|^|file '|;s|$|'|" > list.txt
A="$EP/build/mix.wav"
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i "$A" -map 0:v -map 1:a \
  -c:v libx264 -profile:v high -pix_fmt yuv420p -r 30 -g 60 -colorspace bt709 -color_primaries bt709 \
  -color_trc bt709 -color_range tv -preset slow -crf 18 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
MB=$(( $(stat -c%s out.mp4) / 1000000 ))
echo "crf 18: ${MB} MB"
if [ "$MB" -gt 95 ]; then
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4)
  BR=$(python3 -c "print(int((95*8192/$D - 192)))")
  echo "two passes at ${BR} kbps"
  for p in 1 2; do
    ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i "$A" -map 0:v -map 1:a \
      -c:v libx264 -profile:v high -pix_fmt yuv420p -r 30 -g 60 -colorspace bt709 -color_primaries bt709 \
      -color_trc bt709 -color_range tv -preset slow -b:v ${BR}k -maxrate 9M -bufsize 18M -pass $p \
      -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4
  done
fi
cp out.mp4 "$EP/video.mp4"
ls -la "$EP/video.mp4"
