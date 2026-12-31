"""build/sfx.wav for this Short: the splash, the breaths at their measured rates, the heart speeding up, far fireworks.
The times are the same formulas as scene/main.js. Run after timeline.py and before audio.py."""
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
t = np.arange(int(round(TL["total"] * SR))) / SR
out = np.zeros((len(t), 2), np.float32)


def phase(keys):                                       # integral of a rate given as [(t, value), ...]
    v = np.interp(t, [k[0] for k in keys], [k[1] for k in keys])
    return np.cumsum(v) / SR


def shape(ph):
    f = ph - np.floor(ph)
    u = np.where(f < .42, f / .42, 1 - (f - .42) / .58)
    return .5 - .5 * np.cos(np.pi * u)


fade = lambda a, b, d=.12: np.clip((t - a) / d, 0, 1) * np.clip((b - t) / d, 0, 1)
sfx.add(out, .50, sfx.splash(), .20)
# breathing: 16 a minute at 0.88 liters, then 38 a minute at 2.29 liters
SW = at(3, "thirtyeight") - .15
ph = phase([(0, 16 / 60), (SW, 16 / 60), (SW + .25, 38 / 60), (99, 38 / 60)])
ph = ph - ph[int(SW * SR)] + .98
u = np.clip((t - SW + .1) / .45, 0, 1)
u = np.where(u < .5, 2 * u * u, 1 - 2 * (1 - u) ** 2)
br = sfx.breath((.883 + (2.292 - .883) * u) * shape(ph)) * fade(CUT[3], CUT[4] + 2.6, .25)
out += (br * .085)[:, None]
# the heart: 74 a minute, then 107
T5 = at(5, "when") - .05
ph = phase([(0, 74 / 60), (at(5, "seventyfour") + .3, 74 / 60), (at(5, "became") + .25, 107 / 60), (99, 107 / 60)])
for off, kind in ((.10, "lub"), (.30, "dub")):
    k = np.floor(ph - off)
    for i in np.nonzero(np.diff(k) > 0)[0]:
        if T5 - .1 < t[i] < CUT[6] + .05:
            sfx.add(out, t[i], sfx.heartbeat(kind), .30)
# fireworks behind the last question
for j, d in enumerate((0, .8, 1.7, 2.4, 3.1)):
    for n in range(4):
        s = CUT[10] - 3.9 + d + 3.6 * n
        if CUT[10] < s < TL["total"] - .5:
            sfx.add(out, s, sfx.firework(10 + j), .045, (-.4, .5, -.2, .3, -.5)[j])
sf.write(EP / "build" / "sfx.wav", out, SR, subtype="PCM_24")
print("sfx.wav", len(out) / SR, "s, peak", round(float(np.abs(out).max()), 3))
