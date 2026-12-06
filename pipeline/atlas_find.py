"""Look things up in the 3D atlas without opening it.

  blender -b --factory-startup --disable-autoexec -P pipeline/atlas_find.py -- "<regex>" [--collection "<name>"]

Prints the atlas object names (and collection names) that match the regex, case-insensitive.
With --collection it lists what is inside that collection: name, type, polygon count.
Names ending .t .j .g .s .i are text labels and are hidden. ".l"/".r" = left/right.
"""
import re
import sys
from pathlib import Path

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
LIB = str(Path(__file__).resolve().parent.parent / "assets" / "atlas" / "Startup.blend")
LABEL = re.compile(r"\.(t|j|g|s|i)$")
if "--collection" in args:
    name = args[args.index("--collection") + 1]
    with bpy.data.libraries.load(LIB, link=False) as (src, dst):
        dst.collections = [name] if name in src.collections else []
    if not dst.collections:
        raise SystemExit(f"no collection named {name!r}")
    c = dst.collections[0]
    rows = [(o.name, o.type, len(o.data.polygons) if o.type == "MESH" else 0) for o in c.all_objects
            if o.type in ("MESH", "CURVE") and not LABEL.search(o.name)]
    print(f"FOUND collection {name!r}: {len(rows)} objects, children: {[ch.name for ch in c.children]}")
    for r in rows:
        print("FOUND  ", r)
else:
    pat = re.compile(args[0], re.I)
    with bpy.data.libraries.load(LIB, link=False) as (src, dst):
        objs = [n for n in src.objects if pat.search(n) and not LABEL.search(n)]
        cols = [n for n in src.collections if pat.search(n)]
    print(f"FOUND {len(objs)} objects:", objs[:200])
    print(f"FOUND {len(cols)} collections:", cols[:100])
