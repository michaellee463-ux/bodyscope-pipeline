"""Stomach, duodenum and the rest of the small intestine with one extra number per point: how far along the way it lies.
usage: make_models.py STL_DIR OUT_DIR   (BodyParts3D STL files in, GUT_*.bin out; OUT_DIR is the ATLAS_DIR the renderer reads)

s runs 0..1 through the stomach (top to outlet), 1..1.4 through the duodenum, 1.4..4 through the rest. In the stomach and the
duodenum it is the walking distance over the surface; jejunum and ileum come as loose loops in this atlas, so there it is
simply the height (the order of the loops is not in the data: the video says "path simplified"). c is the middle of the tube.
Format: uint32 points, uint32 indices, then float32 xyz, s, c xyz and uint32 indices, in scene units."""
import sys
from pathlib import Path

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline" / "web3d"))
from decimate import load  # noqa: E402

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])


def mesh(i):
    t = load(SRC / f"{i}.stl")
    v, inv = np.unique(np.round(t.reshape(-1, 3), 3), axis=0, return_inverse=True)
    return v, inv.reshape(-1, 3)


def walk(v, f, start):
    e = np.vstack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]])
    w = np.linalg.norm(v[e[:, 0]] - v[e[:, 1]], axis=1) + 1e-6
    return dijkstra(coo_matrix((w, (e[:, 0], e[:, 1])), shape=(len(v),) * 2).tocsr(), False, int(np.linalg.norm(v - start, axis=1).argmin()))


def middle(v, s, n=48, smooth=2.2):
    b = np.clip((s * n).astype(int), 0, n - 1)
    c = np.array([v[b == k].mean(0) if (b == k).any() else [np.nan] * 3 for k in range(n)])
    for j in range(3):
        ok = ~np.isnan(c[:, j])
        c[:, j] = gaussian_filter1d(np.interp(np.arange(n), np.arange(n)[ok], c[ok, j]), smooth, mode="nearest")
    return c, np.stack([np.interp(s * n - .5, np.arange(n), c[:, j]) for j in range(3)], 1)


scene = lambda p: np.stack([p[:, 0], p[:, 2], -p[:, 1]], 1) * .01


def save(name, v, f, s, c):
    with open(OUT / name, "wb") as h:
        h.write(np.array([len(v), f.size], "<u4").tobytes())
        for a in (scene(v), s, scene(c)):
            h.write(np.asarray(a, "<f4").tobytes())
        h.write(f.astype("<u4").tobytes())
    print(name, len(v), len(f))


line = []
v, f = mesh("FMA7148")                                        # stomach: its outlet is the lowest point on the right
out = np.array([-28, -156, 1085.])
d = walk(v, f, out)
s = 1 - d / d.max()
cl, c = middle(v, s)
save("GUT_STOMACH.bin", v, f, s, c)
line += [(x, *p) for x, p in zip((np.arange(48) + .5) / 48, scene(cl))]
v, f = mesh("FMA7206")
d = walk(v, f, out)
s = d / d.max()
cl, c = middle(v, s)
save("GUT_DUODENUM.bin", v, f, 1 + .4 * s, c)
line += [(1 + .4 * x, *p) for x, p in zip((np.arange(48) + .5) / 48, scene(cl))]
a, fa = mesh("FMA7207")
b, fb = mesh("FMA7208")
v, f = np.vstack([a, b]), np.vstack([fa, fb + len(a)])
z = v[:, 2]
s = 1.4 + 2.6 * (z.max() - z) / (z.max() - z.min())
save("GUT_SMALL.bin", v, f, s, v)
import json  # noqa: E402
(OUT / "GUT_LINE.json").write_text(json.dumps([[round(float(q), 4) for q in p] for p in line]))
print("line", line[0], line[47], line[48], line[-1])
