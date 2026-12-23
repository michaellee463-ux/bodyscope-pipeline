"""Narration QC: no sentence may be cut off, and the captions must match what is said.

python pipeline/narration_qc.py <episode_dir>   (after voice.py + audio.py; video.mp4 optional)

Kokoro (kokoro-onnx) returns audio only, no word timings, so word times are ESTIMATED (pipeline/align.py):
inside each sentence clip the voiced regions are found from the audio energy, the voice's own comma pauses
are fixed points, and between them each word gets a share of the voiced time in proportion to its phoneme
count. compose.py starts every caption chunk from the same estimate. Checks:
  tail_silent     the last 45..13 ms of every clip (before the 12 ms fade) is >= 30 dB under the clip's
                  loudest 50 ms: speech had ended, nothing was chopped mid-word
  last_word_room  the last voiced region ends >= 20 ms before the clip ends
  fits_video      the last word ends before the video / mix ends (with 0.3 s to spare)
  captions_match  caption words (numerals and Roman numerals mapped to words) == the spoken words
                  (CAP_MAP below, plus the episode's own tokens in spec.json "cap_map")
Writes build/narration_qc.json and build/word_times.tsv; exits 1 on any failure.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import librosa
import soundfile as sf

import align

ROOT = Path(__file__).resolve().parent.parent

# caption token -> spoken words (captions show numerals; the voice says words)
CAP_MAP = {
    "<5%": "less than five percent", "5%": "five percent", "95%": "ninety-five percent", "80%": "eighty percent",
    "100": "a hundred", "1": "one", "150,000": "one hundred fifty thousand", "400,000": "four hundred thousand",
    "2": "two", "4": "four", "30": "thirty", "12": "twelve", "500": "five hundred", "2017": "twenty seventeen",
    "3d": "three-dimensional", "xii": "twelve", "vii": "seven", "v": "five", "viii": "eight", "xiii": "thirteen",
    "adp": "a d p", "tpa": "t p a", "10": "ten", "2025": "twenty twenty-five",
}


def use_episode_map(spec):
    """Add an episode's own caption tokens: spec.json "cap_map": {"112%": "one hundred twelve percent", ...}.
    Called by main() here and by align.caption_starts(), which compose.py and caption_asr.py go through, so
    every comparison of captions with the spoken words uses the same map. No "cap_map" = nothing changes."""
    CAP_MAP.update({k.lower(): v for k, v in (spec.get("cap_map") or {}).items()})


def words(text):
    return re.findall(r"[a-z0-9<%,'.-]+", text.lower())


def norm(tokens):
    out = []
    for t in tokens:
        t = t.strip(".,:;!?'\"").replace("’", "'")
        if not t:
            continue
        k = t.rstrip(",")
        out += CAP_MAP.get(k, k).split()
    return [re.sub(r"[^a-z'-]", "", w) for w in out if re.sub(r"[^a-z'-]", "", w)]


def spoken_norm(text):
    return [re.sub(r"[^a-z'-]", "", w) for w in text.lower().replace("—", " ").split() if re.sub(r"[^a-z'-]", "", w)]


def media_duration(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                             capture_output=True, text=True, check=True).stdout.strip()
        return float(out)
    except Exception:
        return None


def main(ep):
    ep = Path(ep)
    b = ep / "build"
    spec = json.loads((ep / "spec.json").read_text())
    use_episode_map(spec)
    tim = json.loads((b / "timings.json").read_text())
    y, sr = sf.read(str(b / "narration_raw.wav"), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    from kokoro_onnx import Kokoro
    k = Kokoro(str(ROOT / "models" / "kokoro-v1.0.onnx"), str(ROOT / "models" / "voices-v1.0.bin"))

    rows, fails, report = [], [], []
    endcard = {j for fx in spec.get("fx", []) if fx.get("type") == "endcard"
               for j in range(fx["span"][0], fx["span"][1] + 1)}     # sentences under an end card
    for s, t in zip(spec["sentences"], tim["sentences"]):
        i = t["i"]
        a, z = int(round(t["start"] * sr)), int(round(t["end"] * sr))
        clip = y[a:z]
        frame = int(0.05 * sr)
        rms = np.sqrt(np.convolve(clip ** 2, np.ones(frame) / frame, mode="valid") + 1e-12)
        peak_db = 20 * np.log10(rms.max())
        tail = clip[-int(0.045 * sr):-int(0.013 * sr)]
        tail_db = 20 * np.log10(np.sqrt(np.mean(tail ** 2)) + 1e-12) - peak_db
        iv = librosa.effects.split(clip, top_db=38, frame_length=512, hop_length=128)
        room = (len(clip) - iv[-1][1]) / sr if len(iv) else 0.0
        # estimated word times (pipeline/align.py): comma pauses found in the audio are fixed points, and between
        # them each word gets a share of the voiced time in proportion to its phoneme count
        ws = s["say"].split()
        rel = align.word_times(clip, sr, ws, align.phoneme_weights(k.tokenizer.phonemize, ws))
        times = [(w, a / sr + p, a / sr + q) for w, (p, q) in zip(ws, rel)]
        for w, p, q in times:
            rows.append(f"{i}\t{w}\t{p:.3f}\t{q:.3f}")
        cap = s.get("caption") or s.get("text") or s["say"]
        cap_w = norm(words(cap.replace("|", " ").replace("*", "")))
        say_w = spoken_norm(s.get("text", s["say"]))
        ok_tail = tail_db <= -30.0
        ok_room = room >= 0.02
        # a blank caption is allowed on an end card that shows its own on-screen text
        ok_cap = cap_w == say_w or (not cap.strip() and (s.get("shot") == "finale" or i in endcard))
        report.append({"i": i, "start": t["start"], "end": t["end"], "last_word": ws[-1],
                       "last_word_end_est": round(times[-1][2], 3), "tail_db": round(float(tail_db), 1),
                       "room_s": round(room, 3), "captions_match": ok_cap})
        if not ok_tail:
            fails.append(f"sentence {i}: audio still loud at the clip end ({tail_db:.1f} dB): possible cut-off")
        if not ok_room:
            fails.append(f"sentence {i}: last voiced region ends {room * 1000:.0f} ms before the clip end")
        if not ok_cap:
            fails.append(f"sentence {i}: caption words differ from spoken words:\n   cap: {' '.join(cap_w)}\n   say: {' '.join(say_w)}")

    last_end = tim["sentences"][-1]["end"]
    durs = {"mix": media_duration(b / "mix.wav"), "video": media_duration(ep / "video.mp4")}
    for name, d in durs.items():
        if d is not None and last_end + 0.3 > d:
            fails.append(f"{name} ends at {d:.2f}s but the last word ends at {last_end:.2f}s")
    (b / "word_times.tsv").write_text("sentence\tword\tstart_est\tend_est\n" + "\n".join(rows) + "\n")
    out = {"ok": not fails, "fails": fails, "last_word_end": last_end, "durations": durs,
           "worst_tail_db": max(r["tail_db"] for r in report), "min_room_s": min(r["room_s"] for r in report),
           "sentences": report,
           "method": "word times estimated (comma pauses fixed, phoneme-proportional over voiced regions between "
                     "them); Kokoro gives no timings"}
    (b / "narration_qc.json").write_text(json.dumps(out, indent=1))
    print(f"narration QC {'ok' if not fails else 'FAILED'}: {len(report)} sentences, worst tail {out['worst_tail_db']} dB, "
          f"min room {out['min_room_s']} s, last word ends {last_end:.2f}s, durations {durs}")
    if fails:
        print("\n".join(fails))
        raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1])
