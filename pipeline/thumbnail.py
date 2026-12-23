"""Shorts thumbnail (1080x1920 JPEG) from one of the episode's plates.  python pipeline/thumbnail.py <episode_dir>

spec.json["thumbnail"]: {"shot": plate id, "zoom": 1.25, "center": [x, y] on the plate (0..1),
                         "top": text, "bottom": text, "mark": anchor name for the glowing pill (optional),
                         "sprite": "pill" (default) or "gum"}
*word* = accent colour, \\n = line break.
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from compose import ACCENT, H, W, blit, glow, make_gum, make_pill, plate, rotated, text_sprite  # noqa: E402

BIG_PILL = make_pill(250)
BIG_GUM = make_gum(240)   # drawn at full size: scaling the small sprite up inside its own canvas clips it


def main_long(ep, spec):
    """Long-form thumbnail: 1280x720 JPEG. Drawn at 1920x1080 (the video frame), then resized.
    spec["thumbnail"]: shot, zoom, center, mark (anchor for a red glow), text (*word* = accent), text_y,
    text_x, text_w, band (False = no dark band), shade [x0, x1] (dark strip behind a stacked text block),
    erase [[x0, y0, x1, y1], ...] (1920x1080 frame pixels filled in from the background around them),
    inset {kind, p, x, y, r} = a round magnifier with a drawn diagram (pipeline/diagrams.py), tag."""
    import compose
    import diagrams
    compose.set_format("long")
    th = spec["thumbnail"]
    base, _, meta = compose.plate(ep, th["shot"])
    PH, PW = base.shape[:2]
    W, H = compose.W, compose.H
    z = th.get("zoom", 1.0)
    cx, cy = th.get("center", [0.5, 0.5])
    w, h = PW / z, PH / z
    x0 = min(PW - w, max(0.0, cx * PW - w / 2))
    y0 = min(PH - h, max(0.0, cy * PH - h / 2))
    s = W / w
    frame = cv2.warpAffine(base, np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]]), (W, H),
                           flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    frame = cv2.convertScaleAbs(frame, alpha=1.15, beta=4)
    for ex0, ey0, ex1, ey1 in th.get("erase", []):   # frame pixels: paint out a stray model piece cut off by the crop
        m = np.zeros(frame.shape[:2], np.uint8)
        m[max(0, ey0):ey1, max(0, ex0):ex1] = 255
        frame = cv2.inpaint(frame, m, 5, cv2.INPAINT_TELEA)
    mx = my = None
    if th.get("mark"):
        ax, ay = meta["anchors"][th["mark"]]
        mx, my = (ax * PW - x0) * s, (ay * PH - y0) * s
        compose.glow(frame, mx, my, 120, (255, 60, 60), 1.0)
        compose.glow(frame, mx, my, 50, (255, 120, 110), 1.0)
    ins = th.get("inset")
    if ins:
        R = ins.get("r", 320)
        n = 2 * R
        can = np.empty((n, n, 3), np.uint8)
        can[:] = (40, 22, 12)
        diagrams.draw(ins["kind"], can, ins.get("t", 2.0), 1.0, {"p": [ins.get("p", 3.0), ins.get("p", 3.0)]})
        m = np.zeros((n, n), np.uint8)
        cv2.circle(m, (R, R), R - 2, 255, -1, cv2.LINE_AA)
        if mx is not None:
            cv2.line(frame, (int(mx), int(my)), (int(ins["x"] - R * 0.7), int(ins["y"] - R * 0.7)), (255, 225, 120), 6, cv2.LINE_AA)
        compose.blit(frame, np.dstack([can, m]), ins["x"], ins["y"])
        cv2.circle(frame, (int(ins["x"]), int(ins["y"])), R, (255, 225, 120), 8, cv2.LINE_AA)
    if th.get("text"):
        y = th.get("text_y", 900)
        if th.get("band", True):                 # a dark band behind a line of text across the frame
            band = frame[max(0, y - 190):min(H, y + 190)]
            ramp = 1 - 0.55 * np.sin(np.linspace(0, np.pi, band.shape[0], dtype=np.float32))[:, None, None]
            band[:] = (band * ramp).astype(np.uint8)
        if th.get("shade"):                      # [x0, x1]: a dark vertical strip behind a stacked text block
            a, b = th["shade"]
            strip = frame[:, a:b]
            ramp = 1 - th.get("shade_k", 0.5) * np.sin(np.linspace(0, np.pi, b - a, dtype=np.float32))[None, :, None]
            strip[:] = (strip * ramp).astype(np.uint8)
        # text_x / text_w: centre and largest width of the text block (default: one line across the frame)
        compose.blit(frame, compose.text_sprite(th["text"], th.get("size", 150), th.get("text_w", 1800), stroke=16),
                     th.get("text_x", W / 2), y)
    if th.get("tag"):
        spr = compose.text_sprite(th["tag"], 30, 800, fill=(205, 215, 235), stroke=3, box=(30, 18, 10, 230))
        compose.blit(frame, spr, ins["x"], ins["y"] + ins.get("r", 320) + 30)
    out = ep / "thumbnail.jpg"
    small = cv2.resize(frame, (1280, 720), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(out), small, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("thumbnail (1280x720) ->", out)


def main(ep):
    ep = Path(ep)
    spec = json.loads((ep / "spec.json").read_text())
    if spec.get("format") == "long":
        return main_long(ep, spec)
    th = spec["thumbnail"]
    base, _, meta = plate(ep, th["shot"])
    PH, PW = base.shape[:2]
    z = th.get("zoom", 1.2)
    cx, cy = th.get("center", [0.5, 0.5])
    w, h = PW / z, PH / z
    x0 = min(PW - w, max(0.0, cx * PW - w / 2))
    y0 = min(PH - h, max(0.0, cy * PH - h / 2))
    s = W / w
    frame = cv2.warpAffine(base, np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]]), (W, H),
                           flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
    frame = cv2.convertScaleAbs(frame, alpha=1.12, beta=4)
    if th.get("mark"):
        ax, ay = meta["anchors"][th["mark"]]
        x, y = (ax * PW - x0) * s, (ay * PH - y0) * s
        glow(frame, x, y, 230, ACCENT, 0.9)
        glow(frame, x, y, 120, ACCENT, 1.0)
        blit(frame, rotated(BIG_GUM, 10) if th.get("sprite") == "gum" else rotated(BIG_PILL, 35), x, y)
    for key, y, size in (("top", 330, 150), ("bottom", 1560, 118)):
        if th.get(key):
            band = frame[max(0, y - 330):y + 330]   # soft dark wash behind the words, fading out above and below
            ramp = 1 - 0.5 * np.sin(np.linspace(0, np.pi, band.shape[0], dtype=np.float32))[:, None, None]
            band[:] = (band * ramp).astype(np.uint8)
            blit(frame, text_sprite(th[key], size, 1000, stroke=16), W / 2, y)
    out = ep / "thumbnail.jpg"
    cv2.imwrite(str(out), frame, [cv2.IMWRITE_JPEG_QUALITY, 92])
    print("thumbnail ->", out)


if __name__ == "__main__":
    main(sys.argv[1])
