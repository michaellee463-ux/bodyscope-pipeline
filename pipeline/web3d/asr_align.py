"""Listen to the narration: is every sentence said in full, and when is each word spoken?

    python3 pipeline/web3d/asr_align.py <episode_dir> [asr_model_dir]     (after pipeline/voice.py)

Runs the Parakeet speech recogniser (sherpa-onnx, GitHub release "asr-models") on every sentence clip of
build/narration_raw.wav and matches what it hears with the script. Writes build/word_times.json with a start time
for every word; timeline.py prefers those measured times to pipeline/align.py's estimate. Prints what was heard
wherever it differs from the script, so a cut-off or misread word is seen before anything is rendered.
"""
import difflib
import json
import re
import sys
from pathlib import Path

import librosa
import soundfile as sf

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def say(n):
    n = int(n)
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10]] + ([] if n % 10 == 0 else [ONES[n % 10]])
    if n < 1000:
        return ([ONES[n // 100]] if n // 100 > 1 else ["a"]) + ["hundred"] + ([] if n % 100 == 0 else ["and"] + say(n % 100))
    return [str(n)]


def spread(word):
    """'43%' -> forty three percent; 'forty-three' -> forty three; punctuation dropped."""
    out = []
    for p in re.findall(r"\d+|%|[a-z']+", word.lower().replace("’", "'")):
        out += say(p) if p.isdigit() else ["percent"] if p == "%" else [p.replace("'", "")]
    return out


def main(ep, model="/tmp/asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8"):
    import sherpa_onnx
    ep, m = Path(ep), Path(model)
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(
        encoder=str(m / "encoder.int8.onnx"), decoder=str(m / "decoder.int8.onnx"), joiner=str(m / "joiner.int8.onnx"),
        tokens=str(m / "tokens.txt"), model_type="nemo_transducer", num_threads=4)
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((ep / "build" / "timings.json").read_text())["sentences"]
    y, sr = sf.read(str(ep / "build" / "narration_raw.wav"), dtype="float32")
    y16 = librosa.resample(y if y.ndim == 1 else y.mean(1), orig_sr=sr, target_sr=16000)
    out, wrong = [], 0
    for i, (s, t) in enumerate(zip(spec["sentences"], tim)):
        pad = 0.25
        a, b = int(max(0, t["start"] - pad) * 16000), int((t["end"] + pad) * 16000)
        st = rec.create_stream()
        st.accept_waveform(16000, y16[a:b])
        rec.decode_stream(st)
        r, off = st.result, max(0, t["start"] - pad)
        heard = []                                                    # [word, start]
        for tok, ts in zip(r.tokens, r.timestamps):
            if tok.startswith((" ", "▁")) or not heard:
                heard.append([tok.strip(" ▁"), off + ts])
            else:
                heard[-1][0] += tok
        H = [(w, ts, k) for k, (word, ts) in enumerate(heard) for w in spread(word)]
        W = [(w, k) for k, word in enumerate(s["say"].split()) for w in spread(word)]
        sm = difflib.SequenceMatcher(None, [w for w, _, _ in H], [w for w, _ in W], autojunk=False)
        when = {}
        for op, a0, a1, b0, b1 in sm.get_opcodes():
            if op == "equal":
                for d in range(a1 - a0):
                    when.setdefault(W[b0 + d][1], H[a0 + d][1])
            else:
                wrong += 1
                print(f"[{i}] heard {' '.join(w for w, _, _ in H[a0:a1])!r} for {' '.join(w for w, _ in W[b0:b1])!r}")
        out.append({"i": i, "heard": r.text.strip(), "words": [[k, round(v, 3)] for k, v in sorted(when.items())]})
        print(f"[{i}] {r.text.strip()}")
    (ep / "build" / "word_times.json").write_text(json.dumps(out, indent=1))
    print(f"{len(out)} sentences, {wrong} differences")


if __name__ == "__main__":
    main(*sys.argv[1:3])
