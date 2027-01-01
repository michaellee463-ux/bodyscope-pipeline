"""build/sfx.wav for this Short: the eight hiccups the viewer counts, and three quiet sounds under the voice.
The hiccup times follow the same rule as HIC in scene/main.js: .30 s, then .40 s after the end of sentences
1, 3, 5, 6, 8, 10 and 13. The music stops for a moment at each one. Run after timeline.py and before audio.py."""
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
CUT = [0] + [l["start"] - .07 for l in L[1:]] + [TL["total"]]
AFTER = [1, 3, 5, 6, 8, 10, 13]
HIC = [.30] + [L[i]["end"] + .40 for i in AFTER]
SEED = [2, 3, 4, 7, 2, 4, 3, 7]      # the four versions that both sound taggers call "Hiccup" first
n = int(round(TL["total"] * SR))
out = np.zeros((n, 2), np.float32)
for h, s in zip(HIC, SEED):
    snd, lead = sfx.hiccup(s)
    sfx.add(out, h - lead, snd, .62)
# air rushing in, the fizz of the drink, bubbles around the tadpole: all far below the voice
t = np.arange(n) / SR
a, z = at(2, "air") - .1, at(3, "your")
u = np.clip((t - a) / (z - a), 0, 1)
out += (sfx.breath(1.5 * (.5 - .5 * np.cos(np.pi * u))) * .10)[:, None]
sfx.add(out, CUT[5], sfx.fizz(L[5]["end"] - CUT[5] + .1), .045)
sfx.add(out, CUT[9], sfx.bubbles(CUT[10] - CUT[9]), .035)
sf.write(EP / "build" / "sfx.wav", out, SR, subtype="PCM_24")
(EP / "build" / "music_gain.json").write_text(json.dumps([[round(h - .05, 3), round(h + .34, 3), 0.0] for h in HIC]))
(EP / "build" / "hiccups.json").write_text(json.dumps([round(h, 3) for h in HIC]))
print(len(HIC), "hiccups at", [round(h, 2) for h in HIC], "| peak", round(float(np.abs(out).max()), 3))
