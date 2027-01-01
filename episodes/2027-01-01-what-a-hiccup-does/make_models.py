"""The two drawn animals of this Short: a fetus at week nine and a tadpole. Both are illustrations.
usage: make_models.py OUT_DIR   (the ATLAS_DIR the renderer reads)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline" / "web3d"))
from blobs import both, capsule, ellipsoid, mesh, save  # noqa: E402

OUT = Path(sys.argv[1])

# a fetus at week nine, in profile, facing +x: the head is about half of the whole length and bent over the chest
F = [
    ellipsoid((.06, .60, 0), (.50, .44, .41), 12), ellipsoid((.33, .58, 0), (.30, .33, .33)),
    ellipsoid((.42, .33, 0), (.20, .20, .22)), (ellipsoid((.60, .385, 0), (.055, .05, .06)), .05), (ellipsoid((.47, .19, 0), (.11, .08, .13)), .05),
    capsule((-.14, .34, 0), (-.25, .02, 0), .20, .22), ellipsoid((-.02, -.14, 0), (.31, .40, .28)), ellipsoid((.17, -.16, 0), (.27, .27, .27)),
    capsule((-.24, .0, 0), (-.15, -.45, 0), .18, .15), ellipsoid((-.02, -.52, 0), (.24, .20, .22)),
]
F += [(p, .05) for p in both(lambda s: capsule((.02, .06, .25 * s), (.17, -.15, .37 * s), .085, .065))]
F += [(p, .04) for p in both(lambda s: capsule((.17, -.15, .37 * s), (.44, -.02, .25 * s), .062, .05))]
F += [(p, .03) for p in both(lambda s: ellipsoid((.51, .03, .21 * s), (.065, .055, .035), 25))]
for i, (dx, dy) in enumerate(((.085, .035), (.095, .065), (.085, .09), (.06, .105))):
    F += [(p, .018) for p in both(lambda s, dx=dx, dy=dy, i=i: capsule((.535, .045, (.225 - .012 * i) * s), (.53 + dx * .9, .04 + dy, (.235 - .022 * i) * s), .017, .013))]
F += [(p, .05) for p in both(lambda s: capsule((.0, -.50, .17 * s), (.31, -.44, .28 * s), .105, .075))]
F += [(p, .04) for p in both(lambda s: capsule((.31, -.44, .28 * s), (.36, -.70, .18 * s), .066, .048))]
F += [(p, .03) for p in both(lambda s: capsule((.35, -.71, .18 * s), (.50, -.735, .15 * s), .05, .035))]
F += [(p, .03) for p in both(lambda s: ellipsoid((.02, .36, .385 * s), (.055, .075, .03)))]
v, f = mesh(F, .09, .019)
print("fetus", len(f), v.min(0).round(2), v.max(0).round(2), save(OUT / "FETUS.stl", v, f))

# a tadpole facing +x: round body, tail muscle and a thin fin above and below it
T = [ellipsoid((.0, .0, 0), (.62, .42, .44)), ellipsoid((.30, -.02, 0), (.38, .33, .38)), ellipsoid((-.30, .02, 0), (.42, .33, .34)),
     (ellipsoid((.64, -.06, 0), (.10, .09, .16)), .08)]
T += [(capsule((-.45, .03, 0), (-1.95, .05, 0), .20, .03), .12)]
T += [(ellipsoid((-1.18, .06, 0), (.92, .30, .035)), .05)]
v, f = mesh(T, .10, .024)
print("tadpole", len(f), v.min(0).round(2), v.max(0).round(2), save(OUT / "TADPOLE.stl", v, f))
