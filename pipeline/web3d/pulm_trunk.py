#!/usr/bin/env python3
"""The atlas's pulmonary artery (FMA66326) is the whole tree into both lungs. For a heart on its own only the trunk and
its first two branches are wanted: keep what lies close to them, in one piece, and write PULM.stl.
Without it the heart (FMA7274) has an open hole where the right ventricle empties.

usage: pulm_trunk.py SRC_DIR OUT_DIR [--mm 1.6] [--left 40] [--right -14]"""
import argparse
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

sys.path.insert(0, str(Path(__file__).parent))
from decimate import load, shrink, write  # noqa: E402

LINES = [  # trunk, right branch (behind the aorta), left branch: mm, atlas frame
    [(33, -150, 1255), (30, -138, 1275), (22, -115, 1293)],
    [(22, -115, 1293), (0, -100, 1296), (-30, -92, 1293)],
    [(22, -115, 1293), (34, -95, 1300), (46, -80, 1300)],
]


def near(p, line):
    best = np.full(len(p), 1e9)
    for a, b in zip(line, line[1:]):
        a, b = np.array(a, float), np.array(b, float)
        u = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
        best = np.minimum(best, np.linalg.norm(p - (a + u[:, None] * (b - a)), axis=1))
    return best


def clip(t, n, d):
    """Cut triangles cleanly along the plane n.x = d and keep the side where n.x < d."""
    n = np.array(n, float)
    s = t @ n - d
    out = [t[(s < 0).all(1)]]
    for k in np.nonzero((s < 0).any(1) & (s >= 0).any(1))[0]:
        poly = []
        for i in range(3):
            j = (i + 1) % 3
            if s[k, i] < 0:
                poly.append(t[k, i])
            if (s[k, i] < 0) != (s[k, j] < 0):
                poly.append(t[k, i] + (t[k, j] - t[k, i]) * s[k, i] / (s[k, i] - s[k, j]))
        out += [np.array([[poly[0], poly[i], poly[i + 1]]]) for i in range(1, len(poly) - 1)]
    return np.concatenate(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--mm", type=float, default=1.6)
    ap.add_argument("--left", type=float, default=40, help="cut the left branch at this x (mm)")
    ap.add_argument("--right", type=float, default=-14, help="cut the right branch at this x (mm)")
    a = ap.parse_args()
    t = load(f"{a.src}/FMA66326.stl")
    c = t.mean(1)
    ok = (near(c, LINES[0]) < 25) | (near(c, LINES[1]) < 26) | (near(c, LINES[2]) < 26)
    t = clip(clip(t[ok], (1, 0, 0), a.left), (-1, 0, 0), -a.right)
    v, inv = np.unique(np.round(t.reshape(-1, 3), 3), axis=0, return_inverse=True)
    f = inv.reshape(-1, 3)
    n, lab = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v), len(v))), directed=False)
    big = np.bincount(lab).argmax()
    t = t[lab[f[:, 0]] == big]
    r = shrink(t, a.mm)
    write(f"{a.out}/PULM.stl", r)
    q = r.reshape(-1, 3)
    print(f"{len(t)} faces near the trunk in one piece of {n}, {len(r)} after thinning; from", q.min(0).round(0), "to", q.max(0).round(0))


if __name__ == "__main__":
    main()
