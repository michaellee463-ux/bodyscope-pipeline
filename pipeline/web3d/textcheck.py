"""Does every text on screen stay long enough to read, inside the frame, without overlapping?

    python3 pipeline/web3d/textcheck.py <episode_dir>      (needs build/text_audit.json from render.js audit)

Rules (docs/PRODUCTION_STANDARDS.md and learnings.md): a text of 3 or more words that nobody speaks must be
readable (60% opacity or more) for at least 3 s and at least 0.3 s a word; any label at least 1.5 s.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

W, H, STEP = 1920, 1080, 0.1
READ = 0.60


def main(ep):
    ep = Path(ep)
    au = json.loads((ep / "build" / "text_audit.json").read_text())
    seen, order = defaultdict(float), {}
    for t, items in au:
        for it in items:
            key = (it["s"], it["g"], round(it["x"] / 40), round(it["y"] / 40))
            if it["a"] >= READ:
                seen[key] += STEP
            order.setdefault(key, t)
    notes = []
    for key, secs in sorted(seen.items(), key=lambda kv: order[kv[0]]):
        s, g = key[0], key[1]
        n = len(s.split())
        need = max(3.0, 0.3 * n) if n >= 3 and g not in ("cap", "src", "brand") else 1.5
        if g in ("cap", "src", "brand"):
            continue
        if secs + 1e-9 < need:
            notes.append(f"SHORT {order[key]:.1f}s {s!r} readable {secs:.1f}s, needs {need:.1f}s ({g})")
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
                if a[5] == b[5] and a[4] != b[4]:
                    continue
                ox = min(a[2], b[2]) - max(a[0], b[0])
                oy = min(a[3], b[3]) - max(a[1], b[1])
                if ox > 24 and oy > 14 and a[4] != b[4]:
                    notes.append(f"OVERLAP {t:.1f}s {a[4]!r} / {b[4]!r}")
    seen_note = {}
    for n in notes:
        kind, rest = n.split(" ", 1)
        key = (kind, rest.split("s ", 1)[-1][:90])
        seen_note.setdefault(key, n)
    notes = [v for _, v in sorted(seen_note.items())]
    lab = [v for k, v in seen.items() if k[1] not in ("cap", "src", "brand")]
    print(f"{len(seen)} texts, {len(notes)} notes; shortest {min(lab):.1f}s" if lab else "no texts")
    for n in notes[:40]:
        print(n)
    if not notes:
        print("OK: nothing flashes by, no overlaps, nothing outside the frame")


if __name__ == "__main__":
    main(sys.argv[1])
