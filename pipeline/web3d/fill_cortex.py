#!/usr/bin/env python3
"""BodyParts3D has no inferior frontal gyrus, so the side of the frontal lobe shows a hole. Cortex is a layer about
2.5 mm thick on top of the white matter, and the atlas does have the white matter: this lifts the uncovered part of
the white matter surface by that much and writes it as FILL.stl, a stand-in for the missing gyrus.

usage: fill_cortex.py ATLAS_DIR [--mm 2.5] [--far 4.5]      (needs FMA61822.stl, the gyri and BP51 in ATLAS_DIR)"""
import argparse
import struct
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).parent))
from decimate import load, write  # noqa: E402

GYRI = ("FMA72653 FMA72654 FMA72655 FMA72656 FMA72661 FMA72662 FMA72665 FMA72666 FMA72667 FMA72668 FMA72669 FMA72670 FMA72685 FMA72686 FMA72687 "
        "FMA72688 FMA72717 FMA72718 FMA72800 FMA72801 FMA72804 FMA72805 FMA72975 FMA72976 FMA72977 FMA72978 BP51").split()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("atlas")
    ap.add_argument("--mm", type=float, default=2.5)
    ap.add_argument("--far", type=float, default=4.5)
    a = ap.parse_args()
    d = Path(a.atlas)
    w = load(str(d / "FMA61822.stl"))
    v, inv = np.unique(np.round(w.reshape(-1, 3), 3), axis=0, return_inverse=True)
    f = inv.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    vn = np.zeros_like(v)
    for k in range(3):
        np.add.at(vn, f[:, k], fn)
    vn /= np.maximum(np.linalg.norm(vn, axis=1, keepdims=True), 1e-9)
    gy = np.concatenate([load(str(d / f"{g}.stl")).reshape(-1, 3) for g in GYRI])
    dist = cKDTree(gy).query(v)[0]
    nb = [[] for _ in range(len(v))]
    for t in f:
        for k in range(3):
            nb[t[k]] += [t[(k + 1) % 3], t[(k + 2) % 3]]
    ex = np.clip((dist - a.far * .55) / (a.far * .45), 0, 1)                    # 1 = no cortex anywhere near
    side = (np.abs(v[:, 0]) > 22) & (v[:, 1] < -92) & (v[:, 1] > -160) & (v[:, 2] > 1543) & (v[:, 2] < 1600)
    ex = ex * side
    for _ in range(3):
        ex = np.array([(ex[i] + np.mean(ex[nb[i]])) / 2 if nb[i] else 0 for i in range(len(v))])
    out = v + vn * (a.mm * ex)[:, None]
    under = ex > .06
    for _ in range(3):                                                         # run on under the neighbouring gyri, so no edge shows
        under[f[under[f].any(1)].ravel()] = True
    keep = under[f].any(1)
    print(f"white matter {len(v)} points, {int((ex > .5).sum())} without cortex above them; fill {int(keep.sum())} faces")
    print("fill reaches", out[f[keep]].reshape(-1, 3).min(0).round(0), out[f[keep]].reshape(-1, 3).max(0).round(0))
    write(str(d / "FILL.stl"), out[f[keep]])


if __name__ == "__main__":
    main()
