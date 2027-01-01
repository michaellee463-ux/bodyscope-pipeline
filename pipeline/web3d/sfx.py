"""Quiet synthesised sound effects for a web3d episode: a splash, breaths, heartbeats, far fireworks.

An episode's make_sfx.py places them with the times in build/timeline.json and writes build/sfx.wav; audio.py mixes
that file under the voice when it exists. Everything is generated here from noise and sine waves (no samples), and
is deterministic.
"""
import numpy as np
from scipy.signal import butter, lfilter, sosfilt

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


def _res(x, f, bw):
    """One resonance of the mouth and throat (a formant)."""
    r, th = np.exp(-np.pi * bw / SR), 2 * np.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * np.cos(th), r * r], x)


def hiccup(seed=1, pitch=1.0, bump=.0):
    """A hiccup: a very short voiced breath in, cut off by the closing vocal cords (bump adds a low thump, but that
    makes it sound like a "plop"). The numbers were tuned (2027-01-01) until two AudioSet sound taggers called the
    result "Hiccup" first; seeds 2, 3, 4 and 7 score best (0.4 to 0.66)."""
    r = np.random.default_rng(seed)
    n = int(.052 * SR)
    u, t = np.arange(n) / n, np.arange(n) / SR
    f0 = (378 + (579 - 378) * u ** .85) * pitch              # the voice jumps up while the air rushes in
    f0 = f0 * (1 + .021 * np.convolve(r.standard_normal(n), np.ones(400) / 20, "same"))
    fr = np.cumsum(f0) / SR
    fr -= np.floor(fr)
    g = np.where(fr < .55, np.sin(np.pi * fr / .55) ** 2, 0)
    src = lfilter([.577], [1, -.423], np.diff(g, prepend=0) * 20)
    src /= np.abs(src).max() + 1e-9
    s = src + .755 * band(r.standard_normal(n), 600, 6000) * .5 * (.4 + .6 * g)
    k = 1.004
    y = _res(s, 284 * k, 90) * 6 + .8 * _res(s, 1622 * k, 130) * 9 + .5 * _res(s, 3097.5, 190) * 12 + .05 * s
    y = y * np.minimum(1, t / .0559) * np.minimum(1, (n - np.arange(n)) / (.00626 * SR))   # swells, then stops dead
    y /= np.abs(y).max() + 1e-9
    m = int(.1156 * SR)                                      # the gasp just before
    pre = band(r.standard_normal(m + 1), 500, 4500)[:m] * np.linspace(0, 1, m) ** 2
    x = np.concatenate([pre / (np.abs(pre).max() + 1e-9) * .087, y, np.zeros(int(.25 * SR))])
    tt = np.arange(len(x)) / SR - m / SR
    b = np.clip(tt + .035, 0, None)                          # the diaphragm pulls about 35 ms before the cords close
    x += bump * np.sin(2 * np.pi * (74 + 50 * np.exp(-b * 35)) * b) * np.exp(-b * 17) * np.minimum(1, b / .006)
    c = int(.22 * SR)
    ir = band(r.standard_normal(c) * np.exp(-np.arange(c) / SR * 26), 200, 5000)
    x = np.convolve(x, np.concatenate([[1], np.zeros(200), ir / np.sqrt((ir ** 2).sum()) * .23]))[:len(x)]
    return (x / np.abs(x).max()).astype(np.float32), m / SR  # the sound, and where the voiced part starts in it


def fizz(dur, seed=4):
    """Carbonated drink: thousands of tiny clicks."""
    r = np.random.default_rng(seed)
    n = int(dur * SR)
    x = band(r.standard_normal(n) * (r.random(n) > .996), 2500, 11000)
    x = x / (np.abs(x).max() + 1e-9) + .05 * band(r.standard_normal(n), 4000, 10000)
    return (x * np.clip(np.arange(n) / SR / .2, 0, 1) * np.clip((n - np.arange(n)) / SR / .3, 0, 1)).astype(np.float32)


def bubbles(dur, seed=5, rate=7):
    """Soft underwater bubbles."""
    r = np.random.default_rng(seed)
    x = np.zeros(int(dur * SR))
    for _ in range(int(dur * rate)):
        f, d, a = 240 + r.random() * 520, .03 + r.random() * .04, int(r.random() * (dur - .25) * SR)
        k = np.arange(int(d * 4 * SR)) / SR
        b = np.sin(2 * np.pi * (f * k + f * 1.6 * k * k)) * np.exp(-k / d) * np.minimum(1, k / .006) * (.4 + .6 * r.random())
        z = min(len(x), a + len(b))
        x[a:z] += b[:z - a]
    return (x / np.abs(x).max()).astype(np.float32)
