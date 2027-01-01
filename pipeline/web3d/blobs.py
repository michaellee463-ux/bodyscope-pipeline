"""Smooth organic models built from simple shapes, for things no anatomy atlas has (an embryo, a tadpole).

A model is a list of ellipsoids and capsules melted into each other (signed distance fields with a smooth union),
turned into a mesh by marching cubes and written as STL in the atlas frame, so body.js loads it like any other part.
Scene units while modelling: x to the right, y up, z to the viewer. Always mark such a model ILLUSTRATION on screen.
"""
import sys
from pathlib import Path

import numpy as np
from skimage.measure import marching_cubes

sys.path.insert(0, str(Path(__file__).parent))
from decimate import write  # noqa: E402


def ellipsoid(c, r, rot=0.0):
    """Centre, radii, and a turn in the x-y plane (degrees)."""
    c, r, a = np.array(c, float), np.array(r, float), np.radians(rot)

    def f(p):
        q = p - c
        x, y = q[..., 0] * np.cos(a) + q[..., 1] * np.sin(a), -q[..., 0] * np.sin(a) + q[..., 1] * np.cos(a)
        k = np.sqrt((x / r[0]) ** 2 + (y / r[1]) ** 2 + (q[..., 2] / r[2]) ** 2)
        return (k - 1) * r.min()
    return f, c - r.max(), c + r.max()


def capsule(a, b, ra, rb=None):
    """A rounded rod from a to b whose radius goes from ra to rb."""
    a, b, rb = np.array(a, float), np.array(b, float), ra if rb is None else rb

    def f(p):
        d = b - a
        u = np.clip(((p - a) @ d) / max(d @ d, 1e-9), 0, 1)
        return np.linalg.norm(p - (a + u[..., None] * d), axis=-1) - (ra + (rb - ra) * u)
    m = max(ra, rb)
    return f, np.minimum(a, b) - m, np.maximum(a, b) + m


def both(make):
    """The same part on both sides of the body (z and -z)."""
    return [make(1), make(-1)]


def mesh(parts, k=0.06, step=0.022):
    """parts: [shape] or [(shape, k)]; k is how softly a part melts into the others."""
    ps = [p if isinstance(p[0], tuple) else (p, k) for p in parts]
    lo = np.min([p[0][1] for p in ps], axis=0) - 4 * step
    hi = np.max([p[0][2] for p in ps], axis=0) + 4 * step
    ax = [np.arange(lo[i], hi[i], step) for i in range(3)]
    g = np.stack(np.meshgrid(*ax, indexing="ij"), -1)
    d = None
    for (f, _, _), kk in ps:
        e = f(g)
        if d is None:
            d = e
            continue
        h = np.clip(0.5 + 0.5 * (e - d) / kk, 0, 1)
        d = e * (1 - h) + d * h - kk * h * (1 - h)
    v, f, _, _ = marching_cubes(d, 0.0, spacing=(step,) * 3, gradient_direction="descent")     # faces point outwards
    return v + lo, f


def save(path, v, f):
    """Scene units -> atlas millimetres (x, -z, y) * 100."""
    q = np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1) * 100
    tri = q[f]
    write(str(path), tri)
    return len(tri)
