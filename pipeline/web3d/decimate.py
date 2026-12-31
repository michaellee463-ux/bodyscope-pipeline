#!/usr/bin/env python3
"""Shrink BodyParts3D STL meshes by vertex clustering (never edge-collapse: it tears these meshes).
usage: decimate.py SRC_DIR OUT_DIR [--mm 3] [--set FMA7163=6 ...] ID..."""
import sys, os, struct, argparse
import numpy as np
from concurrent.futures import ProcessPoolExecutor

def load(p):
    raw = open(p, 'rb').read()
    if raw[:5] == b'solid' and b'facet' in raw[:400]:
        import re
        v = np.array(re.findall(rb'vertex\s+(\S+)\s+(\S+)\s+(\S+)', raw), dtype='S32').astype(np.float64)
        return v.reshape(-1, 3, 3)
    n = struct.unpack('<I', raw[80:84])[0]
    a = np.frombuffer(raw, dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]), count=n, offset=84)
    return a['v'].reshape(-1, 3, 3).astype(np.float64)

def shrink(tri, s):
    v = tri.reshape(-1, 3)
    u, inv0 = np.unique(np.round(v, 4), axis=0, return_inverse=True)
    inv0 = inv0.reshape(-1)
    key = np.floor(u / s).astype(np.int64)
    _, cl = np.unique(key, axis=0, return_inverse=True)
    cl = cl.reshape(-1)
    k = cl.max() + 1
    c = np.zeros((k, 3)); cnt = np.bincount(cl, minlength=k)
    for i in range(3): c[:, i] = np.bincount(cl, u[:, i], minlength=k) / cnt
    f = cl[inv0].reshape(-1, 3)
    ok = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])
    f = f[ok]
    _, ix = np.unique(np.sort(f, axis=1), axis=0, return_index=True)
    f = f[np.sort(ix)]
    return c[f]

def write(p, t):
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); l = np.linalg.norm(n, axis=1, keepdims=True); l[l == 0] = 1
    a = np.zeros(len(t), dtype=np.dtype([('n', '<3f4'), ('v', '<9f4'), ('a', '<u2')]))
    a['n'] = n / l; a['v'] = t.reshape(-1, 9)
    with open(p, 'wb') as f: f.write(b'\0' * 80); f.write(struct.pack('<I', len(t))); f.write(a.tobytes())

def job(a):
    src, out, i, s = a
    t = load(f'{src}/{i}.stl'); r = shrink(t, s) if s > 0 else t
    write(f'{out}/{i}.stl', r)
    v = t.reshape(-1, 3)
    return i, len(t), len(r), s, v.min(0).round(0).tolist(), v.max(0).round(0).tolist()

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('ids', nargs='*')
    ap.add_argument('--mm', type=float, default=3.0); ap.add_argument('--set', nargs='*', default=[]); ap.add_argument('--list')
    a = ap.parse_args()
    ids = a.ids or [l.strip() for l in open(a.list) if l.strip()]
    sp = dict(x.split('=') for x in a.set)
    os.makedirs(a.out, exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        tot = 0
        for r in ex.map(job, [(a.src, a.out, i, float(sp.get(i, a.mm))) for i in ids]):
            tot += r[2]; print(*r, sep='\t', flush=True)
    print('total faces', tot)
