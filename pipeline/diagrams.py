"""Drawn diagrams (illustrations) for BODYSCOPE long-form panels: the parts of a process that the 3D atlas
cannot show (cells, proteins, fibres). Every panel is captioned ILLUSTRATION on screen by compose.py, and
none of these drawings is to scale.

draw(kind, can, t, u, fx)
  can  BGR uint8 canvas (panel size), already filled with the panel background
  t    seconds since the panel's fx started (for idle motion)
  u    0..1 progress through the fx span
  fx   the spec entry (kind-specific parameters)
Kinds are listed in KINDS at the bottom.
"""
import math
import random

import cv2
import numpy as np

AA = cv2.LINE_AA


def C(rgb, k=1.0):
    return (int(rgb[2] * k), int(rgb[1] * k), int(rgb[0] * k))


def sm(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def seg(p, a, b):
    """Progress of p inside [a, b] as 0..1."""
    return min(1.0, max(0.0, (p - a) / max(1e-6, b - a)))


RBC = (205, 40, 52)
RBC_HI = (240, 95, 100)
PLT = (190, 180, 255)          # resting platelet
PLT_ON = (255, 200, 70)        # switched-on platelet
COLLAGEN = (250, 236, 200)
VWF = (120, 225, 255)
ADP = (255, 140, 60)
TXA = (120, 255, 170)
FIB = (255, 246, 225)
THR = (255, 80, 200)           # thrombin
TF = (110, 255, 160)           # tissue factor
WALL = (235, 150, 165)
MUSCLE = (150, 70, 88)
PLASMA = (70, 18, 30)
TISSUE = (44, 26, 40)
CYAN = (120, 225, 255)
WHITE = (240, 244, 255)
DIM = (120, 128, 150)


def disc(can, x, y, r, rgb, k=1.0, fill=True, thick=2):
    if k < 0.03:                      # k is brightness: 0 would paint a black dot
        return
    cv2.circle(can, (int(x), int(y)), max(1, int(r)), C(rgb, k), -1 if fill else thick, AA)


def rbc(can, x, y, r, k=1.0, ang=0.0):
    """Red blood cell seen a little from the side: a disc with a paler dimple."""
    cv2.ellipse(can, (int(x), int(y)), (int(r), int(r * 0.62)), ang, 0, 360, C(RBC, k), -1, AA)
    cv2.ellipse(can, (int(x), int(y)), (int(r * 0.5), int(r * 0.26)), ang, 0, 360, C(RBC_HI, k * 0.8), -1, AA)
    cv2.ellipse(can, (int(x), int(y)), (int(r), int(r * 0.62)), ang, 0, 360, C((120, 20, 30), k), 1, AA)


def platelet(can, x, y, r, on=0.0, k=1.0, seed=0):
    """Resting platelet = smooth lavender disc. Switched on (on -> 1) = gold, with short extensions."""
    col = tuple(PLT[i] + (PLT_ON[i] - PLT[i]) * on for i in range(3))
    if on > 0.05:
        rnd = random.Random(seed)
        for j in range(7):
            a = rnd.uniform(0, 6.283)
            L = r * (1.0 + 0.9 * on * rnd.uniform(0.6, 1.0))
            cv2.line(can, (int(x), int(y)), (int(x + L * math.cos(a)), int(y + L * math.sin(a))),
                     C(col, k), max(2, int(r * 0.28)), AA)
    cv2.ellipse(can, (int(x), int(y)), (int(r), int(r * (0.62 + 0.38 * on))), 0, 0, 360, C(col, k), -1, AA)
    cv2.ellipse(can, (int(x), int(y)), (int(r), int(r * (0.62 + 0.38 * on))), 0, 0, 360, C((60, 50, 90), k), 1, AA)


def soft_dot(can, x, y, r, rgb, k=1.0):
    r = max(2, int(r))
    x0, y0 = int(x) - r, int(y) - r
    h, w = can.shape[:2]
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(w, x0 + 2 * r + 1), min(h, y0 + 2 * r + 1)
    if xa >= xb or ya >= yb:
        return
    yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    m = (np.clip(1 - d, 0, 1) ** 2 * k)[..., None]
    roi = can[ya:yb, xa:xb].astype(np.float32)
    can[ya:yb, xa:xb] = np.clip(roi + m * np.array(C(rgb), np.float32), 0, 255).astype(np.uint8)


def wavy(can, x0, y0, x1, y1, rgb, k=1.0, amp=6, waves=5, thick=3, reveal=1.0):
    n = 40
    pts = []
    for i in range(int(n * reveal) + 1):
        f = i / n
        x = x0 + (x1 - x0) * f
        y = y0 + (y1 - y0) * f
        nx, ny = -(y1 - y0), (x1 - x0)
        L = math.hypot(nx, ny) or 1
        o = amp * math.sin(f * waves * 6.283)
        pts.append([x + nx / L * o, y + ny / L * o])
    if len(pts) > 1:
        cv2.polylines(can, [np.array(pts, np.int32)], False, C(rgb, k), thick, AA)


# ------------------------------------------------------------------ vessel helpers
def lumen(can, top, bot, k=1.0):
    """Plasma background between y=top and y=bot."""
    h, w = can.shape[:2]
    cv2.rectangle(can, (0, int(top)), (w, int(bot)), C(PLASMA, k), -1)


def wall_band(can, y0, y1, k=1.0, gap=None):
    """Vessel wall between y0 and y1 (y0 = blood side). gap = (xa, xb) leaves a hole (the cut)."""
    h, w = can.shape[:2]
    spans = [(0, w)] if not gap else [(0, int(gap[0])), (int(gap[1]), w)]
    for a, b in spans:
        if b <= a:
            continue
        yi = int(y0 + (y1 - y0) * 0.22) if y1 > y0 else int(y0 - (y0 - y1) * 0.22)
        cv2.rectangle(can, (a, int(min(y0, yi))), (b, int(max(y0, yi))), C(WALL, k), -1)
        cv2.rectangle(can, (a, int(min(yi, y1))), (b, int(max(yi, y1))), C(MUSCLE, k), -1)
        for x in range(a + 14, b - 6, 46):                     # cell borders in the lining
            cv2.line(can, (x, int(y0)), (x, yi), C((160, 90, 110), k), 1, AA)


# ------------------------------------------------------------------ kinds
def k_flow(can, t, u, fx):
    """Blood gliding through a vessel: red cells and resting platelets, nothing sticks."""
    h, w = can.shape[:2]
    top, bot = h * 0.24, h * 0.76
    lumen(can, top, bot)
    wall_band(can, top, top - h * 0.14)
    wall_band(can, bot, bot + h * 0.14)
    rnd = random.Random(3)
    for k in range(26):
        sp = rnd.uniform(0.07, 0.11)
        x = ((rnd.random() + t * sp) % 1.15 - 0.075) * w
        y = top + (bot - top) * rnd.uniform(0.18, 0.82)
        rbc(can, x, y, w * 0.032, ang=rnd.uniform(-20, 20))
    for k in range(9):
        sp = rnd.uniform(0.09, 0.12)
        x = ((rnd.random() + t * sp) % 1.15 - 0.075) * w
        y = top + 14 + (bot - top - 28) * (rnd.choice([0.04, 0.1, 0.9, 0.96]))
        platelet(can, x, y, w * 0.012)


def k_squeeze(can, t, u, fx):
    """A cut small vessel: the wall muscle contracts and narrows the vessel around the cut."""
    h, w = can.shape[:2]
    xc = w * 0.5
    c = 0.42 * sm(t / 1.4)
    mid = h * 0.5
    half0 = h * 0.2
    xs = np.arange(0, w + 1, 4)
    half = half0 * (1 - c * np.exp(-((xs - xc) / (w * 0.28)) ** 2))
    can[:] = C(TISSUE)
    thick = h * 0.12
    top_pts = np.stack([xs, mid - half], 1)
    bot_pts = np.stack([xs, mid + half], 1)
    poly_l = np.vstack([top_pts, bot_pts[::-1]]).astype(np.int32)
    cv2.fillPoly(can, [poly_l], C(PLASMA), AA)
    for sgn in (-1, 1):
        inner = np.stack([xs, mid + sgn * half], 1)
        outer = np.stack([xs, mid + sgn * (half + thick * (1 + c * 1.3 * np.exp(-((xs - xc) / (w * 0.28)) ** 2)))], 1)
        cv2.fillPoly(can, [np.vstack([inner, outer[::-1]]).astype(np.int32)], C(MUSCLE), AA)
        lin = np.stack([xs, mid + sgn * (half + 7)], 1)
        cv2.polylines(can, [np.vstack([inner, lin[::-1]]).astype(np.int32)], True, C(WALL), 6, AA)
    gap = w * 0.05
    cv2.rectangle(can, (int(xc - gap), int(mid + half0 * (1 - c) - 2)), (int(xc + gap), h), C(TISSUE), -1)
    rnd = random.Random(5)
    for k in range(18):
        sp = rnd.uniform(0.06, 0.1)
        x = ((rnd.random() + t * sp) % 1.1 - 0.05) * w
        hh = half0 * (1 - c * math.exp(-((x - xc) / (w * 0.28)) ** 2))
        y = mid + hh * rnd.uniform(-0.6, 0.6)
        rbc(can, x, y, w * 0.026)
    for k in range(7):                              # blood escaping through the cut, less as it narrows
        q = (t * 0.55 + k / 7) % 1.0
        x = xc + (rnd.uniform(-0.6, 0.6)) * gap
        y = mid + half0 * (1 - c) + q * h * 0.4
        rbc(can, x, y, w * 0.022, k=(1 - q) * (1 - 0.6 * c / 0.42))


def k_mk(can, t, u, fx):
    """A giant platelet-making cell in bone marrow extends a strand into a blood channel and sheds platelets."""
    h, w = can.shape[:2]
    can[:] = C((40, 22, 34))
    ch_top, ch_bot = h * 0.18, h * 0.42                       # the blood channel (sinusoid) at the top
    cv2.rectangle(can, (0, int(ch_top)), (w, int(ch_bot)), C(PLASMA), -1)
    cv2.line(can, (0, int(ch_top)), (w, int(ch_top)), C(WALL), 4, AA)
    cv2.line(can, (0, int(ch_bot)), (w, int(ch_bot)), C(WALL), 4, AA)
    cx, cy, R = w * 0.3, h * 0.72, h * 0.22
    cv2.circle(can, (int(cx), int(cy)), int(R), C((150, 90, 170)), -1, AA)
    cv2.circle(can, (int(cx), int(cy)), int(R), C((220, 170, 240)), 3, AA)
    for j, (dx, dy, rr) in enumerate([(-0.25, -0.1, 0.32), (0.05, -0.2, 0.3), (0.2, 0.12, 0.3), (-0.12, 0.22, 0.28)]):
        cv2.circle(can, (int(cx + dx * R), int(cy + dy * R)), int(rr * R), C((90, 50, 130)), -1, AA)
    gx = cx + R * 0.55
    pts = [(gx, cy - R * 0.75)]
    for i in range(1, 30):
        f = i / 29
        pts.append((gx + f * w * 0.5, cy - R * 0.75 - f * (cy - R * 0.75 - (ch_top + ch_bot) / 2) + math.sin(f * 9 + t * 2) * 6))
    cv2.polylines(can, [np.array(pts, np.int32)], False, C((200, 150, 220)), 9, AA)
    for i in range(5, 30, 5):                                   # beads along the strand = forming platelets
        disc(can, pts[i][0], pts[i][1], 9, PLT)
    for k in range(10):                                         # released platelets drift away in the channel
        q = (t * 0.12 + k / 10) % 1.0
        x = pts[-1][0] + q * w * 0.45
        y = (ch_top + ch_bot) / 2 + math.sin(k * 2.1) * (ch_bot - ch_top) * 0.3
        if x < w - 10:
            platelet(can, x, y, 11, k=1 - q * 0.5)


def k_cube(can, t, u, fx):
    """One cubic millimetre of blood with its platelets as dots (not to scale)."""
    h, w = can.shape[:2]
    s = h * 0.42
    cx, cy = w * 0.5, h * 0.52
    o = np.array([cx - s * 0.5, cy - s * 0.25])
    dx, dy = np.array([s * 0.9, 0.0]), np.array([0.0, s * 0.9])
    dz = np.array([s * 0.38, -s * 0.3])
    P = lambda a, b, c: (o + dx * a + dy * b + dz * c).astype(int)
    rnd = random.Random(9)
    n = int(160 + 220 * sm(u * 1.6))
    for k in range(n):
        a, b, c = rnd.random(), rnd.random(), rnd.random()
        x, y = P(a, b, c)
        tw = 0.6 + 0.4 * math.sin(t * 3 + k)
        disc(can, x, y, 3 + 2 * c, PLT, k=0.5 + 0.5 * tw)
    edges = [((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((1, 0, 0), (1, 1, 0)), ((0, 1, 0), (1, 1, 0)),
             ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 1, 1)), ((1, 0, 1), (1, 1, 1)), ((0, 1, 1), (1, 1, 1)),
             ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 0, 1)), ((0, 1, 0), (0, 1, 1)), ((1, 1, 0), (1, 1, 1))]
    for a, b in edges:
        cv2.line(can, tuple(P(*a)), tuple(P(*b)), C(CYAN), 3, AA)


def _plug_layout(w, h):
    """Fixed positions for the platelet-plug sequence."""
    rnd = random.Random(11)
    wall_y = h * 0.62
    gx0, gx1 = w * 0.40, w * 0.60
    spots = []
    for row in range(6):
        y = wall_y + h * 0.10 - row * h * 0.052
        span = (gx1 - gx0) * (1.0 + row * 0.22)
        n = 4 + row
        for i in range(n):
            x = (gx0 + gx1) / 2 - span / 2 + span * (i + 0.5) / n + rnd.uniform(-6, 6)
            spots.append((x, y + rnd.uniform(-5, 5), row))
    return wall_y, gx0, gx1, spots


def k_plug(can, t, u, fx):
    """The platelet plug, phase p: 0 lining cut / collagen, 1 VWF catches, 2 switch on, 3 signals recruit,
    4 fibrinogen bridges, 5-6 plug."""
    h, w = can.shape[:2]
    p0, p1 = fx.get("p", [0, 1])
    p = p0 + (p1 - p0) * u
    wall_y, gx0, gx1, spots = _plug_layout(w, h)
    lumen(can, h * 0.1, wall_y)
    cv2.rectangle(can, (0, int(wall_y)), (w, h), C(TISSUE), -1)
    wall_band(can, wall_y, wall_y + h * 0.1, gap=(gx0, gx1))
    wall_band(can, h * 0.1, 0)
    rev = sm(p / 0.8)                                           # collagen fibres exposed in the cut
    for j in range(7):
        y = wall_y + h * (0.03 + j * 0.045)
        wavy(can, gx0 - 30, y, gx1 + 30, y + 8 * math.sin(j), COLLAGEN, amp=5, waves=4 + j % 3, thick=3, reveal=rev)
    rnd = random.Random(21)
    for k in range(14):                                         # cells still streaming past above
        x = ((rnd.random() + t * rnd.uniform(0.06, 0.1)) % 1.1 - 0.05) * w
        y = h * 0.1 + (wall_y - h * 0.1) * rnd.uniform(0.12, 0.45)
        rbc(can, x, y, w * 0.026, k=0.85)
    # von Willebrand factor: a ball upstream that stretches into a strand in fast flow (lab finding)
    vw = seg(p, 0.9, 2.0)
    if vw > 0:
        for j, bx in enumerate((gx0 + 10, (gx0 + gx1) / 2, gx1 - 10)):
            L = (90 + 40 * j) * sm(vw * 1.4 - j * 0.15)
            if L > 2:
                pts = [(bx + i / 12 * L, wall_y + 6 - i / 12 * L * 0.45 + 4 * math.sin(i + t * 3)) for i in range(13)]
                cv2.polylines(can, [np.array(pts, np.int32)], False, C(VWF), 4, AA)
                for q in pts[::3]:
                    disc(can, q[0], q[1], 4, VWF)
        bx = w * 0.12 + (w * 0.2) * ((t * 0.25) % 1.0)          # a free coil that unrolls as it moves along
        unroll = (t * 0.25) % 1.0
        pts = []
        for i in range(40):
            a = i * 0.55
            r = 22 * (1 - unroll) * (i / 40)
            pts.append((bx + i * 3.2 * unroll + r * math.cos(a), wall_y - 70 + r * math.sin(a)))
        cv2.polylines(can, [np.array(pts, np.int32)], False, C(VWF), 3, AA)
    # platelets: arrive (from the left, along the wall), stick, switch on
    nspots = len(spots)
    for k, (sx, sy, row) in enumerate(spots):
        arrive = 1.2 + (k / nspots) * 4.0 if k >= 3 else 1.2 + k * 0.25
        if p < arrive - 0.6:
            continue
        f = sm((p - (arrive - 0.6)) / 0.6)
        x = -40 + (sx + 40) * f
        y = (wall_y - 60 - row * 6) + (sy - (wall_y - 60 - row * 6)) * f
        on = sm((p - max(2.0, arrive)) / 0.5) if p >= 2.0 else 0.0
        if k >= 3 and p >= arrive:
            on = max(on, sm((p - arrive) / 0.4))
        platelet(can, x, y, 15, on=on, seed=k)
        if 3.0 <= p <= 4.6 and on > 0.5:                       # signals released (ADP orange, thromboxane green)
            for j in range(4):
                q = (t * 0.8 + j / 4 + k * 0.13) % 1.0
                a = j * 1.57 + k
                disc(can, x + math.cos(a) * 60 * q, y + math.sin(a) * 60 * q, 4, ADP if j % 2 else TXA, k=1 - q)
    if p >= 4.0:                                                # fibrinogen bridges between neighbours
        br = sm((p - 4.0) / 0.8)
        for i in range(nspots):
            for j in range(i + 1, nspots):
                (x1, y1, _), (x2, y2, _) = spots[i], spots[j]
                d = math.hypot(x2 - x1, y2 - y1)
                if d < 48 and ((i * 7 + j) % 3 == 0):
                    xm, ym = x1 + (x2 - x1) * br, y1 + (y2 - y1) * br
                    cv2.line(can, (int(x1), int(y1)), (int(xm), int(ym)), C(FIB), 2, AA)
    if p >= 5.0:
        soft_dot(can, (gx0 + gx1) / 2, wall_y - h * 0.08, w * 0.16, PLT_ON, k=0.25 * sm(p - 5.0))


def k_cascade(can, t, u, fx):
    """The classic textbook clotting cascade (a lab map). mark: 1 highlights XII, 2 crosses it out."""
    h, w = can.shape[:2]
    from compose import text_sprite   # late import (compose imports this module)
    nodes = {"XII": (0.17, 0.14), "XI": (0.17, 0.33), "IX": (0.17, 0.52), "X": (0.5, 0.71),
             "TF": (0.8, 0.40), "THR": (0.5, 0.86), "FIB": (0.85, 0.86)}
    labels = {"XII": "XII", "XI": "XI", "IX": "IX", "X": "X", "TF": "TISSUE FACTOR + VII", "THR": "THROMBIN",
              "FIB": "FIBRIN"}
    order = ["XII", "XI", "IX", "TF", "X", "THR", "FIB"]
    arrows = [("XII", "XI"), ("XI", "IX"), ("IX", "X"), ("TF", "X"), ("X", "THR"), ("THR", "FIB")]
    build = fx.get("build", False)
    shown = {n: (sm(u * 9 - i * 1.1) if build else 1.0) for i, n in enumerate(order)}
    P = {n: (int(x * w), int(y * h)) for n, (x, y) in nodes.items()}
    for a, b in arrows:
        k = min(shown[a], shown[b])
        if k <= 0:
            continue
        (x1, y1), (x2, y2) = P[a], P[b]
        cv2.arrowedLine(can, (x1, y1 + 22), (int(x1 + (x2 - x1) * k), int(y1 + 22 + (y2 - 44 - y1) * k)),
                        C(CYAN, k), 3, AA, tipLength=0.08)
    cof = [("+ VIII", (0.33, 0.62), "IX"), ("+ V", (0.6, 0.79), "X")]
    for text, (x, y), dep in cof:
        if shown[dep] > 0.5:
            spr = text_sprite(text, 30, 300, fill=(200, 210, 235), stroke=2)
            _blit(can, spr, x * w, y * h, shown[dep])
    for n in order:
        if shown[n] <= 0:
            continue
        hot = (n == "XII" and fx.get("mark", 0) >= 1)
        spr = text_sprite(labels[n], 38 if len(labels[n]) < 5 else 30, 420, fill=(255, 255, 255), stroke=3,
                          box=(90, 40, 20, 235) if hot else (60, 34, 22, 235))
        _blit(can, spr, P[n][0], P[n][1], shown[n])
        if hot:
            ring_k = 0.6 + 0.4 * math.sin(t * 5)
            cv2.ellipse(can, P[n], (int(spr.shape[1] * 0.75), int(spr.shape[0] * 0.85)), 0, 0, 360,
                        C((255, 205, 70), ring_k), 4, AA)
    if fx.get("mark", 0) >= 2:
        k = sm(t / 0.5)
        x, y = P["XII"]
        L = 46
        cv2.line(can, (x - L, y - L), (int(x - L + 2 * L * k), int(y - L + 2 * L * k)), C((255, 70, 70)), 9, AA)
        cv2.line(can, (x + L, y - L), (int(x + L - 2 * L * k), int(y - L + 2 * L * k)), C((255, 70, 70)), 9, AA)


def _blit(can, spr, cx, cy, op=1.0):
    h, w = spr.shape[:2]
    H, W = can.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb or op <= 0:
        return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
    a = s[..., 3:4].astype(np.float32) * (op / 255.0)
    roi = can[ya:yb, xa:xb]
    roi[:] = (roi * (1 - a) + s[..., :3] * a).astype(np.uint8)


def tf_mark(can, x, y, s, k=1.0, ang=0.0):
    """Tissue factor drawn as a small green Y on a cell surface."""
    ca, sa = math.cos(ang), math.sin(ang)
    R = lambda dx, dy: (int(x + dx * ca - dy * sa), int(y + dx * sa + dy * ca))
    cv2.line(can, R(0, 0), R(0, -s), C(TF, k), 3, AA)
    cv2.line(can, R(0, -s), R(-s * 0.55, -s * 1.5), C(TF, k), 3, AA)
    cv2.line(can, R(0, -s), R(s * 0.55, -s * 1.5), C(TF, k), 3, AA)


def k_envelope(can, t, u, fx):
    """A small vessel in cross-section. Tissue factor sits in the outer wall, out of the blood's reach.
    cut: a gap opens and blood reaches it; spark: the first trace of thrombin."""
    h, w = can.shape[:2]
    cx, cy = w * 0.42, h * 0.52
    R = h * 0.36
    can[:] = C(TISSUE)
    cut = fx.get("cut", False)
    ga = sm(t / 0.8) if cut else 0.0          # gap half-angle grows
    gap = math.radians(22) * ga
    cv2.circle(can, (int(cx), int(cy)), int(R), C((70, 40, 60)), -1, AA)          # outer wall (adventitia)
    cv2.circle(can, (int(cx), int(cy)), int(R * 0.80), C(MUSCLE), -1, AA)
    cv2.circle(can, (int(cx), int(cy)), int(R * 0.62), C(WALL), -1, AA)
    cv2.circle(can, (int(cx), int(cy)), int(R * 0.56), C(PLASMA), -1, AA)
    if gap > 0:                                                                   # the cut, on the right side
        pts = [(cx, cy)] + [(cx + R * 1.05 * math.cos(a), cy + R * 1.05 * math.sin(a))
                            for a in np.linspace(-gap, gap, 12)]
        cv2.fillPoly(can, [np.array(pts, np.int32)], C(PLASMA), AA)
    rnd = random.Random(4)
    for k in range(16):
        a = rnd.uniform(0, 6.283) + t * 0.3
        rr = R * 0.4 * math.sqrt(rnd.random())
        rbc(can, cx + rr * math.cos(a), cy + rr * math.sin(a), R * 0.07)
    for k in range(18):                                                           # tissue factor in the outer wall
        a = k * 2 * math.pi / 18 + 0.1
        if gap > 0 and abs(math.atan2(math.sin(a), math.cos(a))) < gap * 1.25:
            continue
        tf_mark(can, cx + R * 0.9 * math.cos(a), cy + R * 0.9 * math.sin(a), R * 0.06, ang=a + math.pi / 2)
    if gap > 0:
        for k in range(10):                                                        # blood escaping through the gap
            q = (t * 0.5 + k / 10) % 1.0
            a = rnd.uniform(-gap * 0.6, gap * 0.6)
            rr = R * (0.5 + q * 0.9)
            rbc(can, cx + rr * math.cos(a), cy + rr * math.sin(a), R * 0.06, k=1 - q * 0.7)
        for j in (-1, 1):                                                          # tissue factor at the cut edges
            a = j * gap * 1.12
            for rr in (0.72, 0.9, 1.0):
                tf_mark(can, cx + R * rr * math.cos(a), cy + R * rr * math.sin(a), R * 0.06, ang=a + math.pi / 2)
        if fx.get("spark"):
            sp = sm((t - 0.3) / 1.0)
            for k in range(9):
                a = (k - 4) * gap * 0.28
                q = (t * 0.7 + k * 0.11) % 1.0
                rr = R * (0.85 + 0.3 * q)
                soft_dot(can, cx + rr * math.cos(a), cy + rr * math.sin(a), 16, THR, k=sp * (1 - q))
                disc(can, cx + rr * math.cos(a), cy + rr * math.sin(a), 5, THR, k=sp)


def chip(can, text, x, y, on=1.0, col=(255, 205, 70), size=26):
    from compose import text_sprite
    box = tuple(int(c * (0.25 + 0.55 * on)) for c in (col[2], col[1], col[0])) + (235,)
    spr = text_sprite(text, size, 300, fill=(255, 255, 255), stroke=2, box=box)
    _blit(can, spr, x, y, 0.45 + 0.55 * on)
    return spr.shape[1], spr.shape[0]


def k_stages(can, t, u, fx):
    """The three overlapping stages (cell-based model): initiation, amplification, propagation.
    focus: 1/2/3 lights one stage (0 = all). hemo: the propagation machine for factor X cannot be built."""
    h, w = can.shape[:2]
    focus = fx.get("focus", 0)
    cols = [w * 0.18, w * 0.5, w * 0.82]
    for i, x in enumerate(cols):
        k = 1.0 if focus in (0, i + 1) else 0.35
        y = h * 0.5
        if i == 0:                                       # a tissue-factor-bearing cell
            cv2.ellipse(can, (int(x), int(y)), (int(w * 0.12), int(h * 0.2)), 0, 0, 360, C((70, 40, 60), k), -1, AA)
            cv2.ellipse(can, (int(x), int(y)), (int(w * 0.12), int(h * 0.2)), 0, 0, 360, C(TF, k), 3, AA)
            for a in np.linspace(-1.2, 1.2, 5):
                tf_mark(can, x + w * 0.12 * math.cos(a - 1.57), y + h * 0.2 * math.sin(a - 1.57), 12, k,
                        ang=a)
            chip(can, "TF + VIIa", x, y + h * 0.02, on=k)
            for j in range(3):
                q = (t * 0.6 + j / 3) % 1.0
                disc(can, x + w * 0.05 + q * w * 0.08, y - h * 0.16 - q * h * 0.1, 7, THR, k=k * (1 - q))
        elif i == 1:                                     # a platelet switched on, cofactors V and VIII switched on
            platelet(can, x, y, h * 0.13, on=1.0 if k > 0.5 else 0.4, k=k, seed=3)
            on = sm((t - 0.4) / 0.8) if focus == 2 else (1.0 if focus in (0, 3) else 0.0)
            chip(can, "V", x - w * 0.07, y + h * 0.24, on=on * k, col=(120, 225, 255))
            chip(can, "VIII", x + w * 0.07, y + h * 0.24, on=on * k, col=(120, 225, 255))
        else:                                            # the platelet surface with the two machines
            cv2.ellipse(can, (int(x), int(y + h * 0.18)), (int(w * 0.14), int(h * 0.14)), 0, 180, 360,
                        C(PLT_ON, k), -1, AA)
            hemo = fx.get("hemo", False)
            m1 = chip(can, "IXa + VIIIa", x - w * 0.045, y + h * 0.1, on=k * (0.3 if hemo else 1.0), size=22)
            chip(can, "Xa + Va", x + w * 0.06, y + h * 0.0, on=k, size=22)
            if hemo:
                xx, yy = x - w * 0.045, y + h * 0.1
                cv2.line(can, (int(xx - 40), int(yy - 18)), (int(xx + 40), int(yy + 18)), C((255, 70, 70)), 6, AA)
                cv2.line(can, (int(xx - 40), int(yy + 18)), (int(xx + 40), int(yy - 18)), C((255, 70, 70)), 6, AA)
            n = 5 if hemo else 34
            burst = sm((t - 0.3) / 1.0) if focus == 3 else (1.0 if focus == 0 else 0.0)
            for j in range(n):
                q = (t * 0.5 + j / n) % 1.0
                a = -math.pi * (0.1 + 0.8 * ((j * 37) % 100) / 100)
                rr = h * (0.12 + q * 0.3)
                disc(can, x + rr * math.cos(a), y + h * 0.05 + rr * math.sin(a), 6, THR, k=k * burst * (1 - q))
        if i < 2:
            cv2.arrowedLine(can, (int(x + w * 0.13), int(h * 0.5)), (int(cols[i + 1] - w * 0.13), int(h * 0.5)),
                            C(CYAN, 0.6), 3, AA, tipLength=0.2)


CURVE_MID, CURVE_W = 0.55, 0.075


def curve_share(x):
    """Illustrative S-shaped curve: share (0..1) of all thrombin made by time x (0..1)."""
    f = lambda z: 1 / (1 + math.exp(-(z - CURVE_MID) / CURVE_W))
    return (f(x) - f(0)) / (f(1) - f(0))


def clot_x(share=0.04):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        m = (lo + hi) / 2
        if curve_share(m) < share:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def k_curve(can, t, u, fx):
    """Thrombin made over time, as a share of the total: the clot forms when under 5% has been made."""
    h, w = can.shape[:2]
    x0, x1, y0, y1 = w * 0.12, w * 0.94, h * 0.84, h * 0.12
    cv2.line(can, (int(x0), int(y0)), (int(x1), int(y0)), C(DIM), 3, AA)
    cv2.line(can, (int(x0), int(y0)), (int(x0), int(y1)), C(DIM), 3, AA)
    for g in (0.25, 0.5, 0.75, 1.0):
        y = y0 + (y1 - y0) * g
        cv2.line(can, (int(x0), int(y)), (int(x1), int(y)), C(DIM, 0.35), 1, AA)
    xc = clot_x(fx.get("share", 0.04))
    a, b = fx.get("draw", [0.0, 1.0])
    xe = a + (b - a) * sm(u * 1.25)
    pts = [(x0 + (x1 - x0) * x, y0 + (y1 - y0) * curve_share(x)) for x in np.linspace(0, xe, 160)]
    if fx.get("fill_after") and xe > xc:
        poly = [(x0 + (x1 - x0) * xc, y0)] + [p for p, x in zip(pts, np.linspace(0, xe, 160)) if x >= xc] + \
               [(x0 + (x1 - x0) * xe, y0)]
        over = can.copy()
        cv2.fillPoly(over, [np.array(poly, np.int32)], C(THR, 0.55), AA)
        cv2.addWeighted(over, 0.55, can, 0.45, 0, dst=can)
    if len(pts) > 1:
        cv2.polylines(can, [np.array(pts, np.int32)], False, C(THR), 6, AA)
    if xe >= xc:
        X = int(x0 + (x1 - x0) * xc)
        for yy in range(int(y1), int(y0), 18):
            cv2.line(can, (X, yy), (X, yy + 9), C(PLT_ON), 3, AA)
        Y = int(y0 + (y1 - y0) * curve_share(xc))
        disc(can, X, Y, 11, PLT_ON)


def _mesh(w, h, seed=2, n=26):
    """A fixed fibrin net: points and the branch segments between near neighbours."""
    rnd = random.Random(seed)
    pts = [(rnd.uniform(0.06, 0.94) * w, rnd.uniform(0.08, 0.92) * h) for _ in range(n)]
    segs = []
    for i, (xa, ya) in enumerate(pts):
        d = sorted(((math.hypot(xb - xa, yb - ya), j) for j, (xb, yb) in enumerate(pts) if j != i))
        for dist, j in d[:3]:
            if (j, i) not in segs:
                segs.append((i, j))
    order = sorted(range(len(segs)), key=lambda s: (pts[segs[s][0]][0] + pts[segs[s][1]][0]))
    return pts, segs, order


def k_fibrin(can, t, u, fx):
    """p: 0-1 fibrinogen snipped by thrombin, 1-3 fibrin strands assemble into a branching net,
    2-3 red cells and platelets caught, 3-4 factor XIII cross-links (staples)."""
    h, w = can.shape[:2]
    p0, p1 = fx.get("p", [0, 1])
    p = p0 + (p1 - p0) * u
    lumen(can, 0, h)
    rnd = random.Random(8)
    if p < 1.6:                                              # fibrinogen: rod with three knobs; thrombin snips
        for k in range(12):
            x = (rnd.random() * 1.1 - 0.05) * w + 20 * math.sin(t + k)
            y = rnd.uniform(0.1, 0.9) * h
            a = rnd.uniform(0, 3.14) + 0.2 * math.sin(t * 0.7 + k)
            L = 46
            dx, dy = L * math.cos(a), L * math.sin(a)
            kk = 1 - seg(p, 1.0, 1.6)
            cv2.line(can, (int(x - dx), int(y - dy)), (int(x + dx), int(y + dy)), C(FIB, kk), 4, AA)
            for f in (-1, 0, 1):
                disc(can, x + f * dx, y + f * dy, 8 if f else 6, FIB, k=kk)
            snip = seg(p, 0.15 + k * 0.05, 0.6 + k * 0.05)
            if 0 < snip < 1:
                disc(can, x + 14, y - 14, 7, THR)
                for f in (-1, 1):
                    disc(can, x + f * 10 + f * snip * 40, y - 20 - snip * 30, 4, (255, 255, 160), k=1 - snip)
    pts, segs, order = _mesh(w, h)
    grow = seg(p, 1.0, 2.6)
    for rank, s in enumerate(order):
        f = sm(grow * len(order) / 6 - rank / 6 * 1.0)
        if f <= 0:
            continue
        (xa, ya), (xb, yb) = pts[segs[s][0]], pts[segs[s][1]]
        cv2.line(can, (int(xa), int(ya)), (int(xa + (xb - xa) * f), int(ya + (yb - ya) * f)), C(FIB), 5, AA)
        cv2.line(can, (int(xa), int(ya)), (int(xa + (xb - xa) * f), int(ya + (yb - ya) * f)), C((255, 255, 255)), 1, AA)
    trap = seg(p, 1.8, 3.0)
    for k in range(14):
        if k / 14 > trap:
            continue
        x, y = rnd.uniform(0.1, 0.9) * w, rnd.uniform(0.15, 0.85) * h
        if k % 4 == 3:
            platelet(can, x, y, 14, on=1.0, seed=k)
        else:
            rbc(can, x, y, 30, ang=rnd.uniform(-40, 40))
    if p >= 3.0:                                             # factor XIII cross-links
        xl = seg(p, 3.0, 3.8)
        for k, (i, j) in enumerate(segs):
            if k / len(segs) > xl:
                continue
            (xa, ya), (xb, yb) = pts[i], pts[j]
            x, y = (xa + xb) / 2, (ya + yb) / 2
            s = 9
            cv2.line(can, (int(x - s), int(y)), (int(x + s), int(y)), C(PLT_ON), 4, AA)
            cv2.line(can, (int(x), int(y - s)), (int(x), int(y + s)), C(PLT_ON), 4, AA)


def k_coreshell(can, t, u, fx):
    """The plug in cross-section (mouse imaging): a dense core with thrombin and fibrin, a loose shell."""
    h, w = can.shape[:2]
    can[:] = C(PLASMA)
    base = h * 0.86
    cv2.rectangle(can, (0, int(base)), (w, h), C(MUSCLE), -1)
    cv2.rectangle(can, (0, int(base)), (w, int(base + 10)), C(WALL), -1)
    cx = w * 0.5
    rnd = random.Random(31)
    for k in range(60):                                       # shell: loose, less activated
        a = rnd.uniform(math.pi * 1.02, math.pi * 1.98)
        rr = h * rnd.uniform(0.36, 0.62)
        x, y = cx + rr * math.cos(a) * 1.25, base + rr * math.sin(a)
        platelet(can, x + 3 * math.sin(t * 2 + k), y, 13, on=0.25, seed=k)
    soft_dot(can, cx, base - h * 0.08, h * 0.42, THR, k=0.35 + 0.1 * math.sin(t * 3))
    for k in range(70):                                       # core: tightly packed, fully activated
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95)
        rr = h * 0.33 * math.sqrt(rnd.random())
        platelet(can, cx + rr * math.cos(a) * 1.25, base + rr * math.sin(a), 12, on=1.0, seed=k + 100)
    for k in range(16):
        a1, a2 = rnd.uniform(math.pi * 1.05, math.pi * 1.95), rnd.uniform(math.pi * 1.05, math.pi * 1.95)
        r1, r2 = h * 0.3 * rnd.random(), h * 0.3 * rnd.random()
        cv2.line(can, (int(cx + r1 * math.cos(a1) * 1.25), int(base + r1 * math.sin(a1))),
                 (int(cx + r2 * math.cos(a2) * 1.25), int(base + r2 * math.sin(a2))), C(FIB), 2, AA)


def k_brakes(can, t, u, fx):
    """Healthy lining keeps clotting in check. focus 'at': antithrombin grabs thrombin, prostacyclin keeps
    platelets off. focus 'tm': thrombin binds thrombomodulin, switches sides, activates protein C, which
    disables factors V and VIII."""
    h, w = can.shape[:2]
    wall = h * 0.74
    lumen(can, 0, wall)
    wall_band(can, wall, h)
    for k in range(12):                                       # thrombomodulin on the lining
        x = w * (0.04 + k * 0.084)
        cv2.line(can, (int(x), int(wall)), (int(x), int(wall - 22)), C(CYAN), 4, AA)
        cv2.circle(can, (int(x), int(wall - 26)), 7, C(CYAN), -1, AA)
    focus = fx.get("focus", "at")
    if "tt" in fx:                    # tt [a, b]: animation clock follows the span (synced to narration)
        t = fx["tt"][0] + (fx["tt"][1] - fx["tt"][0]) * u
    if focus == "at":
        for k in range(4):
            x0 = w * (0.15 + k * 0.22)
            y = h * 0.3 + 30 * math.sin(k * 1.7)
            q = sm((t - 0.3 - k * 0.35) / 0.7)
            disc(can, x0, y, 12, THR, k=1 - 0.6 * q)
            ax = x0 - 70 + 56 * q
            cv2.ellipse(can, (int(ax), int(y)), (26, 26), 0, -60, 60, C((110, 160, 255)), 9, AA)
        for k in range(5):                                    # prostacyclin: a soft haze off the lining
            soft_dot(can, w * (0.1 + k * 0.2), wall - 30, 90, (120, 255, 190), k=0.25 + 0.1 * math.sin(t * 2 + k))
        for k in range(3):
            x = w * (0.2 + k * 0.3) + 40 * math.sin(t + k)
            y = wall - 110 - 40 * abs(math.sin(t * 1.3 + k))
            platelet(can, x, y, 14)
    else:
        tx = w * 0.32
        land = sm((t - 0.2) / 1.2)
        x = tx
        y = h * 0.15 + (wall - 44 - h * 0.15) * land
        switched = land >= 0.99
        disc(can, x, y, 14, (120, 255, 170) if switched else THR)
        if switched:
            soft_dot(can, x, y, 40, (120, 255, 170), k=0.6)
        pc = sm((t - 1.6) / 1.0)
        if pc > 0:
            px = x + 30 + pc * w * 0.25
            py = y - 30 - pc * h * 0.25
            disc(can, px, py, 12, (120, 255, 170) if pc > 0.2 else WHITE)
            for j, (lab, fxp) in enumerate((("Va", 0.72), ("VIIIa", 0.88))):
                cx_, cy_ = w * fxp, h * 0.3
                cut = sm((t - 2.4 - j * 0.4) / 0.6)
                chip(can, lab, cx_, cy_, on=1 - 0.75 * cut, col=(120, 225, 255))
                if cut > 0:
                    cv2.line(can, (int(cx_ - 34 * cut), int(cy_ - 22 * cut)), (int(cx_ + 34 * cut), int(cy_ + 22 * cut)),
                             C((255, 70, 70)), 6, AA)


def k_contract(can, t, u, fx):
    """Clot contraction (lab studies): platelets pull the fibrin in; red cells inside get packed into
    many-sided shapes."""
    h, w = can.shape[:2]
    can[:] = C((30, 14, 22))
    c = sm(u * 1.15)
    cx, cy = w * 0.5, h * 0.5
    R = h * 0.42 * (1 - 0.32 * c)
    rnd = random.Random(12)
    pts = []
    while len(pts) < 46:
        x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
        if x * x + y * y < 0.92:
            pts.append((x, y))
    sub = cv2.Subdiv2D((-2, -2, 4, 4)) if False else None
    S = 600.0
    rect = (0, 0, int(2 * S) + 1, int(2 * S) + 1)
    sub = cv2.Subdiv2D(rect)
    for x, y in pts:
        sub.insert((float(S + x * S * 0.95), float(S + y * S * 0.95)))
    facets, centers = sub.getVoronoiFacetList([])
    poly_k = sm((c - 0.35) / 0.5)
    for (x, y), fct, ctr in zip(pts, facets, centers):
        X, Y = cx + x * R, cy + y * R
        if poly_k < 1:
            rbc(can, X, Y, R * 0.13 * (1 - 0.3 * c), k=1 - poly_k)
        if poly_k > 0:
            q = [(cx + ((px - S) / (S * 0.95)) * R, cy + ((py - S) / (S * 0.95)) * R) for px, py in fct]
            q = [(X + (qx - X) * 0.9, Y + (qy - Y) * 0.9) for qx, qy in q]
            q = [(min(max(qx, cx - R * 1.1), cx + R * 1.1), min(max(qy, cy - R * 1.1), cy + R * 1.1)) for qx, qy in q]
            arr = np.array(q, np.int32)
            cv2.fillPoly(can, [arr], C(RBC, poly_k), AA)
            cv2.polylines(can, [arr], True, C((255, 140, 140), poly_k), 2, AA)
    cv2.circle(can, (int(cx), int(cy)), int(R * 1.04), C(FIB), 4, AA)
    for k in range(10):
        a = k * 0.628 + 0.2
        platelet(can, cx + R * 1.04 * math.cos(a), cy + R * 1.04 * math.sin(a), 14, on=1.0, seed=k)
        x2, y2 = cx + R * 1.5 * math.cos(a), cy + R * 1.5 * math.sin(a)
        if c < 0.95:
            cv2.arrowedLine(can, (int(x2), int(y2)), (int(cx + R * 1.16 * math.cos(a)), int(cy + R * 1.16 * math.sin(a))),
                            C(CYAN, 0.8), 3, AA, tipLength=0.35)


def k_lysis(can, t, u, fx):
    """Clot breakdown: tPA on the fibrin turns plasminogen into plasmin, which cuts the strands into fragments."""
    h, w = can.shape[:2]
    p0, p1 = fx.get("p", [0, 1])
    p = p0 + (p1 - p0) * u
    lumen(can, 0, h)
    pts, segs, order = _mesh(w, h, seed=5, n=24)
    cutk = seg(p, 1.0, 2.0)
    rnd = random.Random(77)
    for rank, s in enumerate(order):
        (xa, ya), (xb, yb) = pts[segs[s][0]], pts[segs[s][1]]
        gone = sm(cutk * 1.4 - (rank % 9) / 9 * 0.5)
        if gone >= 0.85:
            continue
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        g = gone * 0.5
        th = max(1, int(round(5 * (1 - gone))))         # fibres thin out and vanish (fading to black looked like soot)
        cv2.line(can, (int(xa), int(ya)), (int(xa + (mx - xa) * (1 - g)), int(ya + (my - ya) * (1 - g))), C(FIB, 0.9), th, AA)
        cv2.line(can, (int(xb), int(yb)), (int(xb + (mx - xb) * (1 - g)), int(yb + (my - yb) * (1 - g))), C(FIB, 0.9), th, AA)
        if 0.05 < gone < 0.95:
            disc(can, mx, my, 9, (120, 255, 170))              # plasmin at work
            for j in range(2):
                if gone < 0.6:
                    disc(can, mx + (j * 2 - 1) * gone * 40, my + gone * 50, 5, FIB, k=0.8)
    for k in range(8):                                         # tPA landing on fibrin
        s = segs[order[(k * 5) % len(order)]]
        (xa, ya), (xb, yb) = pts[s[0]], pts[s[1]]
        f = 0.3 + 0.4 * ((k * 13) % 10) / 10
        land = sm((p - k * 0.06) / 0.5)
        x, y = xa + (xb - xa) * f, ya + (yb - ya) * f - (1 - land) * 80
        if cutk < 0.7:                                         # tPA markers leave with the fibres (no dark ghosts)
            cv2.drawMarker(can, (int(x), int(y)), C(CYAN), cv2.MARKER_TRIANGLE_UP, 18, 3, AA)
        if 0.3 < p < 1.3:
            disc(can, x + 16, y + 2, 7, (150, 150, 165) if p < 0.8 else (120, 255, 170))


def k_heal(can, t, u, fx):
    """Skin repair under the scab: edge cells crawl across, fibroblasts lay new tissue (timeline below)."""
    h, w = can.shape[:2]
    p0, p1 = fx.get("p", [0, 1])
    p = p0 + (p1 - p0) * u
    can[:] = C((26, 16, 30))
    top, epi, base = h * 0.22, h * 0.34, h * 0.82
    cv2.rectangle(can, (0, int(epi)), (w, int(base)), C((120, 70, 80)), -1)           # dermis
    for k in range(14):
        y = epi + (base - epi) * (k + 0.5) / 14
        wavy(can, 0, y, w, y, (165, 105, 110), amp=4, waves=9, thick=2)
    cv2.rectangle(can, (0, int(top)), (w, int(epi)), C((235, 185, 165)), -1)          # epidermis
    gx0, gx1 = w * 0.42, w * 0.58
    wound = np.array([(gx0, top), (gx1, top), (w * 0.53, base * 0.92), (w * 0.47, base * 0.92)], np.int32)
    cv2.fillPoly(can, [wound], C((110, 20, 30)), AA)                                    # clot in the cut
    cv2.ellipse(can, (int(w * 0.5), int(top)), (int(w * 0.11), int(h * 0.05)), 0, 180, 360, C((70, 25, 25)), -1, AA)
    mig = sm(seg(p, 0.0, 1.0))                                                         # edge cells crawl in
    for side in (-1, 1):
        for k in range(5):
            x = (gx0 if side < 0 else gx1) + side * (k * 20) - side * mig * (w * 0.08 - k * 6)
            disc(can, x, epi - 10 - (k % 2) * 6, 10, (250, 200, 180))
    fib = seg(p, 1.0, 2.0)
    for k in range(int(round(fib * 7))):               # fibroblasts arrive one by one (full colour)
        x = w * (0.45 + 0.015 * k) + 6 * math.sin(t + k)
        y = top + (base * 0.88 - top) * (0.3 + 0.09 * k)
        cv2.ellipse(can, (int(x), int(y)), (22, 7), 20 * math.sin(k), 0, 360, C((140, 220, 255)), -1, AA)
        if fib > 0.3:
            wavy(can, x - 50, y + 10, x + 50, y + 14, (230, 220, 200), amp=3, waves=3, thick=2)
    ty = h * 0.92
    tl = [("12 H", 0.1), ("DAYS", 0.3), ("WEEKS", 0.5), ("YEARS", 0.7)]   # kept left of the ILLUSTRATION tag
    cv2.line(can, (int(w * 0.05), int(ty)), (int(w * 0.76), int(ty)), C(DIM), 3, AA)
    from compose import text_sprite
    for lab, f in tl:
        cv2.circle(can, (int(w * f), int(ty)), 6, C(DIM), -1, AA)
        _blit(can, text_sprite(lab, 22, 200, fill=(210, 220, 240), stroke=2), w * f, ty - 26)
    a, b = fx.get("tl", [0.1, 0.1])
    m = a + (b - a) * sm(u)
    disc(can, w * m, ty, 11, PLT_ON)


# ------------------------------------------------------------------ muscle (2026-12-19: pecs + bench press)
ACTIN = (250, 236, 200)        # thin filaments
MYOSIN = (236, 96, 120)        # thick filaments
ZDISC = (120, 225, 255)
FIBRE = (128, 44, 56)          # muscle fibre body
FIBRE_HI = (170, 70, 82)
SARCO = (255, 170, 185)        # the fibre's outer membrane (sarcolemma)
LAMINA = (150, 160, 190)       # basal lamina, the sleeve outside the membrane
SATELLITE = (120, 255, 170)
IMMUNE = (255, 236, 170)
PEC_C = (255, 168, 51)         # clavicular head (same colours as the 3D plates)
PEC_S = (237, 64, 64)          # sternocostal head
SKIN = (196, 208, 222)
STEEL = (176, 186, 204)


def _txt(can, text, x, y, size=24, col=(235, 240, 250), max_w=600, box=None, op=1.0, left=False):
    """Text centred on (x, y); left=True puts the text's left edge at x instead. Returns (w, h)."""
    from compose import text_sprite
    stroke = 2 if size < 30 else 3
    spr = text_sprite(text, size, max_w, fill=col, stroke=stroke, box=box)
    pad = stroke + (22 if box else 8)
    _blit(can, spr, x + spr.shape[1] / 2 - pad if left else x, y, op)
    return spr.shape[1], spr.shape[0]


def _ik(S, Hn, L1, L2, out):
    """Elbow of a two-bone arm from shoulder S to hand Hn; out = +1 / -1 picks the elbow on that side."""
    dx, dy = Hn[0] - S[0], Hn[1] - S[1]
    d = max(1e-6, min(L1 + L2 - 1e-3, math.hypot(dx, dy)))
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    hh = math.sqrt(max(0.0, L1 * L1 - a * a))
    ux, uy = dx / d, dy / d
    px, py = S[0] + a * ux, S[1] + a * uy
    e1, e2 = (px - uy * hh, py + ux * hh), (px + uy * hh, py - ux * hh)
    return e1 if (e1[0] - S[0]) * out > (e2[0] - S[0]) * out else e2


def bench_phase(t, down=1.8, hold=0.35, up=1.0, top=0.45):
    """One repetition: returns (q, phase) with q = 0 arms out .. 1 bar at the chest."""
    x = t % (down + hold + up + top)
    if x < down:
        return sm(x / down), "down"
    if x < down + hold:
        return 1.0, "down"
    if x < down + hold + up:
        return 1.0 - sm((x - down - hold) / up), "up"
    return 0.0, "up"


def k_bench(can, t, u, fx):
    """Bench press seen from the head end. As the bar comes down the upper arms swing out and the pec bands
    (breastbone -> upper arm) get longer while they still carry the load. A drawing, not to scale."""
    h, w = can.shape[:2]
    sx, sy = w / 1000.0, h / 460.0
    P = lambda x, y: (int(x * sx), int(y * sy))
    # rep_* (not "hold": compose.py reads fx["hold"] as "keep this fx to the end of the shot group")
    q, phase = bench_phase(t, fx.get("rep_down", 1.8), fx.get("rep_hold", 0.35), fx.get("rep_up", 1.0),
                           fx.get("rep_top", 0.45))
    cx = 500
    cv2.line(can, P(110, 442), P(890, 442), C(DIM, 0.55), 3, AA)                      # floor
    cv2.rectangle(can, P(474, 380), P(526, 442), C((62, 70, 92)), -1)                 # bench post
    cv2.rectangle(can, P(322, 356), P(678, 384), C((92, 102, 128)), -1)               # bench pad
    ybar = 64 + (224 - 64) * q
    L1, L2 = 125, 120
    cv2.ellipse(can, P(cx, 300), (int(150 * sx), int(62 * sy)), 0, 0, 360, C((52, 64, 92)), -1, AA)   # chest
    cv2.ellipse(can, P(cx, 300), (int(150 * sx), int(62 * sy)), 0, 0, 360, C(SKIN, 0.7), 3, AA)
    arms = []
    for side in (-1, 1):
        S = (cx + side * 150, 300)
        Hn = (S[0] + side * 30, ybar)
        E = _ik(S, Hn, L1, L2, side)
        I = (S[0] + 0.36 * (E[0] - S[0]), S[1] + 0.36 * (E[1] - S[1]))                # pec meets the upper arm
        Iu = (I[0], I[1] - 9)
        Il = (I[0], I[1] + 9)
        glow_k = 0.72 + 0.28 * q                                                       # brighter when stretched
        stern = np.array([P(cx + side * 5, 252), P(cx + side * 5, 318), P(*Il), P(*Iu)], np.int32)
        cv2.fillPoly(can, [stern], C(PEC_S, glow_k), AA)
        clav = np.array([P(cx + side * 12, 240), P(cx + side * 5, 256), P(*Iu), P(I[0], I[1] - 20),
                         P(cx + side * 100, 243)], np.int32)
        cv2.fillPoly(can, [clav], C(PEC_C, glow_k), AA)
        for j in range(5):                                                             # fibre lines
            y0 = 262 + j * 12
            cv2.line(can, P(cx + side * 6, y0), P(I[0], I[1] + (j - 2) * 3), C((255, 190, 190), 0.55 + 0.4 * q), 2, AA)
        arms.append((S, E, Hn, I))
    cv2.circle(can, P(cx, 344), int(36 * sx), C((70, 82, 112)), -1, AA)               # head (nearest to us)
    cv2.circle(can, P(cx, 344), int(36 * sx), C(SKIN, 0.7), 3, AA)
    for S, E, Hn, I in arms:
        cv2.line(can, P(*S), P(*E), C(SKIN, 0.92), int(26 * sx), AA)
        cv2.line(can, P(*E), P(*Hn), C(SKIN, 0.92), int(22 * sx), AA)
        cv2.circle(can, P(*E), int(14 * sx), C(SKIN), -1, AA)
        cv2.circle(can, P(*S), int(15 * sx), C(SKIN), -1, AA)
        side = 1 if S[0] > cx else -1                                                  # the pec ends ON the arm
        cv2.line(can, P(S[0] - side * 30, 276), P(*I), C(PEC_S, 0.72 + 0.28 * q), int(13 * sx), AA)
        cv2.circle(can, P(*I), int(8 * sx), C(PEC_C), -1, AA)
    cv2.line(can, P(cx - 336, ybar), P(cx + 336, ybar), C(STEEL), int(11 * sy), AA)   # bar + plates
    for side in (-1, 1):
        for x0, hh, ww in ((292, 62, 20), (318, 46, 14)):
            a, b = P(cx + side * x0 - ww / 2, ybar - hh), P(cx + side * x0 + ww / 2, ybar + hh)
            cv2.rectangle(can, a, b, C((40, 46, 62)), -1)
            cv2.rectangle(can, a, b, C(STEEL), 2, AA)
    for S, E, Hn, I in arms:
        cv2.circle(can, P(*Hn), int(15 * sx), C(SKIN), -1, AA)
    down = phase == "down"
    for side in (-1, 1):                                                               # arrows along the pecs
        xa, xb = cx + side * 34, cx + side * 104
        if not down:
            xa, xb = xb, xa
        cv2.arrowedLine(can, P(xa, 287), P(xb, 287), (20, 14, 10), 10, AA, tipLength=0.36)
        cv2.arrowedLine(can, P(xa, 287), P(xb, 287), C(WHITE if down else CYAN), 5, AA, tipLength=0.36)
    box_on, box_off = (70, 40, 14, 235), (40, 26, 16, 200)
    _txt(can, "BAR DOWN\nPECS *LENGTHEN*", 158 * sx, 392 * sy, size=27, max_w=320, box=box_on if down else box_off,
         op=1.0 if down else 0.4)
    _txt(can, "BAR UP\nPECS *SHORTEN*", 842 * sx, 392 * sy, size=27, max_w=320, box=box_on if not down else box_off,
         op=1.0 if not down else 0.4)


def k_bars(can, t, u, fx):
    """Horizontal bars. Every number is fixed text taken from the spec (nothing counts up)."""
    h, w = can.shape[:2]
    bars = fx["bars"]
    vmax = float(fx.get("max", max(b["value"] for b in bars)))
    top, bot = h * fx.get("top", 0.06), h * fx.get("bottom", 0.84)
    row = (bot - top) / len(bars)
    x0, x1 = w * 0.05, w * fx.get("right", 0.72)
    bh = min(row * 0.36, 60)
    for i, b in enumerate(bars):
        # the row name and an empty 0-100 track are there from the start; the bar fills at its own time
        # ("at" seconds per bar, else delay + i * stagger), and its fixed value text arrives with it
        a = sm((t - b.get("at", fx.get("delay", 0.2) + i * fx.get("stagger", 0.55))) / 0.4)
        y = top + row * (i + 0.62)
        col = tuple(b.get("color", PLT_ON))
        _txt(can, b["label"], x0, y - bh / 2 - 26, size=fx.get("label_size", 27), max_w=w * 0.9, op=sm(t / 0.3), left=True)
        cv2.rectangle(can, (int(x0), int(y - bh / 2)), (int(x1), int(y + bh / 2)), C((70, 78, 100)), 2, AA)
        if a <= 0.02:
            continue
        L = (x1 - x0) * b["value"] / vmax
        cv2.rectangle(can, (int(x0), int(y - bh / 2)), (int(x0 + L * a), int(y + bh / 2)), C(col), -1)
        cv2.rectangle(can, (int(x0), int(y - bh / 2)), (int(x0 + L * a), int(y + bh / 2)), C(WHITE, 0.8), 2, AA)
        if a > 0.6:
            # the value sits 18 px right of its bar; if it would run across the end of the 0-100 track, it goes
            # 12 px right of the track end instead (fact-check polish 2026-12-19: the track edge cut through "82%")
            from compose import text_sprite
            vs = fx.get("value_size", 54)
            tw = text_sprite(b["text"], vs, 400, fill=col, stroke=3 if vs >= 30 else 2).shape[1] - 2 * (
                (3 if vs >= 30 else 2) + 8)
            tx = x0 + L + 18
            if tx <= x1 + 6 and tx + tw >= x1 - 6:
                tx = x1 + 12
            _txt(can, b["text"], tx, y, size=vs, col=col, max_w=400, op=(a - 0.6) / 0.4, left=True)
    if fx.get("note"):
        _txt(can, fx["note"], x0, h * 0.925, size=fx.get("note_size", 23), col=(205, 215, 235), max_w=w * 0.9, left=True)


def _zdisc(can, x, y0, y1, smear, seed, k=1.0):
    """A Z-disc: one crisp zigzag line, or, when smear > 0, widened and wavy ('streaming')."""
    rnd = random.Random(seed)
    n = 9
    if smear < 0.05:
        pts = [(x + (5 if i % 2 else -5), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
        cv2.polylines(can, [np.array(pts, np.int32)], False, C(ZDISC, k), 6, AA)
        return
    for j in range(7):                                    # several loose strands instead of one line
        off = (j - 3) * 9.0 * smear
        ph = rnd.uniform(0, 6.283)
        amp = 5 + 20 * smear * rnd.uniform(0.5, 1.0)
        pts = []
        for i in range(25):
            f = i / 24
            pts.append((x + off + amp * math.sin(ph + f * (5 + j)), y0 + (y1 - y0) * f))
        cv2.polylines(can, [np.array(pts, np.int32)], False, C(ZDISC, k * (0.95 - 0.07 * abs(j - 3))),
                      5 if j == 3 else 3, AA)


def _sarcomere(can, xa, xb, yc, hh, L0, sa=0.0, sb=0.0, seed=0, k=1.0, rows=4):
    """One sarcomere between the Z-discs at xa and xb. Thin filaments reach in from both discs, thick
    filaments sit in the middle. sa / sb = how smeared the left / right disc is (its filaments sit askew)."""
    rnd = random.Random(seed * 13 + 5)
    xm = (xa + xb) / 2
    La, Lm = L0 * 0.40, L0 * 0.60
    dy = 2 * hh / (rows + 0.6)
    cv2.line(can, (int(xm), int(yc - hh * 0.86)), (int(xm), int(yc + hh * 0.86)), C(MYOSIN, 0.45 * k), 3, AA)   # M line
    for r in range(rows + 1):                             # thin filaments (actin)
        y = yc - hh + dy * (r + 0.3)
        ja, jb = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
        cv2.line(can, (int(xa), int(y + 9 * sa * ja)), (int(xa + La), int(y + 16 * sa * jb)), C(ACTIN, k), 3, AA)
        cv2.line(can, (int(xb), int(y + 9 * sb * jb)), (int(xb - La), int(y + 16 * sb * ja)), C(ACTIN, k), 3, AA)
    for r in range(rows):                                 # thick filaments (myosin)
        y = yc - hh + dy * (r + 0.8)
        cv2.line(can, (int(xm - Lm / 2), int(y)), (int(xm + Lm / 2), int(y)), C(MYOSIN, k), 9, AA)


def k_sarcomere(can, t, u, fx):
    """Two myofibrils, three sarcomeres each (electron-microscope view, drawn). mode:
    'intact'  the units at rest; 'damage' they are pulled longer under load, then the Z-discs listed in
    'hit' smear ('Z-disc streaming'); 'repair' the smeared discs sharpen again while new protein arrives."""
    h, w = can.shape[:2]
    mode = fx.get("mode", "intact")
    r0, r1 = fx.get("region", [0.04, 0.96])
    X0, X1 = w * r0, w * r1
    hit = {int(a): float(b) for a, b in fx.get("hit", {"1": 0.7, "2": 1.0}).items()}
    at = fx.get("at", 1.3)
    if mode == "damage":
        stretch = sm(t / max(0.1, at)) * (1 - 0.45 * sm((t - at - 0.6) / 1.2))
        smear = sm((t - at) / 0.9)
    elif mode == "repair":
        stretch = 0.0
        smear = 1.0 - sm(seg(u, fx.get("from", 0.12), fx.get("to", 0.8)))
    else:
        stretch, smear = 0.10 * (0.5 + 0.5 * math.sin(t * 2.0)), 0.0
    n = 3
    L0 = (X1 - X0 - 90) / (n * 1.2)                   # room for the full stretch and the arrows
    Ls = L0 * (1.0 + 0.2 * stretch)
    xs0 = (X0 + X1) / 2 - n * Ls / 2
    rows = [(h * 0.36, 0), (h * 0.69, 1)]             # both rows end above the tag in the bottom-right corner
    hh = h * 0.12
    for yc, m in rows:
        zs = [xs0 + i * Ls for i in range(n + 1)]
        sm_of = [smear * hit.get(i, 0.0) if m == 0 else 0.0 for i in range(n + 1)]
        for i in range(n):
            _sarcomere(can, zs[i], zs[i + 1], yc, hh, L0, sm_of[i], sm_of[i + 1], seed=i + 10 * m)
        for i, z in enumerate(zs):
            _zdisc(can, z, yc - hh * 1.05, yc + hh * 1.05, sm_of[i], seed=i + 7 * m)
        if mode == "damage" and stretch > 0.05 and smear < 0.5:      # pulled from both ends
            for sgn, xe in ((-1, zs[0]), (1, zs[-1])):
                cv2.arrowedLine(can, (int(xe + sgn * 6), int(yc)), (int(xe + sgn * (10 + 30 * stretch)), int(yc)),
                                C(PLT_ON), 5, AA, tipLength=0.5)
    if fx.get("marks", True):                             # name the Z-disc; name the smear once it shows
        yc = rows[0][0]
        zs = [xs0 + i * Ls for i in range(n + 1)]
        ytxt = yc - hh * 1.05 - 46
        cv2.line(can, (int(zs[0]), int(ytxt + 20)), (int(zs[0]), int(yc - hh * 1.05 - 4)), C(ZDISC), 3, AA)
        _txt(can, "Z-DISC", max(70, zs[0] + 10), ytxt, size=30, col=ZDISC, max_w=300)
        if smear > 0.5 and mode == "damage":
            xm_ = sum(zs[i] for i in hit) / max(1, len(hit))
            _txt(can, "Z-DISCS *SMEARED*", xm_, ytxt, size=30, max_w=420, op=(smear - 0.5) / 0.5)
    if mode == "repair":                                  # new protein arriving at the smeared discs (top row)
        yc = rows[0][0]
        zs = [xs0 + i * Ls for i in range(n + 1)]
        for i, v in hit.items():
            for j in range(9):
                ph = (t * 0.55 + j / 9.0) % 1.0
                ang = 6.283 * ((j * 37) % 100) / 100.0
                rr = (1 - ph) * h * 0.26
                if smear > 0.06:                        # full colour; the dot grows as it arrives (no dark fade)
                    disc(can, zs[i] + rr * math.cos(ang), yc + rr * math.sin(ang) * 0.8, 3 + 4 * ph, SATELLITE)


def k_fiber(can, t, u, fx):
    """One muscle fibre from the side: striped body, outer membrane, the thin sleeve around it (basal lamina),
    nuclei, and satellite cells resting between membrane and sleeve. mode 'break': a gap opens in the membrane.
    mode 'repair': immune cells arrive, the satellite cells multiply, the gap closes. Drawn, not to scale."""
    h, w = can.shape[:2]
    mode = fx.get("mode", "break")
    xa, xb, ya, yb = w * 0.03, w * 0.97, h * fx.get("y0", 0.40), h * fx.get("y1", 0.74)
    gx = w * fx.get("gap_x", 0.60)
    if mode == "break":
        gap = sm((t - fx.get("at", 0.7)) / 0.5)
        imm = sat = 0.0
    else:
        gap = 1.0 - sm(seg(u, 0.62, 0.95))
        imm = seg(u, 0.04, 0.42)
        sat = seg(u, 0.30, 0.80)
    cv2.rectangle(can, (int(xa), int(ya)), (int(xb), int(yb)), C(FIBRE), -1)
    for i, x in enumerate(np.arange(xa + 8, xb - 4, 15)):                   # striations
        cv2.line(can, (int(x), int(ya + 4)), (int(x), int(yb - 4)), C(FIBRE_HI, 0.95 if i % 2 else 0.6), 4, AA)
    for fx_, top in ((0.16, True), (0.44, False), (0.80, True), (0.93, False)):   # the fibre's own nuclei
        cv2.ellipse(can, (int(xa + (xb - xa) * fx_), int(ya + 20 if top else yb - 20)), (30, 11), 0, 0, 360,
                    C((96, 70, 150)), -1, AA)
    for y in (ya, yb):                                                       # membrane
        cv2.line(can, (int(xa), int(y)), (int(xb), int(y)), C(SARCO), 6, AA)
    for y in (ya - 22, yb + 22):                                             # basal lamina (dashed)
        for x in np.arange(xa, xb, 26):
            cv2.line(can, (int(x), int(y)), (int(min(xb, x + 15)), int(y)), C(LAMINA), 3, AA)
    if gap > 0.03:                                                           # the break in the membrane
        gw = 46 * gap
        cv2.rectangle(can, (int(gx - gw), int(ya - 6)), (int(gx + gw), int(ya + 7)), C((60, 18, 26)), -1)
        for sgn in (-1, 1):                                                  # the torn edges curl inward
            cv2.line(can, (int(gx + sgn * gw), int(ya)), (int(gx + sgn * (gw - 14 * gap)), int(ya + 22 * gap)),
                     C(SARCO), 6, AA)
        rp = (t % 1.3) / 1.3
        if gap > 0.6 and rp < 0.7:                                           # a full-colour ring (no dark fade)
            cv2.circle(can, (int(gx), int(ya)), int(40 + 60 * rp), C((255, 110, 110)), 3, AA)
        for j in range(5):                                                   # fluid from outside leaking in
            ph = (t * 0.45 + j / 5.0) % 1.0
            rr = 7 * gap * (1 - ph)
            if rr >= 2:
                disc(can, gx - 24 + 12 * j, ya - 34 + ph * 86, rr, CYAN)
    n_imm = int(round(imm * 4))                                              # immune cells, one by one
    for j in range(n_imm):
        x = gx - 84 + j * 56
        y = h * 0.20 + 12 * math.sin(t * 1.6 + j * 1.3)
        disc(can, x, y, 21, IMMUNE)
        disc(can, x - 6, y - 2, 8, (150, 110, 60))
        disc(can, x + 6, y + 3, 8, (150, 110, 60))
    cells = [0.20, 0.30]                                                     # two resting cells, then 3, then 4
    if sat > 0.34:
        cells = [0.18, 0.26, 0.34]
    if sat > 0.72:
        cells = [0.16, 0.23, 0.30, 0.37]
    for j, f in enumerate(cells):                                            # satellite cells on the fibre
        cv2.ellipse(can, (int(xa + (xb - xa) * f), int(yb + 11)), (27, 10), 0, 0, 360, C(SATELLITE), -1, AA)
        cv2.ellipse(can, (int(xa + (xb - xa) * f), int(yb + 11)), (11, 5), 0, 0, 360, C((40, 120, 80)), -1, AA)


def k_weeks(can, t, u, fx):
    """The Damas 2016 result as a table of words (no invented bar heights): rows x training week."""
    h, w = can.shape[:2]
    cols = fx.get("cols", ["WEEK 1", "WEEK 3", "WEEK 10"])
    rows = fx["rows"]                      # [{"label": ..., "cells": [[text, [r,g,b]], ...]}]
    focus = fx.get("focus")                # column indices kept bright (None = all)
    xs = [w * f for f in fx.get("xs", [0.455, 0.66, 0.865])]
    lx = w * 0.035
    hy = h * 0.11
    ys = [h * f for f in fx.get("ys", [0.37, 0.66])]
    for c, name in enumerate(cols):
        a = 1.0 if fx.get("instant") else sm((t - 0.15 - c * fx.get("stagger", 0.35)) / 0.3)
        if a <= 0.02:
            continue
        k = 1.0 if focus is None or c in focus else 0.38
        _txt(can, name, xs[c], hy, size=34, col=(255, 255, 255), max_w=300, op=a * k)
        for r, row in enumerate(rows):
            text, col = row["cells"][c]
            box = (int(col[0] * 0.42), int(col[1] * 0.42), int(col[2] * 0.42), 235)
            _txt(can, text, xs[c], ys[r], size=row.get("size", 31), max_w=260, box=box, op=a * k)
    for r, row in enumerate(rows):
        _txt(can, row["label"], lx, ys[r], size=row.get("label_size", 27), col=(215, 225, 245), max_w=w * 0.31, left=True)
    cv2.line(can, (int(w * 0.03), int(hy + 34)), (int(w * 0.97), int(hy + 34)), C(DIM, 0.7), 2, AA)


KINDS = {"flow": k_flow, "squeeze": k_squeeze, "mk": k_mk, "cube": k_cube, "plug": k_plug, "cascade": k_cascade,
         "envelope": k_envelope, "stages": k_stages, "curve": k_curve, "fibrin": k_fibrin, "coreshell": k_coreshell,
         "brakes": k_brakes, "contract": k_contract, "lysis": k_lysis, "heal": k_heal,
         "bench": k_bench, "bars": k_bars, "sarcomere": k_sarcomere, "fiber": k_fiber, "weeks": k_weeks}


def draw(kind, can, t, u, fx):
    KINDS[kind](can, t, u, fx)
