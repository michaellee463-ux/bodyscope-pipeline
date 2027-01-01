"""Does every text on screen stay long enough to read, inside the frame, without overlapping?

    python3 pipeline/web3d/textcheck.py <episode_dir>      (needs build/text_audit.json from render.js audit)

Rules (docs/PRODUCTION_STANDARDS.md and learnings.md): a text of 3 or more words that nobody speaks must be
readable (60% opacity or more) for at least 3 s and at least 0.3 s a word; any label at least 1.5 s. A text counts
as spoken when the narrator says every one of its words while it is on screen (0.7 s of slack at both ends).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

STEP = 0.1
READ = 0.60
SKIP = ("cap", "src", "brand", "clock", "count")      # captions are spoken; clocks and count-ups change on purpose
SAFE = (40, 110, 950, 1490)                            # Shorts: the app covers the rest of the frame


def main(ep):
    ep = Path(ep)
    au = json.loads((ep / "build" / "text_audit.json").read_text())
    tl = json.loads((ep / "build" / "timeline.json").read_text())
    W, H, short = tl.get("w", 1920), tl.get("h", 1080), tl.get("kind") == "short"
    runs = defaultdict(list)             # (text, group) -> [[first, last second it is readable], ...]
    for t, items in au:
        for it in items:
            if it["a"] >= READ and it["g"] not in SKIP:
                r = runs[(it["s"], it["g"])]
                if r and t - r[-1][1] < 0.25:
                    r[-1][1] = t
                else:
                    r.append([t, t])
    end, notes = au[-1][0], []
    clean = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())
    said = [(w["t"], clean(w["w"])) for l in tl["lines"] for w in l.get("words", [])]
    spoken = lambda s, a0, a1: {clean(w) for w in s.split()} <= {w for t, w in said if a0 - .7 <= t <= a1 + .7} | {""}
    for (s, g), rs in sorted(runs.items(), key=lambda kv: kv[1][0][0]):
        n = len(s.split())
        for a0, a1 in rs:
            need = max(3.0, 0.3 * n) if n >= 3 and not spoken(s, a0, a1) else 1.5
            if a1 - a0 + STEP + 1e-9 < need and a1 < end:
                notes.append(f"SHORT {a0:.1f}s {s!r} readable {a1 - a0 + STEP:.1f}s, needs {need:.1f}s ({g})")
    # outside the frame / overlapping boxes at the same moment
    for t, items in au:
        boxes = []
        band = None                      # the caption band and source line: nothing else may sit in it
        for it in items:
            if it["a"] >= READ and it["g"] in ("cap", "src"):
                w = it.get("w") or len(it["s"]) * it["size"] * 0.56
                h = it.get("h") or it["size"] * 1.2
                x0 = it["x"] - (w / 2 if it["al"] == "c" else w if it["al"] == "r" else 0)
                bb = (x0, it["y"] - h / 2, x0 + w, it["y"] + h / 2)
                band = bb if band is None else (min(band[0], bb[0]), min(band[1], bb[1]),
                                                max(band[2], bb[2]), max(band[3], bb[3]))
        for it in items:
            if short and it["a"] >= READ and it["s"].strip():
                w = it.get("w") or 0
                x0 = it["x"] - (w / 2 if it["al"] == "c" else w if it["al"] == "r" else 0)
                if x0 < SAFE[0] - 1 or x0 + w > SAFE[2] + 1 or it["y"] - it["h"] / 2 < SAFE[1] - 1 or it["y"] + it["h"] / 2 > SAFE[3] + 1:
                    notes.append(f"UNSAFE {t:.1f}s {it['s']!r} x {x0:.0f}..{x0 + w:.0f} y {it['y'] - it['h'] / 2:.0f}..{it['y'] + it['h'] / 2:.0f}")
            if it["a"] < READ or it["g"] in ("src", "brand", "cap"):
                continue
            w = it.get("w") or len(it["s"]) * it["size"] * 0.56
            h = it.get("h") or it["size"] * 1.2
            x0 = it["x"] - (w / 2 if it["al"] == "c" else w if it["al"] == "r" else 0)
            b = (x0, it["y"] - h / 2, x0 + w, it["y"] + h / 2, it["s"], it["g"])
            if b[0] < -20 or b[2] > W + 20 or b[1] < -10 or b[3] > H + 10:
                notes.append(f"OUTSIDE {t:.1f}s {it['s']!r} x {b[0]:.0f}..{b[2]:.0f} y {b[1]:.0f}..{b[3]:.0f}")
            if band is not None:
                ox = min(b[2], band[2]) - max(b[0], band[0])
                oy = min(b[3], band[3]) - max(b[1], band[1])
                if ox > 24 and oy > 8:
                    notes.append(f"UNDER CAPTION {t:.1f}s {it['s']!r}")
            boxes.append(b)
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                ox = min(a[2], b[2]) - max(a[0], b[0])
                oy = min(a[3], b[3]) - max(a[1], b[1])
                if ox > 24 and oy > (20 if a[5] == b[5] else 14) and a[4] != b[4]:
                    notes.append(f"OVERLAP {t:.1f}s {a[4]!r} / {b[4]!r}")
    seen_note = {}
    for n in notes:
        kind, rest = n.split(" ", 1)
        key = (kind, rest.split("s ", 1)[-1][:90])
        seen_note.setdefault(key, n)
    notes = [v for _, v in sorted(seen_note.items())]
    lab = [a1 - a0 + STEP for rs in runs.values() for a0, a1 in rs]
    print(f"{len(runs)} texts, {len(notes)} notes; shortest {min(lab):.1f}s" if lab else "no texts")
    for n in notes[:40]:
        print(n)
    if not notes:
        print("OK: nothing flashes by, no overlaps, nothing outside the frame")


if __name__ == "__main__":
    main(sys.argv[1])
