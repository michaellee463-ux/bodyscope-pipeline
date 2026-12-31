"""Quiet synthesised sound effects for a web3d episode: a splash, breaths, heartbeats, far fireworks.

An episode's make_sfx.py places them with the times in build/timeline.json and writes build/sfx.wav; audio.py mixes
that file under the voice when it exists. Everything is generated here from noise and sine waves (no samples), and
is deterministic.
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000


def band(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def low(x, hi, order=2):
    return sosfilt(butter(order, hi, btype="low", fs=SR, output="sos"), x)


def add(track, at, snd, gain=1.0, pan=0.0):
    a = int(round(at * SR))
    s = snd[max(0, -a):]
    a = max(0, a)
    s = s[: max(0, len(track) - a)]
    track[a:a + len(s), 0] += s * gain * (1 - max(0, pan))
    track[a:a + len(s), 1] += s * gain * (1 + min(0, pan))


def splash(seed=1, dur=1.7):
    """A body dropping into water: a hit, a wash of spray that darkens, then bubbles."""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = low(r.standard_normal(n), 240) * np.exp(-t * 9) * 5.0
    for lo_, hi_, d, g in ((300, 1200, 4.2, 1.5), (1200, 3800, 5.5, .8), (3800, 9000, 8.0, .35)):
        x += band(r.standard_normal(n), lo_, hi_) * np.exp(-t * d) * np.minimum(1, t / .012) * g
    for _ in range(46):                                      # bubbles: short rising chirps
        t0, f, d = .18 + r.random() * 1.1, 320 + r.random() * 900, .03 + r.random() * .05
        k = np.arange(int(d * 3 * SR)) / SR
        b = np.sin(2 * np.pi * (f * k + f * 2.2 * k * k)) * np.exp(-k / d) * np.minimum(1, k / .004)
        a = int(t0 * SR)
        z = min(n, a + len(b))
        x[a:z] += b[: z - a] * .16 * np.exp(-t0 * 1.1)
    x *= np.minimum(1, (dur - t) / .3)
    return (x / np.abs(x).max()).astype(np.float32)


def heartbeat(kind="lub"):
    """One heart sound, with enough 100-200 Hz in it to be heard on a phone."""
    t = np.arange(int(.22 * SR)) / SR
    f, d, g = (58, 17, 1.0) if kind == "lub" else (76, 25, .68)
    x = np.sin(2 * np.pi * (f + 40 * np.exp(-t * 45)) * t) * np.exp(-t * d)
    x += .55 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t * d * 1.5) + .22 * np.sin(2 * np.pi * f * 3.6 * t) * np.exp(-t * d * 2.2)
    return (x * np.minimum(1, t / .004) * g / 1.5).astype(np.float32)


def breath(vol, seed=2):
    """Air noise for a lung volume sampled at SR: brighter while it rises (in), darker while it falls (out)."""
    r = np.random.default_rng(seed)
    v = np.asarray(vol, dtype=np.float64)
    q = np.gradient(v) * SR                                  # liters a second
    q = low(q, 25, 1)
    n = len(v)
    inn, out = band(r.standard_normal(n), 900, 3600), band(r.standard_normal(n), 350, 1700)
    a = np.clip(np.abs(q) / 5.0, 0, 1.2) ** 1.4
    x = np.where(q > 0, inn * 1.0, out * 1.15) * a
    return x.astype(np.float32)


def firework(seed=3):
    """A burst far away: a soft thump and a little crackle."""
    r = np.random.default_rng(seed)
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    x = low(r.standard_normal(n), 150) * np.exp(-t * 6) * 6
    c = band(r.standard_normal(n), 2200, 6500) * (r.random(n) > .9985)
    x += np.convolve(c, np.exp(-np.arange(500) / 90), "same") * np.exp(-((t - .5) / .35) ** 2) * 2.5
    return (x / np.abs(x).max()).astype(np.float32)
