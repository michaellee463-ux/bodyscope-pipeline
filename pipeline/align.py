"""Word times and caption-chunk times, ESTIMATED from the narration audio (Kokoro returns no timings).

Used by narration_qc.py (word_times.tsv) and compose.py (when each caption chunk appears).

Method, per sentence clip:
  1. voiced regions from the audio energy (38 dB under the clip's peak);
  2. the voice's own pause at each comma is found in the audio (the longest silent gap of 60 ms or more within
     0.5 s of where the phoneme count puts the comma) and used as a fixed point;
  3. between fixed points every word gets a share of the voiced time in proportion to its phoneme count.
A caption chunk then starts when its first word starts. Before 2026-12-19 a chunk got a share of the sentence
in proportion to its LETTERS, which ran 0.3-0.6 s ahead of the voice after a number written in digits ("2025"
is four characters on screen and five syllables in the voice) and ignored comma pauses.
"""
import re

import numpy as np
import librosa

TOP_DB = 38
MIN_PAUSE = 0.06      # s: a silent gap this long can be a comma pause (stop consonants are shorter)
SEARCH = 0.5          # s: how far from the phoneme-count estimate a comma pause may be
LEAD = 0.05           # s: a caption chunk appears this long before its first word


def phoneme_weights(phonemize, ws):
    """Phoneme count of every word (at least 1). phonemize = Kokoro().tokenizer.phonemize."""
    return [max(1, len(phonemize(re.sub(r"[^A-Za-z'-]", " ", w), "en-us").replace(" ", ""))) for w in ws]


def word_times(clip, sr, ws, weights):
    """[(start_s, end_s)] for every word of ws, in seconds from the start of the clip."""
    n = len(clip)
    iv = librosa.effects.split(clip, top_db=TOP_DB, frame_length=512, hop_length=128)
    if not len(iv) or not ws:
        cum = np.cumsum([0] + list(weights)) / max(1, sum(weights))
        return [(float(cum[j] * n / sr), float(cum[j + 1] * n / sr)) for j in range(len(ws))]
    voiced = np.concatenate([np.arange(p, q) for p, q in iv])
    cum = np.cumsum([0] + list(weights)) / sum(weights)
    gaps = [(int(iv[j][1]), int(iv[j + 1][0])) for j in range(len(iv) - 1)
            if (iv[j + 1][0] - iv[j][1]) / sr >= MIN_PAUSE]
    # fixed points: (number of words before the pause, sample where speech stops, sample where it starts again)
    fixed, last = [], 0
    for j, w in enumerate(ws[:-1]):
        if not re.search(r"[,;:]$", w):
            continue
        est = voiced[min(len(voiced) - 1, int(cum[j + 1] * (len(voiced) - 1)))]
        cand = [g for g in gaps if g[0] >= last and abs((g[0] + g[1]) / 2 - est) <= SEARCH * sr]
        if not cand:
            continue
        g = max(cand, key=lambda x: (x[1] - x[0], -abs((x[0] + x[1]) / 2 - est)))
        fixed.append((j + 1, g[0], g[1]))
        last = g[1]
    out = []
    edges = [(0, 0, 0)] + fixed + [(len(ws), n, n)]
    for (a, _, lo), (b, hi, _) in zip(edges, edges[1:]):
        part = voiced[(voiced >= lo) & (voiced < hi)]
        if b <= a:
            continue
        if not len(part):
            part = np.arange(lo, max(lo + 1, hi))
        c = np.cumsum([0] + list(weights[a:b])) / sum(weights[a:b])
        for j in range(b - a):
            p = part[min(len(part) - 1, int(c[j] * (len(part) - 1)))]
            q = part[min(len(part) - 1, int(c[j + 1] * (len(part) - 1)))]
            out.append((float(p / sr), float(q / sr)))
    return out


def caption_starts(ep, spec, tim, chunks, n_words=3):
    """For every sentence: the time (s, in the video) at which each caption chunk appears, or None when the
    caption cannot be matched to the spoken words (compose.py then spreads the chunks by their length).
    chunks = compose.chunks; tim = timings.json sentences."""
    import soundfile as sf
    from kokoro_onnx import Kokoro
    import narration_qc as nq
    from pathlib import Path
    nq.use_episode_map(spec)
    root = Path(__file__).resolve().parent.parent
    k = Kokoro(str(root / "models" / "kokoro-v1.0.onnx"), str(root / "models" / "voices-v1.0.bin"))
    y, sr = sf.read(str(Path(ep) / "build" / "narration_raw.wav"), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    out = []
    for s, t in zip(spec["sentences"], tim):
        cap = s.get("caption") or s["say"]
        cs = chunks(cap, n_words)
        ws = s["say"].split()
        counts = [len(nq.norm(nq.words(c.replace("*", "")))) for c in cs]
        if not cs or sum(counts) != len(ws) or len(nq.spoken_norm(s["say"])) != len(ws) or min(counts) < 1:
            out.append(None)
            continue
        clip = y[int(round(t["start"] * sr)):int(round(t["end"] * sr))]
        wt = word_times(clip, sr, ws, phoneme_weights(k.tokenizer.phonemize, ws))
        starts, first = [], 0
        for c in counts:
            at = t["start"] if first == 0 else t["start"] + max(0.0, wt[first][0] - LEAD)
            starts.append(round(max(at, starts[-1] if starts else at), 3))
            first += c
        out.append(starts)
    return out
