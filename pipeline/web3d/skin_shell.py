#!/usr/bin/env python3
"""BodyParts3D's skin (FMA7163) is a double-walled mesh with a rough inside. Keep only the outer wall, and cut
plain swim shorts to go over it.   usage: skin_shell.py FMA7163.stl OUT_DIR"""
import sys
import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import ConvexHull
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from decimate import load, shrink, write

src, out = sys.argv[1], sys.argv[2]
t = load(src)
VX = 1.8
v = t.reshape(-1, 3); lo = v.min(0) - 6 * VX; dim = np.ceil((v.max(0) + 6 * VX - lo) / VX).astype(int)
occ = np.zeros(dim, bool)
def mark(p):
    i = ((p - lo) / VX).astype(int); occ[i[:, 0], i[:, 1], i[:, 2]] = True
# fill the voxels a triangle crosses: sample it finer than one voxel, or the wall leaks
el = np.max([np.linalg.norm(t[:, a] - t[:, b], axis=1) for a, b in ((0, 1), (1, 2), (0, 2))], axis=0)
nn = np.clip(np.ceil(el / (0.6 * VX)).astype(int), 1, 60)
for n_ in np.unique(nn):
    q = t[nn == n_]
    for a in range(n_ + 1):
        for b in range(n_ + 1 - a):
            mark((q[:, 0] * a + q[:, 1] * b + q[:, 2] * (n_ - a - b)) / n_)
# the mouth, nose and ears open into the inside, so close every gap up to 2*CL voxels before finding the outside,
# then let the outside grow back into the folds (never through the surface)
CL = int(sys.argv[3]) if len(sys.argv) > 3 else 11
lab, n = ndi.label(~ndi.binary_dilation(occ, iterations=CL))
outside = ndi.binary_dilation(lab == lab[0, 0, 0], iterations=CL + (int(sys.argv[4]) if len(sys.argv) > 4 else 14), mask=~occ)
# the armpits are deep, narrow folds: let the outside run right up into them, or the wall ends in dark splinters there
ax = np.zeros_like(occ); bx = lambda v_, k: np.clip(((np.array(v_) - lo[k]) / VX).astype(int), 0, dim[k])
(z0, z1) = bx((1020, 1420), 2)
for xs in ((95, 260), (-260, -95)):
    x0, x1 = bx(xs, 0); ax[x0:x1, :, z0:z1] = True
outside |= ndi.binary_dilation(outside & ax, iterations=90, mask=~occ & ax)
near = ndi.binary_dilation(outside, iterations=1, structure=np.ones((3, 3, 3)))
c = t.mean(1); i = ((c - lo) / VX).astype(int)
keep = near[i[:, 0], i[:, 1], i[:, 2]]
# and the face has to look outwards: step off along its normal and land in the outside
nr = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9)
hit = np.zeros(len(t), bool)
for d in (1.2, 1.8, 2.4):
    j = ((c + nr * VX * d - lo) / VX).astype(int); hit |= outside[j[:, 0], j[:, 1], j[:, 2]]
keep &= hit
shell = t[keep]
# loose chips (bits of the inside wall where the skin is thin) go: keep pieces of 1,500 faces or more
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
_, iv = np.unique(np.round(shell.reshape(-1, 3), 3), axis=0, return_inverse=True); fi = iv.reshape(-1, 3)
nv = fi.max() + 1; e = np.vstack([fi[:, :2], fi[:, 1:]])
_, cc = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(nv, nv)), directed=False)
fc = cc[fi[:, 0]]; big = np.bincount(fc) >= 1500; print('pieces', len(big), 'kept', big.sum(), 'faces dropped', int((~big[fc]).sum())); shell = shell[big[fc]]
print('faces', len(t), 'outer', len(shell))

# ---- shorts: per height, the convex outline of each half of the hips, a little larger than the body
p = np.vstack([shell.reshape(-1, 3), shell.mean(1), (shell[:, 0] + shell[:, 1]) / 2, (shell[:, 1] + shell[:, 2]) / 2, (shell[:, 0] + shell[:, 2]) / 2])
Z0, Z1, N = 655.0, 962.0, 64
hs = np.arange(Z0, Z1 + 1, 6.0)
front = lambda z, x0, x1: np.percentile(p[(np.abs(p[:, 2] - z) < 6) & (np.abs(p[:, 0]) >= x0) & (np.abs(p[:, 0]) < x1), 1], 2)
belly = front(905, 0, 25); print('front centre 950/905', front(950, 0, 25).round(), belly.round(), 'thigh front 700', front(700, 70, 110).round())
def ring(z, side):
    q = p[(np.abs(p[:, 2] - z) < 6) & (np.abs(p[:, 0]) < np.interp(z, [655, 800, 962], [205, 200, 172])) & (p[:, 0] * side > -4)][:, :2]   # the arms hang outside this
    if z < 905:                                             # leave out the middle of the front: plain cloth there
        thigh = q[np.abs(q[:, 0]) > 62]
        yf = np.percentile(thigh[:, 1], 3) if len(thigh) else -150
        q = q[~((np.abs(q[:, 0]) < 62) & (q[:, 1] < yf + 60))]
    yc = front(z, 0, 25) if z >= 905 else np.interp(z, [655, 905], [yf + 8, belly])      # cloth straight down from the belly
    q = np.vstack([q, [[side * -2.0, yc], [side * 30.0, yc]]])
    h = q[ConvexHull(q).vertices]
    cen = np.array([side * 88.0, -78.0])
    ang = np.linspace(0, 2 * np.pi, N, endpoint=False); r = np.zeros(N)
    hh = np.vstack([h, h[:1]])
    for k, a in enumerate(ang):
        d = np.array([np.cos(a), np.sin(a)]); best = 0
        for a0, a1 in zip(hh[:-1], hh[1:]):
            e = a1 - a0; den = d[0] * e[1] - d[1] * e[0]
            if abs(den) < 1e-9: continue
            w = a0 - cen; s_ = (w[0] * e[1] - w[1] * e[0]) / den; u = (w[0] * d[1] - w[1] * d[0]) / den
            if s_ > 0 and -1e-6 <= u <= 1 + 1e-6: best = max(best, s_)
        r[k] = best
    return cen, ang, r
tri = []
for side in (1, -1):
    R = []; cen = None
    for z in hs:
        cen, ang, r = ring(z, side); R.append(r)
    R = np.array(R)
    R = ndi.gaussian_filter(R, (3.0, 1.2), mode=('nearest', 'wrap'))
    flare = np.interp(hs, [Z0, 800, Z1], [13, 8, 5])[:, None]
    R = R + flare
    P = np.stack([cen[0] + R * np.cos(ang), cen[1] + R * np.sin(ang), np.repeat(hs[:, None], N, 1)], -1)
    for a in range(len(hs) - 1):
        for k in range(N):
            m = (k + 1) % N
            q = [P[a, k], P[a, m], P[a + 1, m], P[a + 1, k]]
            tri += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]] if side else []
# the skin under the shorts is cut away
cx = np.abs(shell.mean(1)); zc = shell.mean(1)[:, 2]
under = (zc > Z0 + 8) & (zc < 922) & (cx[:, 0] < np.interp(zc, [655, 800, 962], [205, 200, 172]))
under |= (cx[:, 0] < 70) & (shell.mean(1)[:, 1] < -120) & (zc > 640) & (zc < 959)       # front centre: no skin may show through the shorts
def close_holes(t, n):
    """Close every hole of up to n edges (armpits, nostrils, soles). The cut under the shorts is larger and stays open."""
    import pymeshfix                                         # pip install pymeshfix
    v, f = np.unique(np.round(t.reshape(-1, 3), 2), axis=0, return_inverse=True); f = f.reshape(-1, 3)
    m = pymeshfix.PyTMesh(); m.set_quiet(True); m.load_array(v, f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])])
    print('holes closed', m.fill_small_boundaries(nbe=n, refine=True)); v, f = m.return_arrays(); return v[f]
s = close_holes(shrink(shell[~under], 3.4), 95); write(f'{out}/SKIN.stl', s); print('skin 3.4 mm', len(s))
b = shrink(shell[zc > 1085], 6.5); write(f'{out}/BUST.stl', b); print('bust 6.5 mm', len(b))
tri = np.array(tri); write(f'{out}/SHORTS.stl', tri); print('shorts', len(tri), tri.reshape(-1, 3).min(0).round(), tri.reshape(-1, 3).max(0).round())
