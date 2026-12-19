"""Optional: MEASURE when each caption chunk's first word is spoken, with a speech recogniser.

  python pipeline/caption_asr.py <episode_dir> <whisper_model_dir>      (after voice.py; not part of run.sh)

<whisper_model_dir> = an unpacked sherpa-onnx Whisper model (base.en-encoder.onnx, base.en-decoder.onnx,
base.en-tokens.txt; sherpa-onnx GitHub release "asr-models", sherpa-onnx-whisper-base.en). Needs sherpa_onnx.

pipeline/align.py only ESTIMATES word times (comma pauses + phoneme counts), and that estimate runs up to
about 0.3 s late inside long clauses, because the voice stretches the last word before a pause. This tool
checks every chunk boundary instead: the recogniser transcribes the sentence audio BEFORE the boundary and
AFTER it. If the part before already holds the chunk's first word (or the part after has lost it) the boundary
is late and is moved earlier in 0.08 s steps; if the part before is missing the previous word it is early and
is moved later. The result goes to <episode_dir>/caption_times.json (chunk starts in seconds from the start of
each sentence, with the sentence length so stale times are never used); compose.py prefers it to the estimate.
"""
import json
import math
import re
import sys
from pathlib import Path

import librosa
import soundfile as sf

import align
import compose
import narration_qc as nq

STEP, MAX_STEPS = 0.08, 6
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen " \
       "seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def num(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else ONES[n % 10])
    if 1900 <= n <= 2099 and n % 100:
        return num(n // 100) + num(n % 100)
    if n < 1000:
        return ONES[n // 100] + "hundred" + ("" if n % 100 == 0 else num(n % 100))
    if n < 1000000:
        return num(n // 1000) + "thousand" + ("" if n % 1000 == 0 else num(n % 1000))
    return str(n)


def letters(text):
    """Letters only, numbers written out, so recognised text and script can be compared by length."""
    text = text.lower().replace(",", "")
    text = re.sub(r"(\d+)\s?%", lambda m: num(m.group(1)) + "percent", text)
    text = re.sub(r"\d+", lambda m: num(m.group(0)), text)
    return re.sub(r"[^a-z]", "", text)


def main(ep, model_dir):
    import sherpa_onnx
    ep, m = Path(ep), str(model_dir).rstrip("/") + "/"
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=m + "base.en-encoder.onnx", decoder=m + "base.en-decoder.onnx", tokens=m + "base.en-tokens.txt",
        num_threads=4)
    spec = json.loads((ep / "spec.json").read_text())
    compose.set_format(spec.get("format", "short"))
    n_words = 5 if spec.get("format") == "long" else 3
    tim = json.loads((ep / "build" / "timings.json").read_text())["sentences"]
    y, sr = sf.read(str(ep / "build" / "narration_raw.wav"), dtype="float32")
    if y.ndim > 1:
        y = y.mean(1)
    y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)

    def asr(a, b):
        seg = y16[int(a * 16000):int(b * 16000)]
        if len(seg) < 1600:
            return ""
        st = rec.create_stream()
        st.accept_waveform(16000, seg)
        rec.decode_stream(st)
        return st.result.text.strip()

    est = align.caption_starts(ep, spec, tim, compose.chunks, n_words)
    out, moved, log = {}, 0, []
    for s, t, c in zip(spec["sentences"], tim, est):
        if not c:
            continue
        cs = compose.chunks(s.get("caption") or s["say"], n_words)
        ws = s["say"].split()
        counts = [len(nq.norm(nq.words(x.replace("*", "")))) for x in cs]
        at, first = [0.0], counts[0]
        for k in range(1, len(cs)):
            e_prev, e_next = letters(" ".join(ws[:first])), letters(" ".join(ws[first:]))
            need_next = max(2, math.ceil(0.5 * len(letters(ws[first]))))
            need_prev = max(2, math.ceil(0.5 * len(letters(ws[first - 1]))))

            def score(T):
                pre, suf = letters(asr(t["start"], T)), letters(asr(T, t["end"]))
                late = len(pre) - len(e_prev) >= need_next or len(e_next) - len(suf) >= need_next
                early = len(e_prev) - len(pre) >= need_prev or len(suf) - len(e_next) >= need_prev
                return (1 if late else 0) - (1 if early else 0)

            T0 = c[k] + align.LEAD                    # estimated start of the chunk's first word
            T, sc, steps = T0, score(T0), 0
            first_sc = sc
            while sc != 0 and steps < MAX_STEPS:
                T2 = T - STEP * sc                    # late: earlier; early: later
                if not (t["start"] + 0.1 < T2 < t["end"] - 0.1):
                    break
                sc2 = score(T2)
                steps += 1
                if sc2 == -sc:                        # jumped over the boundary: take the middle
                    T = (T + T2) / 2
                    break
                T, sc = T2, sc2
            if first_sc != 0 and sc != 0 and steps >= MAX_STEPS:
                T = T0                                # never settled: keep the estimate
            moved += abs(T - T0) > 1e-6
            log.append(f"[{t['i']}.{k}] {cs[k]!r}: estimate {T0:.2f} s -> {T:.2f} s ({T - T0:+.2f})")
            rel = max(at[-1] + 0.2, T - align.LEAD - t["start"])
            at.append(round(rel, 3))
            first += counts[k]
        out[str(t["i"])] = {"len": round(t["end"] - t["start"], 3), "at": at}
    (ep / "caption_times.json").write_text(json.dumps({
        "what": "caption chunk starts, seconds from the start of each sentence; len = sentence length in s",
        "method": "pipeline/caption_asr.py: estimate from pipeline/align.py, each boundary checked and moved with "
                  "whisper base.en (sherpa-onnx) on the audio before and after it; 0.08 s steps",
        "sentences": out}, indent=1))
    print("\n".join(log))
    print(f"caption_times.json: {sum(len(v['at']) - 1 for v in out.values())} boundaries checked, {moved} moved")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
