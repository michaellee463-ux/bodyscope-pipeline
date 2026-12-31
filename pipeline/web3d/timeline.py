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


def measured(est, got, length):
    """Replace estimated word starts with the recogniser's, keep the order, and end each word where the next starts."""
    st = [max(0.0, got.get(k, a)) for k, (a, _) in enumerate(est)]
    for k in range(len(st)):
        if k not in got:                          # between two measured words: in proportion to the estimate
            lo = max([j for j in got if j < k], default=None)
            hi = min([j for j in got if j > k], default=None)
            if lo is not None and hi is not None and est[hi][0] > est[lo][0]:
                st[k] = got[lo] + (est[k][0] - est[lo][0]) / (est[hi][0] - est[lo][0]) * (got[hi] - got[lo])
    for k in range(1, len(st)):
        st[k] = max(st[k], st[k - 1] + 0.02)
    return [(a, min(b, length)) for a, b in zip(st, st[1:] + [length])]


def chunks(cap, words, cmap, end):
    """Caption chunks with the time their first word is spoken. Numbers are written as digits on screen and
    as words in the voice, so spec["cap_map"] ({"43%": "forty-three percent"}) says how many spoken words
    each digit token stands for."""
    out, k = [], 0
    for ch in [c.strip() for c in cap.split("|")]:
        toks = re.findall(r"\*[^*]+\*|[^\s*]+", ch)
        spoken = " ".join(cmap.get(w.strip("*.,:;"), w.strip("*")) for t in toks for w in t.strip("*").split())
        n = len(spoken.split())
        got = [re.sub(r"[^a-z']", "", w["w"].lower()) for w in words[k:k + n]]
        want = [re.sub(r"[^a-z']", "", w.lower()) for w in spoken.split()]
        if got != want:
            raise SystemExit(f"CAPTION DOES NOT MATCH THE VOICE: {ch!r} is {want}, the voice says {got}")
        out.append({"s": ch, "t": round(words[k]["t"], 3), "e": round(words[k + n - 1]["e"], 3)})
        k += n
    if k != len(words):
        raise SystemExit(f"CAPTION MISSES WORDS after {out[-1]['s']!r}: {[w['w'] for w in words[k:]]}")
    for a, b in zip(out, out[1:]):
        a["e"] = b["t"]
    out[-1]["e"] = round(end + 0.12, 3)
    return out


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
    heard = ep / "build" / "word_times.json"      # measured by asr_align.py; the estimate fills any gap
    heard = json.loads(heard.read_text()) if heard.exists() else None
    lines = []
    for n, (s, t) in enumerate(zip(spec["sentences"], tim)):
        ws = s["say"].split()
        clip = y[int(round(t["start"] * sr)):int(round(t["end"] * sr))]
        wt = align.word_times(clip, sr, ws, align.phoneme_weights(k.tokenizer.phonemize, ws))
        if heard:
            wt = measured(wt, {k: v - t["start"] for k, v in heard[n]["words"]}, t["end"] - t["start"])
        lines.append({
            "start": round(t["start"], 3), "end": round(t["end"], 3),
            "say": s["say"], "caption": s.get("caption") or s["say"], "scene": s.get("scene", ""),
            "words": [{"w": w, "t": round(t["start"] + a, 3), "e": round(t["start"] + b, 3)} for w, (a, b) in zip(ws, wt)],
        })
    total = round(max(l["end"] for l in lines) + float(spec.get("tail", 1.6)), 3)
    fmt = spec.get("format") or {}
    for s, l in zip(spec["sentences"], lines):
        if s.get("captions"):                     # Shorts: "two to four | *key* words | a chunk"
            l["chunks"] = chunks(s["captions"], l["words"], spec.get("cap_map") or {}, l["end"])
    out = {"fps": FPS, "total": total, "slug": spec["slug"], "w": int(fmt.get("width", 1920)),
           "h": int(fmt.get("height", 1080)), "kind": fmt.get("kind", "long-form"), "lines": lines}
    (ep / "build").mkdir(exist_ok=True)
    (ep / "build" / "timeline.json").write_text(json.dumps(out))
    print(f"{len(lines)} sentences, narration ends {lines[-1]['end']:.2f}s, video {total:.2f}s "
          f"({total / 60:.2f} min, {round(total * FPS)} frames)")


if __name__ == "__main__":
    main(sys.argv[1])
