"""Listen to the FINISHED sound (voice + music + effects): is every scripted word still understandable?

    python3 pipeline/web3d/asr_mix.py <episode_dir> [file, default video.mp4]

Two speech recognisers that know nothing of the script (Parakeet and Whisper, sherpa-onnx) listen to each
sentence as it plays in the finished file. A word counts as lost only if BOTH miss it. Exit code 1 if any is lost.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from asr_align import spread  # noqa: E402

JOIN = {("per", "cent"): "percent", ("body", "scope"): "bodyscope", ("brain", "stem"): "brainstem", ("they", "are"): "theyre"}
SAME = {"hiccuped": "hiccupped"}                  # two spellings of one spoken word, never two different words


def words(s):
    w = [x for p in s.replace("-", " ").split() for x in spread(p)]
    out = []
    for x in w:
        x = SAME.get(x, x)
        if out and (out[-1], x) in JOIN:
            out[-1] = JOIN[(out[-1], x)]
        else:
            out.append(x)
    return out


def main(ep, name="video.mp4", root="/tmp/asr"):
    import sherpa_onnx
    ep, root = Path(ep), Path(root)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ep / name), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    y = np.frombuffer(raw, dtype=np.float32)
    p, w = root / "sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8", sorted(root.glob("sherpa-onnx-whisper-*.en"))[0]      # base.en or small.en
    k = w.name.replace("sherpa-onnx-whisper-", "")
    recs = [sherpa_onnx.OfflineRecognizer.from_transducer(encoder=str(p / "encoder.int8.onnx"), decoder=str(p / "decoder.int8.onnx"),
                                                          joiner=str(p / "joiner.int8.onnx"), tokens=str(p / "tokens.txt"), model_type="nemo_transducer", num_threads=2),
            sherpa_onnx.OfflineRecognizer.from_whisper(encoder=str(w / f"{k}-encoder.int8.onnx"), decoder=str(w / f"{k}-decoder.int8.onnx"), tokens=str(w / f"{k}-tokens.txt"), num_threads=2)]
    lost = 0
    for i, ln in enumerate(json.loads((ep / "build" / "timeline.json").read_text())["lines"]):
        a, b = int(max(0, ln["start"] - .1) * 16000), int((ln["end"] + .2) * 16000)
        want, miss, heard = words(ln["say"]), [], []
        for r in recs:
            st = r.create_stream()
            st.accept_waveform(16000, y[a:b])
            r.decode_stream(st)
            got = words(st.result.text)
            heard.append(st.result.text.strip())
            hit = set()
            for m in difflib.SequenceMatcher(a=want, b=got, autojunk=False).get_matching_blocks():
                hit |= set(range(m.a, m.a + m.size))
            miss.append(set(range(len(want))) - hit)
        both = sorted(miss[0] & miss[1])
        lost += len(both)
        print(f"[{i}] {'ok' if not both else 'LOST ' + str([want[k] for k in both])}   parakeet missed {[want[k] for k in sorted(miss[0])]}, whisper missed {[want[k] for k in sorted(miss[1])]}")
        if both:
            print("     heard:", *heard, sep="\n       ")
    print("OK: every word understood in the finished sound" if not lost else f"{lost} words not understood by either")
    sys.exit(1 if lost else 0)


if __name__ == "__main__":
    main(*sys.argv[1:])
