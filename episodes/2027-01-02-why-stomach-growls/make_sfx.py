"""build/sfx.wav for this Short: three stomach growls, two ringing bubbles (small = high, big = low) and quiet gurgling
under the voice. The times follow GROWL and PING in scene/main.js. Run after timeline.py and before audio.py.
The sounds are synthesised, not recordings; the bubble pitches (1,000 and 260 Hz) lie inside the range measured by
Liu 2010 (258.3 to 1,078 Hz)."""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "pipeline" / "web3d"))
import sfx  # noqa: E402

TL = json.loads((EP / "build" / "timeline.json").read_text())
L, SR = TL["lines"], sfx.SR
clean = lambda s: re.sub(r"[^a-z']", "", s.lower())
at = lambda i, w: next(x["t"] for x in L[i]["words"] if clean(x["w"]).startswith(clean(w)))
n = int(round(TL["total"] * SR))
out = np.zeros((n, 2), np.float32)
g = [sfx.growl(**p) for p in sfx.GROWLS]
big = [(.10, g[0], .62), (L[14]["end"] + .10, g[0], .62)]                 # before and after the voice: clearly audible
soft = [(L[12]["start"] - .09, g[1], .10), (at(4, "hard") - .1, g[2], .07), (at(5, "rolls") - .1, g[1], .07),
        (at(8, "during"), g[2], .10), (at(8, "twice"), g[0], .10), (at(11, "starts"), g[1], .09)]   # under the voice
for a, s, k in big + soft:
    s = s[:max(0, n - int(a * SR))].copy()
    f = min(len(s), int(.05 * SR))
    s[-f:] *= np.linspace(1, 0, f)
    sfx.add(out, a, s, k)
e = L[7]["end"]
for a, f, d, k in [(at(7, "high") - .05, 1000, .16, .05), (at(7, "low") - .05, 260, .40, .08),
                   (e + .10, 1000, .22, .30), (e + .24, 1060, .18, .22), (e + .48, 260, .55, .50)]:
    sfx.add(out, a, sfx.bubble(f, d), k)
sfx.add(out, at(6, "gas"), sfx.bubbles(L[6]["end"] - at(6, "gas")), .035)
sf.write(EP / "build" / "sfx.wav", out, SR, subtype="PCM_24")
(EP / "build" / "music_gain.json").write_text(json.dumps([[0, 1.3, .15], [round(e + .05, 3), round(e + .95, 3), .15], [round(L[14]["end"] + .06, 3), TL["total"], .15]]))
print("growls at", [round(a, 2) for a, _, _ in big + soft], "| peak", round(float(np.abs(out).max()), 3))
