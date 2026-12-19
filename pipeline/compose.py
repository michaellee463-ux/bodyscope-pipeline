"""2D compositor for BODYSCOPE: turns the 3D plates into the finished 1080x1920, 30 fps video.

  python pipeline/compose.py <episode_dir>            -> <episode_dir>/video.mp4
  python pipeline/compose.py <episode_dir> --preview  -> build/contact.jpg (12 frames) and no video

Reads  spec.json, build/timings.json, build/audio_qc.json, build/mix.wav, build/shots/<id>/*
Every sentence names a shot. Consecutive sentences with the same shot form one segment; the camera
(zoom/pan over the plate) runs across the segment. Effects ("fx" in spec.json) are timed by sentence
index: {"type": ..., "span": [first_sentence, last_sentence], ...}. Types:
  title   big hook text at the top                      text
  mover   the swallowed object travelling a path        path, from, to, sprite ("pill"|"gum"|"glow")
  stream  particles flowing along a path                path, from, to, n, period, grow
  burst   particles spreading from an anchor            anchor, n, radius
  pulse   spotlight on the shot's glow objects          strength, dim, period
  spot    glowing dots with ripples at anchors          anchors, stagger
  label   text with a leader line to an anchor          anchor, text, dx, dy
  villi   magnifier inset of intestinal villi           anchor, x, y, r, text
  endcard closing text + model credit                   text, credit
Optional on any fx: t0/t1 (seconds added to the start/end), hold (run to the end of the segment), color.
"""
import json
import math
import random
import re
import subprocess
import sys
from pathlib import Path

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FMT = "short"                # "long" = 16:9 long-form (set_format)
ROOT = Path(__file__).resolve().parent.parent
FONT = str(ROOT / "assets" / "fonts" / "ArchivoBlack-Regular.ttf")
ACCENT = (255, 205, 70)      # RGB, the "drug" colour and caption highlight
CYAN = (120, 225, 255)
XFADE = 8                    # frames of dissolve between segments
CAP_Y, CAP_X, CAP_W = 1385, 520, 830   # caption block centre and max width (clear of the Shorts buttons)
CAP_SIZE, LABEL_TOP = 86, 230


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def bgr(rgb):
    return (rgb[2], rgb[1], rgb[0])


# ------------------------------------------------------------------ sprites
_fonts, _text, _glow = {}, {}, {}


def font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(FONT, size)
    return _fonts[size]


def words_of(text):
    out, acc = [], False
    for tok in text.split():
        if tok.startswith("*"):
            acc = True
        flag = acc
        if "*" in tok[1:]:
            acc = False
        out.append((tok.replace("*", ""), flag))
    return out


def text_sprite(text, size, max_w, fill=(255, 255, 255), accent=ACCENT, stroke=9, box=None):
    """RGBA text block as a BGRA array. *word* = accent colour, \\n = forced line break."""
    key = (text, size, max_w, fill, accent, stroke, box)
    if key in _text:
        return _text[key]
    f = font(size)
    space = f.getlength(" ")
    lines = []
    for raw in text.split("\n"):
        cur, cur_w = [], 0.0
        for w, a in words_of(raw):
            ww = f.getlength(w)
            if cur and cur_w + space + ww > max_w:
                lines.append((cur, cur_w)); cur, cur_w = [], 0.0
            cur_w += (space if cur else 0) + ww
            cur.append((w, a, ww))
        lines.append((cur, cur_w))
    lh = int(size * 1.14)
    pad = stroke + (22 if box else 8)
    cw = int(max(lw for _, lw in lines)) + 2 * pad
    ch = lh * len(lines) + 2 * pad
    img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if box:
        d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=22, fill=box)
    for i, (ws, lw) in enumerate(lines):
        x = (cw - lw) / 2
        y = pad + i * lh - size * 0.08
        for w, a, ww in ws:
            d.text((x, y), w, font=f, fill=(accent if a else fill) + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += ww + space
    arr = np.array(img)[..., [2, 1, 0, 3]].copy()
    _text[key] = arr
    return arr


def blit(frame, spr, cx, cy, opacity=1.0):
    h, w = spr.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb or opacity <= 0:
        return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
    a = s[..., 3:4].astype(np.float32) * (opacity / 255.0)
    roi = frame[ya:yb, xa:xb]
    roi[:] = (roi * (1 - a) + s[..., :3] * a).astype(np.uint8)


def glow(frame, cx, cy, radius, rgb, strength=1.0):
    """Additive soft dot."""
    radius = max(3, int(radius))
    if strength <= 0.01:
        return
    key = (radius, rgb)
    if key not in _glow:
        n = radius * 2 + 1
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        d = np.sqrt((xx - radius) ** 2 + (yy - radius) ** 2) / radius
        fall = np.clip(1 - d, 0, 1) ** 2.2
        core = np.clip(1 - d / 0.28, 0, 1)
        m = np.clip(fall * 0.85 + core, 0, 1)[..., None]
        _glow[key] = m * np.array(bgr(rgb), np.float32) + core[..., None] * 90
    spr = _glow[key]
    n = spr.shape[0]
    x0, y0 = int(round(cx)) - radius, int(round(cy)) - radius
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + n), min(H, y0 + n)
    if xa >= xb or ya >= yb:
        return
    part = np.clip(spr[ya - y0:yb - y0, xa - x0:xb - x0] * min(1.0, strength), 0, 255).astype(np.uint8)
    roi = frame[ya:yb, xa:xb]
    cv2.add(roi, part, dst=roi)


def ring(frame, cx, cy, r, rgb, strength, thick=4):
    r = int(r)
    if r < 2 or strength <= 0.02:
        return
    n = r * 2 + thick * 2 + 4
    x0, y0 = int(cx) - n // 2, int(cy) - n // 2
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + n), min(H, y0 + n)
    if xa >= xb or ya >= yb:
        return
    can = np.zeros((n, n, 3), np.uint8)
    cv2.circle(can, (n // 2, n // 2), r, tuple(int(c * strength) for c in bgr(rgb)), thick, cv2.LINE_AA)
    roi = frame[ya:yb, xa:xb]
    cv2.add(roi, can[ya - y0:yb - y0, xa - x0:xb - x0], dst=roi)


def make_pill(length=128):
    """Two-tone capsule, BGRA, drawn along +x."""
    s = 4
    L, T = length * s, int(length * 0.42) * s
    img = Image.new("RGBA", (L + 8 * s, T + 8 * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    o = 4 * s
    d.rounded_rectangle([o, o, o + L, o + T], radius=T // 2, fill=(250, 250, 250, 255), outline=(20, 20, 30, 255), width=2 * s)
    half = Image.new("RGBA", img.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(half)
    hd.rounded_rectangle([o, o, o + L, o + T], radius=T // 2, fill=ACCENT + (255,), outline=(20, 20, 30, 255), width=2 * s)
    half = half.crop((o + L // 2, 0, img.size[0], img.size[1]))
    img.paste(half, (o + L // 2, 0), half)
    d.rounded_rectangle([o + L * 0.12, o + T * 0.2, o + L * 0.88, o + T * 0.34], radius=T // 8, fill=(255, 255, 255, 150))
    img = img.resize((img.size[0] // s, img.size[1] // s), Image.LANCZOS)
    n = int(math.hypot(*img.size)) + 4
    can = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    can.paste(img, ((n - img.size[0]) // 2, (n - img.size[1]) // 2))
    return np.array(can)[..., [2, 1, 0, 3]].copy()


PILL = make_pill()


def make_gum(size=110):
    """Chewed-gum wad: a lumpy pink blob, BGRA (sprite "gum")."""
    s = 4
    n = size * s
    img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    pts = []
    for k in range(14):
        a = 2 * math.pi * k / 14
        r = n * (0.34 + 0.07 * math.sin(3 * a + 0.6) + 0.04 * math.cos(5 * a))
        pts.append((n / 2 + r * math.cos(a), n / 2 + r * 0.78 * math.sin(a)))
    d.polygon(pts, fill=(255, 120, 185, 255), outline=(60, 15, 40, 255), width=2 * s)
    d.ellipse([n * 0.3, n * 0.32, n * 0.55, n * 0.42], fill=(255, 205, 230, 170))
    img = img.resize((size, size), Image.LANCZOS)
    return np.array(img)[..., [2, 1, 0, 3]].copy()


GUM = make_gum()


def rotated(spr, deg, scale=1.0):
    n = spr.shape[0]
    M = cv2.getRotationMatrix2D((n / 2, n / 2), deg, scale)
    return cv2.warpAffine(spr, M, (n, n), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


# ------------------------------------------------------------------ episode data
def load(ep):
    b = ep / "build"
    spec = json.loads((ep / "spec.json").read_text())
    tim = json.loads((b / "timings.json").read_text())["sentences"]
    dur = json.loads((b / "audio_qc.json").read_text())["duration"]
    starts = [s["start"] for s in tim] + [dur]
    # A group = consecutive sentences on the same shot (they share the plate and the fx).
    # A sentence with its own "cam" starts a new camera move inside the group (a punch-in cut).
    segs = []
    for i, s in enumerate(spec["sentences"]):
        new_group = not segs or segs[-1]["shot"] != s["shot"]
        if new_group or "cam" in s:
            segs.append({"shot": s["shot"], "i0": i, "i1": i, "g0": i if new_group else segs[-1]["g0"],
                         "fx": [] if new_group else segs[-1]["fx"], "cam": s.get("cam")})
        else:
            segs[-1]["i1"] = i
    for g in segs:
        g["t0"], g["t1"] = starts[g["i0"]], starts[g["i1"] + 1]
        sh = spec["shots"][g["shot"]]
        g["plate"] = sh.get("same_as", g["shot"])
        g["cam"] = g["cam"] or sh.get("cam", {})
    for g in segs:
        g["gt1"] = max(x["t1"] for x in segs if x["g0"] == g["g0"])
    for fx in spec.get("fx", []):
        a, z = fx["span"]
        g = next(g for g in segs if g["i0"] <= a <= g["i1"])
        fx["_t0"] = starts[a] + fx.get("t0", 0.0)
        fx["_t1"] = (g["gt1"] if fx.get("hold") else starts[min(z, len(tim) - 1) + 1]) + fx.get("t1", 0.0)
        g["fx"].append(fx)
    # caption chunks start with their first spoken word: measured times from <episode>/caption_times.json
    # (pipeline/caption_asr.py, used only while the sentence still has the length it was measured at), else the
    # estimate from pipeline/align.py; a sentence without "cap_t" spreads its chunks by their length in letters
    try:
        import align
        mf = ep / "caption_times.json"
        measured = json.loads(mf.read_text())["sentences"] if mf.exists() else {}
        used = 0
        for s, ct in zip(tim, align.caption_starts(ep, spec, tim, chunks, 5 if FMT == "long" else 3)):
            m = measured.get(str(s["i"]))
            if m and ct and len(m["at"]) == len(ct) and abs(m["len"] - (s["end"] - s["start"])) < 0.02:
                s["cap_t"] = [round(s["start"] + x, 3) for x in m["at"]]
                used += 1
            elif ct:
                s["cap_t"] = ct
            for j in range(1, len(s.get("cap_t", []))):   # every chunk stays up at least 0.3 s
                s["cap_t"][j] = round(max(s["cap_t"][j], s["cap_t"][j - 1] + 0.3), 3)
        print(f"captions: {sum('cap_t' in s for s in tim)}/{len(tim)} sentences timed to the voice ({used} measured)")
    except Exception as e:                                # never block a build on caption timing
        print("caption alignment skipped:", repr(e))
    return spec, tim, dur, starts, segs


_plates = {}


def plate(ep, pid):
    if pid not in _plates:
        d = ep / "build" / "shots" / pid
        base = cv2.imread(str(d / "base.png"), cv2.IMREAD_COLOR)
        if base is None:
            raise SystemExit(f"COMPOSE ERROR: missing plate {d/'base.png'}")
        g = cv2.imread(str(d / "glow.png"), cv2.IMREAD_COLOR) if (d / "glow.png").exists() else None
        # 16-sample plates carry fine speckle in the see-through bones; an edge-keeping smooth removes it
        # (cleaner picture, and the MP4 comes out about half the size)
        base = cv2.bilateralFilter(base, 7, 28, 7)
        if g is not None:
            g = cv2.bilateralFilter(g, 7, 28, 7)
        _plates[pid] = (base, g, json.loads((d / "meta.json").read_text()))
    return _plates[pid]


def path_at(pts, f):
    f = min(1.0, max(0.0, f)) * (len(pts) - 1)
    i = min(len(pts) - 2, int(f))
    t = f - i
    return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t)


def env(fx, t, fo=0.3):
    fi = fx.get("fade_in", 0.25)
    fo = fx.get("fade_out", fo)
    if t < fx["_t0"] or t > fx["_t1"]:
        return 0.0
    return max(0.0, min(1.0, (t - fx["_t0"]) / fi if fi > 0 else 1.0,
                        (fx["_t1"] - t) / fo if fo > 0 else 1.0))


def bean(frame, cx, cy, size, rgb, strength, flip=False):
    """Soft kidney-shaped light (a stand-in where the atlas model cannot be used)."""
    # size = half the kidney's height on screen. A real kidney is 10-12 cm long (about T12 to L3) and
    # 5-7 cm wide, with the hollow side (hilum) facing the spine; draw it that big, never as a dot.
    n = int(size * 3) | 1
    can = np.zeros((n, n, 3), np.uint8)
    full = tuple(int(c * min(1.0, strength)) for c in bgr(rgb))
    fill = tuple(int(c * 0.5) for c in full)
    tilt = -12 if flip else 12
    axes = (int(size * 0.52), int(size))
    cv2.ellipse(can, (n // 2, n // 2), axes, tilt, 0, 360, fill, -1, cv2.LINE_AA)
    cv2.ellipse(can, (n // 2, n // 2), axes, tilt, 0, 360, full, max(3, int(size * 0.05)), cv2.LINE_AA)
    cut_x = n // 2 + int(size * (0.62 if flip else -0.62))
    cv2.circle(can, (cut_x, n // 2), int(size * 0.36), (0, 0, 0), -1, cv2.LINE_AA)
    can = cv2.GaussianBlur(can, (0, 0), max(2.0, size * 0.035))
    x0, y0 = int(cx) - n // 2, int(cy) - n // 2
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + n), min(H, y0 + n)
    if xa < xb and ya < yb:
        roi = frame[ya:yb, xa:xb]
        cv2.add(roi, can[ya - y0:yb - y0, xa - x0:xb - x0], dst=roi)


# ------------------------------------------------------------------ drawn diagrams (illustrations)
# These are hand-drawn schematics, not atlas anatomy. Every spec that uses them marks them
# "ILLUSTRATION" on screen, because they are stylised and not to scale.
SPIKE_A = (90, 205, 255)     # the spike that grabs the cell's sugar (RGB)
SPIKE_B = (120, 255, 170)    # the spike that cuts sugars
GENES = (255, 205, 70)
MEMBR = (235, 150, 165)


def draw_virion(can, t, R):
    """One flu virus particle: envelope, two kinds of surface spike, eight gene segments (1 + 7)."""
    n = can.shape[0]
    c = n // 2
    env = int(R * 0.52)
    spin = t * 9.0
    tip = max(3, int(R * 0.05))
    for k in range(28):
        a = math.radians(spin + k * 360 / 28)
        ca, sa = math.cos(a), math.sin(a)
        x0, y0 = c + env * ca, c + env * sa
        L = R * 0.19
        x1, y1 = c + (env + L) * ca, c + (env + L) * sa
        cut = k % 4 == 3
        col = (*bgr(SPIKE_B if cut else SPIKE_A), 255)
        cv2.line(can, (int(x0), int(y0)), (int(x1), int(y1)), col, max(2, int(R * 0.022)), cv2.LINE_AA)
        if cut:
            cv2.circle(can, (int(x1), int(y1)), tip, col, -1, cv2.LINE_AA)
        else:
            w = R * 0.045
            pts = np.array([[x1 + w * -sa, y1 + w * ca], [x1 + w * sa, y1 - w * ca],
                            [x1 + L * 0.42 * ca, y1 + L * 0.42 * sa]], np.int32)
            cv2.fillConvexPoly(can, pts, col, cv2.LINE_AA)
    cv2.circle(can, (c, c), env, (62, 42, 30, 255), -1, cv2.LINE_AA)
    cv2.circle(can, (c, c), env, (*bgr(MEMBR), 255), max(2, int(R * 0.022)), cv2.LINE_AA)
    cv2.circle(can, (c, c), int(env * 0.88), (*bgr(MEMBR), 110), max(1, int(R * 0.012)), cv2.LINE_AA)
    # 1 + 7: one segment in the middle, seven around. The strands are kept short and spaced so that all
    # EIGHT stay visibly separate (fact-check 2026-12-07: with longer strands the top one touched the
    # middle one and only seven could be counted under a label that says eight).
    for k in range(8):
        if k == 0:
            gx, gy, ln = c, c, env * 0.42
        else:
            a = math.radians(k * 360 / 7 - 90)
            gx, gy = c + env * 0.64 * math.cos(a), c + env * 0.64 * math.sin(a)
            ln = env * 0.34
        wob = 0.3 * math.sin(t * 1.6 + k)
        pts = []
        for i in range(13):                               # one gene segment: a short coiled strand
            f = i / 12 - 0.5
            pts.append([gx + math.sin(f * 9.5 + wob) * env * 0.07, gy + f * ln])
        cv2.polylines(can, [np.array(pts, np.int32)], False, (*bgr(GENES), 255),
                      max(2, int(R * 0.030)), cv2.LINE_AA)


def draw_cell(can, t, R):
    """An airway lining cell being used to make copies: virus in, nucleus, new copies budding out."""
    n = can.shape[0]
    c = n // 2
    cx, cy = c, c + int(R * 0.14)
    ax, by = int(R * 0.72), int(R * 0.52)
    cv2.ellipse(can, (cx, cy), (ax, by), 0, 0, 360, (78, 54, 44, 255), -1, cv2.LINE_AA)
    cv2.ellipse(can, (cx, cy), (ax, by), 0, 0, 360, (*bgr(MEMBR), 255), max(2, int(R * 0.024)), cv2.LINE_AA)
    for k in range(13):                                   # sugars on the cell surface (what a spike grabs)
        a = math.radians(-170 + k * 14)
        px, py = cx + ax * math.cos(a), cy + by * math.sin(a)
        cv2.circle(can, (int(px), int(py)), max(2, int(R * 0.022)), (*bgr((255, 240, 180)), 255), -1, cv2.LINE_AA)
    nx, ny, nr = cx - int(R * 0.18), cy + int(R * 0.06), int(R * 0.24)
    cv2.circle(can, (nx, ny), nr, (52, 30, 24, 255), -1, cv2.LINE_AA)
    cv2.circle(can, (nx, ny), nr, (*bgr((190, 160, 255)), 255), max(2, int(R * 0.02)), cv2.LINE_AA)
    for k in range(4):
        a = math.radians(t * 22 + k * 90)
        gx, gy = nx + nr * 0.5 * math.cos(a), ny + nr * 0.5 * math.sin(a)
        cv2.circle(can, (int(gx), int(gy)), max(2, int(R * 0.025)), (*bgr(GENES), 255), -1, cv2.LINE_AA)
    for k in range(5):                                    # fresh parts moving from the nucleus to the surface
        q = (t / 2.6 + k / 5) % 1.0
        a = math.radians(-60 + k * 26)
        px = nx + (cx + ax * 0.82 * math.cos(a) - nx) * q
        py = ny + (cy + by * 0.82 * math.sin(a) - ny) * q
        cv2.circle(can, (int(px), int(py)), max(2, int(R * 0.022)),
                   (*bgr(GENES), int(230 * (1 - q) ** 0.6)), -1, cv2.LINE_AA)
    p = (t / 3.4) % 1.0
    road = [(c - R * 0.62, c - R * 0.72), (cx - ax * 0.55, cy - by * 0.80), (nx - nr * 0.8, ny - nr * 0.8)]
    if p < 0.5:                                           # one virus arriving and being taken inside
        u = smooth(p / 0.5) * (len(road) - 1)
        i = min(len(road) - 2, int(u))
        f = u - i
        vx = road[i][0] + (road[i + 1][0] - road[i][0]) * f
        vy = road[i][1] + (road[i + 1][1] - road[i][1]) * f
        cv2.circle(can, (int(vx), int(vy)), max(4, int(R * 0.07)), (*bgr(SPIKE_A), 255), -1, cv2.LINE_AA)
        for k in range(8):                                # its spikes
            a = math.radians(k * 45 + t * 60)
            cv2.line(can, (int(vx), int(vy)),
                     (int(vx + R * 0.105 * math.cos(a)), int(vy + R * 0.105 * math.sin(a))),
                     (*bgr(SPIKE_A), 255), max(1, int(R * 0.016)), cv2.LINE_AA)
    for k in range(3):                                    # new copies budding off the far side
        q = (p + 0.55 + k * 0.17) % 1.0
        if q > 0.55:
            continue
        a = math.radians(-34 + k * 34)
        ca, sa = math.cos(a), math.sin(a)
        d = 1.0 + smooth(q / 0.55) * 0.42
        bx, byy = cx + ax * ca * d, cy + by * sa * d
        fade = int(255 * (1 - smooth(max(0.0, (q - 0.32) / 0.23))))
        cv2.circle(can, (int(bx), int(byy)), max(3, int(R * 0.055)), (*bgr(SPIKE_A), fade), -1, cv2.LINE_AA)
        for j in range(6):
            aa = math.radians(j * 60 + t * 50)
            cv2.line(can, (int(bx), int(byy)),
                     (int(bx + R * 0.085 * math.cos(aa)), int(byy + R * 0.085 * math.sin(aa))),
                     (*bgr(SPIKE_A), fade), max(1, int(R * 0.014)), cv2.LINE_AA)


# ------------------------------------------------------------------ one segment frame
def draw_segment(ep, g, t):
    base, gplate, meta = plate(ep, g["plate"])
    PH, PW = base.shape[:2]
    cam = g["cam"]
    z0, z1 = cam.get("z", [1.0, 1.08])
    c0 = cam.get("c0", [0.5, 0.5]); c1 = cam.get("c1", c0)
    u = smooth((t - g["t0"]) / max(1e-6, g["t1"] - g["t0"]))
    z = z0 + (z1 - z0) * u
    w, h = PW / z, PH / z
    x0 = min(PW - w, max(0.0, (c0[0] + (c1[0] - c0[0]) * u) * PW - w / 2))
    y0 = min(PH - h, max(0.0, (c0[1] + (c1[1] - c0[1]) * u) * PH - h / 2))
    s = W / w
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    interp = cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR
    frame = cv2.warpAffine(base, M, (W, H), flags=interp)

    def P(p):
        return ((p[0] * PW - x0) * s, (p[1] * PH - y0) * s)

    for fx in g["fx"]:
        e = env(fx, t)
        if e <= 0:
            continue
        kind = fx["type"]
        col = tuple(fx.get("color", ACCENT))
        uu = (t - fx["_t0"]) / max(1e-6, fx["_t1"] - fx["_t0"])
        if kind == "pulse" and gplate is not None:
            # spotlight: dim the whole plate, then add the glow layer back so the organ in focus keeps its
            # brightness and breathes while everything else steps back (adding light alone clips to white)
            k = fx.get("strength", 0.6) * e * (0.62 + 0.38 * math.sin(2 * math.pi * t / fx.get("period", 1.6)))
            gl = cv2.warpAffine(gplate, M, (W, H), flags=interp)
            frame = cv2.addWeighted(frame, 1.0 - fx.get("dim", 0.42) * e, gl, k, 0)
        elif kind == "stream":
            pts = meta["paths"][fx["path"]]
            a, bfrac = fx.get("from", 0.0), fx.get("to", 1.0)
            n, period = fx.get("n", 14), fx.get("period", 2.4)
            reach = smooth(uu / fx.get("grow", 0.6)) if fx.get("grow", 0.6) > 0 else 1.0
            for k in range(n):
                ph = (t / period + k / n) % 1.0
                x, y = P(path_at(pts, a + (bfrac - a) * ph * reach))
                glow(frame, x, y, fx.get("size", 15) * (0.8 + 0.4 * ((k * 7) % 5) / 4), col, e * math.sin(math.pi * ph) ** 0.6)
        elif kind == "mover":
            pts = meta["paths"][fx["path"]]
            f = fx.get("from", 0.0) + (fx.get("to", 1.0) - fx.get("from", 0.0)) * smooth(uu)
            x, y = P(path_at(pts, f))
            for k in range(1, 7):
                tx, ty = P(path_at(pts, f - 0.012 * k))
                glow(frame, tx, ty, 26 - 3 * k, col, e * (0.5 - 0.07 * k))
            glow(frame, x, y, fx.get("halo", 95), col, e * 0.75)
            if fx.get("sprite", "pill") == "pill":
                x2, y2 = P(path_at(pts, min(1.0, f + 0.01)))
                x1, y1 = P(path_at(pts, max(0.0, f - 0.01)))
                ang = -math.degrees(math.atan2(y2 - y1, x2 - x1)) if (x2, y2) != (x1, y1) else 0
                blit(frame, rotated(PILL, ang, fx.get("size", 1.0)), x, y, e)
            elif fx.get("sprite") == "gum":
                blit(frame, rotated(GUM, 8 * math.sin(t * 2.0), fx.get("size", 1.0)), x, y, e)
            else:
                glow(frame, x, y, 34 * fx.get("size", 1.0), (255, 255, 255), e)
        elif kind == "burst":
            cx, cy = P(meta["anchors"][fx["anchor"]])
            rnd = random.Random(fx.get("seed", 7))
            R = fx.get("radius", 110) * s
            for k in range(fx.get("n", 26)):
                ang, rr, sp = rnd.uniform(0, 6.283), rnd.uniform(0.25, 1.0), rnd.uniform(0.6, 1.4)
                d = R * rr * smooth(min(1.0, uu * 1.6 * sp))
                wob = 6 * math.sin(t * 3 * sp + k)
                glow(frame, cx + math.cos(ang) * d + wob, cy + math.sin(ang) * d * 0.8 + wob, fx.get("size", 14) * (0.7 + 0.7 * rr), col, e * 0.9)
        elif kind == "spot":
            for j, name in enumerate(fx["anchors"]):
                tj = t - fx["_t0"] - j * fx.get("stagger", 0.0)
                if tj < 0:
                    continue
                x, y = P(meta["anchors"][name])
                k = min(1.0, tj / 0.2)
                if fx.get("bean"):
                    bean(frame, x + fx.get("dx", 0) * (1 if j % 2 == 0 else -1), y + fx.get("dy", 0), fx.get("size", 46) * s, col,
                         e * k * (0.8 + 0.2 * math.sin(5 * tj)), flip=(j % 2 == 1))
                    continue
                glow(frame, x, y, fx.get("size", 46), col, e * k * (0.75 + 0.25 * math.sin(6 * tj)))
                rp = (tj % 1.3) / 1.3
                ring(frame, x, y, 14 + 70 * rp, col, e * (1 - rp))
        elif kind == "label":
            ax, ay = P(meta["anchors"][fx["anchor"]])
            ax, ay = ax + fx.get("adx", 0), ay + fx.get("ady", 0)   # nudge the pointer end (screen px)
            lx, ly = ax + fx.get("dx", 0), ay + fx.get("dy", -160)
            spr = text_sprite(fx["text"], fx.get("size", 44), fx.get("max_w", 640), stroke=4, box=(8, 16, 38, 215))
            lx = min(W - spr.shape[1] / 2 - 24, max(spr.shape[1] / 2 + 24, lx))   # keep the box on screen
            ly = min(CAP_Y - (110 if FMT == "long" else 190), max(LABEL_TOP, ly))   # clear of the top bar and captions
            if e > 0.35:
                cv2.line(frame, (int(ax), int(ay)), (int(lx), int(ly)), bgr(CYAN), 3, cv2.LINE_AA)
                cv2.circle(frame, (int(ax), int(ay)), 9, bgr(CYAN), -1, cv2.LINE_AA)
            blit(frame, spr, lx, ly, e)
        elif kind == "villi":
            # magnifier inset: the finger-like villi of the small-intestine lining taking up particles
            cx, cy, R = fx.get("x", 760), fx.get("y", 600), fx.get("r", 200)
            ax, ay = P(meta["anchors"][fx["anchor"]])
            if e > 0.35:
                cv2.line(frame, (int(ax), int(ay)), (int(cx), int(cy)), bgr(CYAN), 3, cv2.LINE_AA)
                cv2.circle(frame, (int(ax), int(ay)), 9, bgr(CYAN), -1, cv2.LINE_AA)
            n = 2 * R + 12
            c = n // 2
            can = np.zeros((n, n, 4), np.uint8)
            cv2.circle(can, (c, c), R, (52, 24, 10, 255), -1, cv2.LINE_AA)
            for k in range(6):
                x = c - R + 44 + k * (2 * R - 88) / 5
                sway = 9 * math.sin(t * 2.2 + k * 0.9)
                top = c - 30 - 26 * math.sin(k * 1.7)
                for thick, colr in ((52, (120, 120, 225, 255)), (30, (160, 170, 250, 255))):
                    cv2.line(can, (int(x), c + R), (int(x + sway), int(top)), colr, thick, cv2.LINE_AA)
            for j in range(16):
                ph = (t * 0.5 + j / 16) % 1.0
                x = c - R + 34 + (j * 53) % (2 * R - 68)
                y = c - R + 24 + ph * R * 1.15
                f = int(255 * (1 - ph) ** 0.7)
                cv2.circle(can, (int(x), int(y)), 8, (int(70 * f / 255), int(205 * f / 255), f, 255), -1, cv2.LINE_AA)
            mask = np.zeros((n, n), np.uint8)
            cv2.circle(mask, (c, c), R, 255, -1, cv2.LINE_AA)
            can[..., 3] = mask
            cv2.circle(can, (c, c), R, (255, 225, 120, 255), 6, cv2.LINE_AA)
            blit(frame, can, cx, cy, e)
            if fx.get("text"):
                blit(frame, text_sprite(fx["text"], 38, 460, stroke=4, box=(8, 16, 38, 215)), cx, cy + R + 52, e)
        elif kind == "diagram":
            # A drawn diagram in a circular inset, clearly marked as an illustration (never atlas anatomy):
            # "virion" = one flu virus particle, "cell" = an airway cell being used to make copies.
            cx, cy, R = fx.get("x", 540), fx.get("y", 640), fx.get("r", 230)
            if fx.get("anchor"):
                ax, ay = P(meta["anchors"][fx["anchor"]])
                if e > 0.35:
                    cv2.line(frame, (int(ax), int(ay)), (int(cx), int(cy)), bgr(CYAN), 3, cv2.LINE_AA)
                    cv2.circle(frame, (int(ax), int(ay)), 9, bgr(CYAN), -1, cv2.LINE_AA)
            n = 2 * R + 12
            can = np.zeros((n, n, 4), np.uint8)
            cv2.circle(can, (n // 2, n // 2), R, (26, 16, 8, 255), -1, cv2.LINE_AA)
            (draw_cell if fx.get("kind") == "cell" else draw_virion)(can, t, R)
            mask = np.zeros((n, n), np.uint8)
            cv2.circle(mask, (n // 2, n // 2), R, 255, -1, cv2.LINE_AA)
            can[..., 3] = np.minimum(can[..., 3], mask)
            cv2.circle(can, (n // 2, n // 2), R, (255, 225, 120, 255), 6, cv2.LINE_AA)
            blit(frame, can, cx, cy, e)
            for lab in fx.get("labels", []):
                blit(frame, text_sprite(lab["text"], lab.get("size", 32), lab.get("max_w", 330), stroke=3,
                                        box=(8, 16, 38, 230)), cx + lab.get("dx", 0), cy + lab.get("dy", 0), e)
            if fx.get("text"):
                blit(frame, text_sprite(fx["text"], 34, 560, stroke=4, box=(8, 16, 38, 215)), cx, cy + R + 46, e)
        elif kind == "title":
            band = np.zeros((1, 1, 3), np.uint8)
            y1 = fx.get("y", 330)
            roi = frame[0:y1 + 260]
            ramp = np.linspace(0.62 * e, 0, roi.shape[0], dtype=np.float32)[:, None, None]
            roi[:] = (roi * (1 - ramp)).astype(np.uint8)
            blit(frame, text_sprite(fx["text"], fx.get("size", 78), fx.get("max_w", 960), stroke=10), fx.get("x", W / 2), y1, e)
        elif kind == "endcard":
            frame[:] = (frame * (1 - 0.45 * e)).astype(np.uint8)
            blit(frame, text_sprite(fx["text"], fx.get("size", 96), fx.get("max_w", 940), stroke=11), W / 2, fx.get("y", 760), e)
            if fx.get("credit"):
                blit(frame, text_sprite(fx["credit"], 30, 1400 if FMT == "long" else 900, fill=(205, 215, 235), stroke=3),
                     W / 2, fx.get("credit_y", 890 if FMT == "long" else 1700), e)
        elif kind == "panel":
            frame = draw_panel(frame, fx, t, e, uu, P, meta)
        elif kind == "chapter":
            spr = text_sprite(fx["text"], fx.get("size", 34), 1100, fill=(255, 255, 255), stroke=3, box=(70, 30, 12, 225))
            blit(frame, spr, 48 + spr.shape[1] / 2, 64, e)
        elif kind == "bigtext":
            spr = text_sprite(fx["text"], fx.get("size", 64), fx.get("max_w", 900), stroke=fx.get("stroke", 7),
                              box=(8, 16, 38, 215) if fx.get("box", True) else None)
            blit(frame, spr, fx.get("x", W / 2), fx.get("y", H / 2), e)
        elif kind == "count":
            k = smooth((t - fx["_t0"]) / fx.get("dur", 1.6))
            v = fx["value"] * k
            txt = fx.get("fmt", "{:,.0f}").format(v)
            spr = text_sprite(fx.get("prefix", "") + txt + fx.get("suffix", ""), fx.get("size", 70), fx.get("max_w", 1000),
                              stroke=7, box=(8, 16, 38, 215))
            blit(frame, spr, fx.get("x", W / 2), fx.get("y", H / 2), e)
    return frame


def chunks(text, n=3):
    """Caption chunks: split on ' | ' if present, else groups of up to n words (never orphan one word)."""
    if "|" in text:
        return [c.strip() for c in text.split("|") if c.strip()]
    ws = text.split()
    out = [" ".join(ws[i:i + n]) for i in range(0, len(ws), n)]
    if len(out) > 1 and len(out[-1].split()) == 1:
        last = out.pop()
        out[-1] += " " + last
    return out


def caption(frame, spec, tim, t):
    for i, s in enumerate(tim):
        if s["start"] <= t < s["end"] + 0.12:
            cap = spec["sentences"][i].get("caption")
            if cap is not None and not cap.strip():
                return                                    # blank caption: spoken, shown by an end card instead
            cs = chunks(cap or spec["sentences"][i]["say"], 5 if FMT == "long" else 3)
            ct = s.get("cap_t")
            if ct and len(ct) == len(cs):                 # aligned to the voice: each chunk starts with its first word
                k = max([j for j in range(len(cs)) if ct[j] <= t] or [0])
                spr = text_sprite(cs[k].upper(), CAP_SIZE, CAP_W, stroke=9 if FMT != "long" else 7)
                blit(frame, spr, CAP_X, CAP_Y, min(1.0, 0.35 + max(0.0, t - ct[k]) / 0.07))
                return
            lens = [len(re.sub(r"[*]", "", c)) + 2 for c in cs]
            tot = float(sum(lens))
            u = (t - s["start"]) / max(1e-6, s["end"] - s["start"])
            acc = 0.0
            for c, ln in zip(cs, lens):
                if u < (acc + ln) / tot or c is cs[-1]:
                    local = (u - acc / tot) * (s["end"] - s["start"])
                    spr = text_sprite(c.upper(), CAP_SIZE, CAP_W, stroke=9 if FMT != "long" else 7)
                    blit(frame, spr, CAP_X, CAP_Y, min(1.0, 0.35 + local / 0.07))
                    return
                acc += ln
            return


def render(ep, spec, tim, segs, t):
    k = next((j for j, g in enumerate(segs) if g["t0"] <= t < g["t1"]), len(segs) - 1)
    g = segs[k]
    frame = draw_segment(ep, g, t)
    fa = (t - g["t0"]) * FPS
    xf = XFADE if k > 0 and segs[k - 1]["g0"] != g["g0"] else 3   # dissolve between plates, quick cut for punch-ins
    if k > 0 and fa < xf:
        prev = draw_segment(ep, segs[k - 1], t)
        a = smooth((fa + 0.5) / xf)
        frame = cv2.addWeighted(prev, 1 - a, frame, a, 0)
    cv2.subtract(frame, VIG, dst=frame)
    caption(frame, spec, tim, t)
    if FMT == "long":
        blit(frame, text_sprite("BODYSCOPE", 24, 400, fill=(215, 225, 245), stroke=3), W - 130, 50, 0.45)
    else:
        blit(frame, text_sprite("BODYSCOPE", 26, 400, fill=(215, 225, 245), stroke=3), W / 2, 118, 0.4)
    return frame


def make_vig():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if FMT == "long":
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    else:
        d = np.sqrt(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    return np.repeat((np.clip(d - 0.55, 0, 1) * 90).astype(np.uint8)[..., None], 3, 2)


VIG = make_vig()


def set_format(fmt):
    """'short' = 1080x1920 Shorts (default); 'long' = 1920x1080 long-form (spec.json "format": "long")."""
    global W, H, FMT, CAP_Y, CAP_X, CAP_W, CAP_SIZE, LABEL_TOP, VIG
    FMT = fmt
    if fmt == "long":
        W, H = 1920, 1080
        CAP_Y, CAP_X, CAP_W, CAP_SIZE, LABEL_TOP = 990, 960, 1560, 50, 120
    else:
        W, H = 1080, 1920
        CAP_Y, CAP_X, CAP_W, CAP_SIZE, LABEL_TOP = 1385, 520, 830, 86, 230
    VIG = make_vig()


_panel_masks = {}


def draw_panel(frame, fx, t, e, uu, P, meta):
    """Illustration panel (long-form, and Shorts since 2026-12-19): a rounded box with a drawn diagram
    (pipeline/diagrams.py), a title strip, an ILLUSTRATION tag and optional labels (x, y in panel pixels).
    dim darkens the 3D plate behind it."""
    import diagrams
    x, y, w, h = fx.get("x", 1340), fx.get("y", 470), fx.get("w", 980), fx.get("h", 680)
    if fx.get("dim", 0.45) > 0:
        frame = (frame * (1 - fx.get("dim", 0.45) * e)).astype(np.uint8)
    if fx.get("anchor") and e > 0.35:
        ax, ay = P(meta["anchors"][fx["anchor"]])
        # the pointer ends on the panel's left edge (long-form) or, with anchor_to "top", on its top edge (Shorts)
        end = (int(x), int(y - h / 2)) if fx.get("anchor_to") == "top" else (int(x - w / 2), int(y))
        cv2.line(frame, (int(ax), int(ay)), end, bgr(CYAN), 3, cv2.LINE_AA)
        cv2.circle(frame, (int(ax), int(ay)), 10, bgr(CYAN), -1, cv2.LINE_AA)
    can = np.empty((h, w, 3), np.uint8)
    can[:] = (40, 22, 12)
    diagrams.draw(fx["kind"], can, t - fx["_t0"], min(1.0, max(0.0, uu)), fx)
    for lab in fx.get("labels", []):
        if lab.get("after", 0) <= t - fx["_t0"]:
            spr = text_sprite(lab["text"], lab.get("size", 30), lab.get("max_w", 460), stroke=3, box=(8, 16, 38, 225))
            k = min(1.0, (t - fx["_t0"] - lab.get("after", 0)) / 0.25)
            hh, ww = spr.shape[:2]
            x0, y0 = int(lab["x"] - ww / 2), int(lab["y"] - hh / 2)
            xa, ya, xb, yb = max(0, x0), max(0, y0), min(w, x0 + ww), min(h, y0 + hh)
            if xa < xb and ya < yb:
                s_ = spr[ya - y0:yb - y0, xa - x0:xb - x0]
                a = s_[..., 3:4].astype(np.float32) / 255.0 * k
                roi = can[ya:yb, xa:xb]
                roi[:] = (roi * (1 - a) + s_[..., :3] * a).astype(np.uint8)
    key = (w, h)
    if key not in _panel_masks:
        m = np.zeros((h, w), np.uint8)
        cv2.rectangle(m, (26, 0), (w - 27, h - 1), 255, -1)
        cv2.rectangle(m, (0, 26), (w - 1, h - 27), 255, -1)
        for cx, cy in ((26, 26), (w - 27, 26), (26, h - 27), (w - 27, h - 27)):
            cv2.circle(m, (cx, cy), 26, 255, -1, cv2.LINE_AA)
        _panel_masks[key] = m
    m = _panel_masks[key]
    rgba = np.dstack([can, m])
    blit(frame, rgba, x, y, e)
    x0, y0 = int(x - w / 2), int(y - h / 2)
    if e > 0.05:
        overlay = frame.copy()
        cv2.rectangle(overlay, (x0 + 2, y0 + 2), (x0 + w - 3, y0 + h - 3), (255, 225, 120), 3, cv2.LINE_AA)
        frame = cv2.addWeighted(overlay, e, frame, 1 - e, 0)
    if fx.get("title"):
        spr = text_sprite(fx["title"], fx.get("title_size", 34), w - 60, stroke=4, box=(70, 30, 12, 235))
        blit(frame, spr, x, y0 - spr.shape[0] / 2 + 6, e)
    tag = fx.get("tag", "ILLUSTRATION")
    if tag:
        spr = text_sprite(tag, 22, 700, fill=(205, 215, 235), stroke=2, box=(30, 18, 10, 230))
        blit(frame, spr, x0 + w - spr.shape[1] / 2 - 14, y0 + h - spr.shape[0] / 2 - 12, e)
    return frame


def main():
    ep = Path(sys.argv[1])
    set_format(json.loads((ep / "spec.json").read_text()).get("format", "short"))
    spec, tim, dur, starts, segs = load(ep)
    b = ep / "build"
    nf = int(math.ceil(dur * FPS))
    if "--preview" in sys.argv:
        ts = [0.05] + [min(dur - 0.1, (s["start"] + s["end"]) / 2) for s in tim]
        if "--every" in sys.argv:                    # long-form: one frame every N seconds
            step = float(sys.argv[sys.argv.index("--every") + 1])
            ts = [0.05] + [x for x in np.arange(step, dur, step)]
        pick = ts if len(ts) <= 24 or FMT == "long" else ts[::2]
        size = (480, 270) if FMT == "long" else (270, 480)
        tiles = [cv2.resize(render(ep, spec, tim, segs, t), size, interpolation=cv2.INTER_AREA) for t in pick]
        cols = 4 if FMT == "long" else 6
        while len(tiles) % cols:
            tiles.append(np.zeros_like(tiles[0]))
        sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
        cv2.imwrite(str(b / "contact.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
        print("preview ->", b / "contact.jpg", "frames at", [round(x, 1) for x in pick])
        return
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    out = ep / "video.mp4"
    proc = subprocess.Popen([ff, "-hide_banner", "-loglevel", "error", "-y",
                             "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-i", str(b / "mix.wav"),
                             "-c:v", "libx264", "-preset", "medium", "-crf", "24",
                             "-maxrate", "2600k" if FMT == "long" else "3200k", "-bufsize", "5200k" if FMT == "long" else "6400k",
                             "-pix_fmt", "yuv420p",
                             "-profile:v", "high", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                             "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for n in range(nf):
        proc.stdin.write(render(ep, spec, tim, segs, n / FPS).tobytes())
        if n % 300 == 0:
            print(f"frame {n}/{nf}", flush=True)
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("COMPOSE ERROR: ffmpeg failed")
    print("COMPOSE DONE", out)


if __name__ == "__main__":
    main()
