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


def main(ep):
    ep = Path(ep)
    th = json.loads((ep / "spec.json").read_text())["thumbnail"]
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
