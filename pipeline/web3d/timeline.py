"""build/timeline.json for the web3d renderer: when every sentence and every word is spoken.

    python3 pipeline/web3d/timeline.py <episode_dir>

Reads spec.json and build/timings.json (written by pipeline/voice.py) and measures word times from
build/narration_raw.wav with pipeline/align.py (the voice returns none of its own).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import align  # noqa: E402

FPS = 30


def main(ep):
    ep = Path(ep)
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((ep / "build" / "timings.json").read_text())
    tim = tim["sentences"] if isinstance(tim, dict) else tim
    y, sr = sf.read(str(ep / "build" / "narration_raw.wav"), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / "models" / "kokoro-v1.0.onnx"), str(ROOT / "models" / "voices-v1.0.bin"))
    lines = []
    for s, t in zip(spec["sentences"], tim):
        ws = s["say"].split()
        clip = y[int(round(t["start"] * sr)):int(round(t["end"] * sr))]
        wt = align.word_times(clip, sr, ws, align.phoneme_weights(k.tokenizer.phonemize, ws))
        lines.append({
            "start": round(t["start"], 3), "end": round(t["end"], 3),
            "say": s["say"], "caption": s.get("caption") or s["say"], "scene": s.get("scene", ""),
            "words": [{"w": w, "t": round(t["start"] + a, 3), "e": round(t["start"] + b, 3)} for w, (a, b) in zip(ws, wt)],
        })
    total = round(max(l["end"] for l in lines) + float(spec.get("tail", 1.6)), 3)
    out = {"fps": FPS, "total": total, "slug": spec["slug"], "lines": lines}
    (ep / "build").mkdir(exist_ok=True)
    (ep / "build" / "timeline.json").write_text(json.dumps(out))
    print(f"{len(lines)} sentences, narration ends {lines[-1]['end']:.2f}s, video {total:.2f}s "
          f"({total / 60:.2f} min, {round(total * FPS)} frames)")


if __name__ == "__main__":
    main(sys.argv[1])
