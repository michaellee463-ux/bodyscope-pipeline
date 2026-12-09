"""Render the 3D plates for one BODYSCOPE episode in headless Blender.

  blender -b --factory-startup --disable-autoexec -P pipeline/shots.py -- <episode_dir> [shot_id ...]

For every shot in spec.json["shots"] this writes build/shots/<id>/
  base.png   the scene: x-ray skeleton + coloured organs (1620x2880, 1.5x the video frame)
  glow.png   only the shot's "glow" objects on black, used as a pulsing light layer (if any)
  meta.json  2D positions of the shot's paths and anchors on the plate (x right, y down, 0..1)

How it stays cheap enough for a 2-CPU cloud box:
- The atlas (assets/atlas/Startup.blend, 7,000+ objects) is never opened whole; that runs out of
  memory. Only the objects/collections a shot names are appended with bpy.data.libraries.load.
- Nothing is path-traced. Every surface is emission shaded by its own normal plus a rim, bones are
  an x-ray shell, and Cycles runs with zero light bounces. A plate takes about a minute.
- All motion (camera moves, the travelling object, labels, captions) is added in 2D by compose.py.

Atlas notes: names are English anatomical terms; ".l"/".r" = left/right; ".t .j .g .s .i" are text
labels (skipped). Some organs are CURVE objects (Oesophagus, Jejunum = whole small intestine, most
vessels). The kidney and inner-ear models in the atlas are non-commercial licences: never use them.
"""
import difflib
import json
import math
import os
import re
import sys
import time
from pathlib import Path

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector, geometry

argv = sys.argv[sys.argv.index("--") + 1:]
EP = Path(argv[0])
ONLY = set(argv[1:])
ROOT = Path(__file__).resolve().parent.parent
LIB = str(ROOT / "assets" / "atlas" / "Startup.blend")
OUT = EP / "build" / "shots"
# 1.5x the frame: room to zoom. Shorts 1620x2880 (9:16); long-form sets BS_PLATE=2880x1620 (16:9)
PW, PH = [int(v) for v in os.environ.get("BS_PLATE", "1620x2880").split("x")]
SAMPLES = int(os.environ.get("BS_SAMPLES", "16"))
FRONT = -1.0  # the atlas body faces -Y
GEO = ("MESH", "CURVE")
LABEL = re.compile(r"\.(t|j|g|s|i)$")
# Non-commercial models inside the atlas (kidney: CC BY-NC; inner ear: CC BY-NC-SA) and their parts.
NC = re.compile(r"kidney|renal (pelvis|pyramid|column|cortex|medulla|papilla|sinus)|caly[xc]|cochlea|labyrinth|"
                r"semicircular|vestibul|saccule|utricle", re.I)
PALETTE = [  # first regex that matches the object name wins
    (r"^Liver", (0.50, 0.06, 0.05)), (r"^Stomach|Mucosa of stomach", (1.0, 0.42, 0.40)),
    (r"^Oesophagus", (0.95, 0.36, 0.38)), (r"^Duodenum", (1.0, 0.55, 0.38)), (r"^Jejunum|^Ileum", (1.0, 0.56, 0.46)),
    (r"colon|Caecum|appendix|Rectum", (0.86, 0.34, 0.32)), (r"^Gallbladder", (0.25, 0.80, 0.20)),
    (r"^Pancreas", (1.0, 0.78, 0.30)), (r"^Tongue", (0.95, 0.22, 0.34)), (r"pharynx", (0.90, 0.34, 0.40)),
    (r"ventricle|atrium", (0.80, 0.10, 0.10)), (r"vein|vena cava", (0.20, 0.42, 1.0)),
    (r"arter|aort|carotid|trunk", (1.0, 0.12, 0.10)),
    (r"^Ureter|^Urinary bladder|^Urethra", (1.0, 0.80, 0.35)), (r"lung", (0.95, 0.60, 0.62)),
    (r"^Trachea|bronch", (0.80, 0.85, 0.95)),
]
DEFAULT_ORGAN = (0.92, 0.66, 0.62)
spec = json.loads((EP / "spec.json").read_text())


def color_for(name, overrides):
    for pat, rgb in list(overrides.items()):
        if re.search(pat, name, re.I):
            return tuple(rgb)
    for pat, rgb in PALETTE:
        if re.search(pat, name, re.I):
            return rgb
    return DEFAULT_ORGAN


# ------------------------------------------------------------------ materials
def holo(name, rgb, light, alpha=1.0, base=0.30, key=0.85, rim=0.9, rim_rgb=(0.65, 0.92, 1.0), ao=True):
    """Emission shaded by the surface normal against a fixed light direction, plus a facing rim."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    N, K = m.node_tree.nodes, m.node_tree.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial")
    geo = N.new("ShaderNodeNewGeometry")
    dot = N.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = light
    K.new(geo.outputs["Normal"], dot.inputs[0])
    cl = N.new("ShaderNodeClamp"); K.new(dot.outputs["Value"], cl.inputs["Value"])
    lit = N.new("ShaderNodeMath"); lit.operation = "MULTIPLY_ADD"
    lit.inputs[1].default_value = key; lit.inputs[2].default_value = base
    K.new(cl.outputs[0], lit.inputs[0])
    val = lit.outputs[0]
    if ao:
        a = N.new("ShaderNodeAmbientOcclusion"); a.samples = 6; a.inputs["Distance"].default_value = 0.035
        soft = N.new("ShaderNodeMath"); soft.operation = "MULTIPLY_ADD"
        soft.inputs[1].default_value = 0.65; soft.inputs[2].default_value = 0.35
        K.new(a.outputs["AO"], soft.inputs[0])
        mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
        K.new(val, mul.inputs[0]); K.new(soft.outputs[0], mul.inputs[1]); val = mul.outputs[0]
    lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.42
    pw = N.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 2.2
    K.new(lw.outputs["Facing"], pw.inputs[0])
    col = N.new("ShaderNodeMixRGB"); col.inputs[1].default_value = (*rgb, 1); col.inputs[2].default_value = (*rim_rgb, 1)
    rimf = N.new("ShaderNodeMath"); rimf.operation = "MULTIPLY"; rimf.inputs[1].default_value = 0.75
    K.new(pw.outputs[0], rimf.inputs[0]); K.new(rimf.outputs[0], col.inputs[0])
    st = N.new("ShaderNodeMath"); st.operation = "MULTIPLY_ADD"; st.inputs[1].default_value = rim
    K.new(pw.outputs[0], st.inputs[0]); K.new(val, st.inputs[2])
    em = N.new("ShaderNodeEmission"); K.new(col.outputs[0], em.inputs["Color"]); K.new(st.outputs[0], em.inputs["Strength"])
    if alpha < 1.0:
        tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
        f = N.new("ShaderNodeMath"); f.operation = "MULTIPLY_ADD"
        f.inputs[1].default_value = 1 - alpha; f.inputs[2].default_value = alpha
        K.new(pw.outputs[0], f.inputs[0])
        fc = N.new("ShaderNodeClamp"); K.new(f.outputs[0], fc.inputs["Value"])
        K.new(fc.outputs[0], mx.inputs[0]); K.new(tr.outputs[0], mx.inputs[1]); K.new(em.outputs[0], mx.inputs[2])
        K.new(mx.outputs[0], out.inputs["Surface"])
    else:
        K.new(em.outputs[0], out.inputs["Surface"])
    return m


def flat(name, rgb, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True
    N, K = m.node_tree.nodes, m.node_tree.links; N.clear()
    out = N.new("ShaderNodeOutputMaterial"); em = N.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*rgb, 1); em.inputs["Strength"].default_value = strength
    K.new(em.outputs[0], out.inputs["Surface"])
    return m


def set_material(o, m):
    o.data.materials.clear(); o.data.materials.append(m)
    if o.type == "MESH":
        for p in o.data.polygons:
            p.use_smooth = True
    else:
        for sp in o.data.splines:
            sp.use_smooth = True


# ------------------------------------------------------------------ geometry helpers
def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi, pts


def curve_points(o):
    """World-space centre line of a CURVE object (its longest spline)."""
    best = []
    for sp in o.data.splines:
        if sp.type == "BEZIER":
            bp = sp.bezier_points
            pts = []
            for i in range(len(bp) - 1):
                pts += geometry.interpolate_bezier(bp[i].co, bp[i].handle_right, bp[i + 1].handle_left, bp[i + 1].co, 10)[:-1]
            if bp:
                pts.append(bp[-1].co.copy())
        else:
            pts = [Vector(p.co[:3]) for p in sp.points]
        if len(pts) > len(best):
            best = pts
    return [o.matrix_world @ Vector(p) for p in best]


def axis_points(o, n=28):
    """Centre line of a tube-like MESH: average the vertices in slices along its longest axis."""
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    lo, hi, _ = bbox([o])
    ax = max(range(3), key=lambda i: hi[i] - lo[i])
    bins = [[] for _ in range(n)]
    span = (hi[ax] - lo[ax]) or 1e-9
    for v in vs:
        bins[min(n - 1, int((v[ax] - lo[ax]) / span * n))].append(v)
    pts = [sum(b, Vector()) / len(b) for b in bins if b]
    return pts[::-1]  # high -> low


def cut(pts, a, b):
    if (a, b) == (0.0, 1.0) or len(pts) < 2:
        return pts
    d = [0.0]
    for i in range(1, len(pts)):
        d.append(d[-1] + (pts[i] - pts[i - 1]).length)
    total = d[-1] or 1e-9
    return [p for p, s in zip(pts, d) if a - 1e-6 <= s / total <= b + 1e-6]


def get(name):
    o = bpy.data.objects.get(name)
    if o is None:
        raise SystemExit(f"SHOT ERROR: object {name!r} was not loaded")
    return o


def point(token):
    """'center:Liver' | 'top:..' | 'bottom:..' | 'front:..' | 'out:..' (4.5 cm in front) | 'at:Name:fx,fy,fz' | 'xyz:x,y,z'"""
    kind, _, rest = token.partition(":")
    if kind == "xyz":
        return Vector([float(v) for v in rest.split(",")])
    if kind == "at":  # 'at:Stomach:0.7,0.5,0.45' = fractions of the object's box: x toward the body's LEFT, y back, z up
        name, _, fr = rest.partition(":")
        lo, hi, _ = bbox([get(name)])
        fx_, fy_, fz_ = [float(v) for v in fr.split(",")]
        return Vector((lo.x + (hi.x - lo.x) * fx_, lo.y + (hi.y - lo.y) * fy_, lo.z + (hi.z - lo.z) * fz_))
    lo, hi, _ = bbox([get(rest)])
    c = (lo + hi) / 2
    fy = lo.y if FRONT < 0 else hi.y
    return {"center": c, "top": Vector((c.x, c.y, hi.z)), "bottom": Vector((c.x, c.y, lo.z)),
            "front": Vector((c.x, fy, c.z)), "out": Vector((c.x, fy + FRONT * 0.045, c.z))}[kind]


def segment(token, prev):
    """A path token -> list of 3D points. 'along:Name[:a:b][:rev]' follows a curve or tube."""
    kind, _, rest = token.partition(":")
    if kind != "along":
        return [point(token)]
    parts = rest.split(":")
    rev = parts[-1] == "rev"
    if rev:
        parts = parts[:-1]
    a, b = (float(parts[1]), float(parts[2])) if len(parts) >= 3 else (0.0, 1.0)
    o = get(parts[0])
    pts = curve_points(o) if o.type == "CURVE" else axis_points(o)
    if prev is None:
        if pts[0].z < pts[-1].z:
            pts = pts[::-1]  # default: start at the top
    elif (pts[-1] - prev).length < (pts[0] - prev).length:
        pts = pts[::-1]
    if rev:
        pts = pts[::-1]
    return cut(pts, a, b)


def resample(p2, n=300):
    d = [0.0]
    for i in range(1, len(p2)):
        d.append(d[-1] + math.dist(p2[i], p2[i - 1]))
    total = d[-1]
    if total <= 0:
        return [list(p2[0])] * n
    out, j = [], 0
    for k in range(n):
        s = total * k / (n - 1)
        while j < len(d) - 2 and d[j + 1] < s:
            j += 1
        t = (s - d[j]) / ((d[j + 1] - d[j]) or 1e-9)
        out.append([round(p2[j][0] + (p2[j + 1][0] - p2[j][0]) * t, 5), round(p2[j][1] + (p2[j + 1][1] - p2[j][1]) * t, 5)])
    return out


# ------------------------------------------------------------------ one shot
def names_in(tokens):
    for t in tokens:
        kind, _, rest = t.partition(":")
        if kind != "xyz":
            yield rest.split(":")[0]


def build(sid, shot):
    t0 = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    roles = {k: list(shot.get(k, [])) for k in ("organs", "see", "vessels", "glow")}
    cols = {k: list(shot.get(k + "_collections", [])) for k in ("ghost", "organ", "vessel", "glow")}
    if "ghost_collections" not in shot:
        cols["ghost"] = ["Skeletal system"]
    refs = list(shot.get("frame", {}).get("on", []))
    for toks in shot.get("paths", {}).values():
        refs += list(names_in(toks))
    refs += list(names_in(shot.get("anchors", {}).values()))
    wanted = []
    with bpy.data.libraries.load(LIB, link=False) as (src, dst):
        all_names = [n for n in src.objects if not LABEL.search(n)]
        for group in roles.values():
            for i, n in enumerate(list(group)):
                if n.startswith("re:"):
                    group[i:i + 1] = [x for x in all_names if re.search(n[3:], x)]
        for n in [x for g in roles.values() for x in g] + refs:
            if NC.search(n):
                raise SystemExit(f"SHOT ERROR: {n!r} is a non-commercial model in the atlas; do not use it")
            if n not in all_names:
                near = difflib.get_close_matches(n, all_names, 6, 0.5)
                raise SystemExit(f"SHOT ERROR ({sid}): no atlas object named {n!r}. Close names: {near}")
            if n not in wanted:
                wanted.append(n)
        want_cols = [c for cs in cols.values() for c in cs]
        missing = [c for c in want_cols if c not in src.collections]
        if missing:
            raise SystemExit(f"SHOT ERROR ({sid}): no atlas collection {missing}")
        dst.objects = wanted
        dst.collections = list(dict.fromkeys(want_cols))
    col_objs = {c.name.split(".0")[0]: [o for o in c.all_objects] for c in dst.collections}
    excl = re.compile(shot["ghost_exclude"], re.I) if shot.get("ghost_exclude") else None

    def from_cols(names):
        out = []
        for c in names:
            for o in col_objs.get(c, []):
                if o.type in GEO and not LABEL.search(o.name) and not NC.search(o.name):
                    out.append(o)
        return out

    role = {}
    for o in from_cols(cols["ghost"]):
        if not (excl and excl.search(o.name)):
            role[o] = "ghost"
    for o in from_cols(cols["vessel"]) + [get(n) for n in roles["vessels"]]:
        role[o] = "vessel"
    for o in from_cols(cols["organ"]) + [get(n) for n in roles["organs"]]:
        role[o] = "organ"
    for n in roles["see"]:
        role[get(n)] = "see"
    glow = set(from_cols(cols["glow"]) + [get(n) for n in roles["glow"]])
    for o in list(role) + list(glow) + [get(n) for n in refs]:
        if o.name not in scene.collection.objects:
            scene.collection.objects.link(o)
        o.hide_viewport = False
        o.hide_set(False)
        o.hide_render = o not in role
    bpy.context.view_layer.update()

    fr = shot.get("frame", {})
    yaw, pitch = math.radians(fr.get("yaw", 0)), math.radians(fr.get("pitch", 0))
    d = Vector((math.sin(yaw) * math.cos(pitch), FRONT * math.cos(yaw) * math.cos(pitch), math.sin(pitch)))
    f = -d
    r = f.cross(Vector((0, 0, 1))).normalized()
    u = r.cross(f).normalized()
    light = (r * -0.55 + d * 0.75 + u * 0.6).normalized()

    colors = shot.get("colors", {})
    mats = {"ghost": holo("ghost", (0.10, 0.32, 0.62), light, alpha=shot.get("ghost_alpha", 0.05), base=0.25, key=0.35, rim=1.1, ao=False)}
    for o, ro in role.items():
        rgb = color_for(o.name, colors)
        if ro == "ghost":
            m = mats["ghost"]
        elif ro == "vessel":
            if rgb == DEFAULT_ORGAN:  # an unlisted vessel name must never fall back to the pale organ colour
                rgb = (0.20, 0.42, 1.0) if re.search(r"vein|vena|venous|sinus", o.name, re.I) else (1.0, 0.12, 0.10)
            m = holo("v_" + o.name, rgb, light, base=0.75, key=0.5, rim=0.6, ao=False)
        elif ro == "see":
            m = holo("s_" + o.name, rgb, light, alpha=shot.get("see_alpha", 0.30), ao=False)
        else:
            m = holo("o_" + o.name, rgb, light)
            if o.type == "MESH":  # some atlas meshes are inside-out; make normals consistent
                bm = bmesh.new(); bm.from_mesh(o.data)
                bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); o.data.update()
        set_material(o, m)

    lo, hi, pts = bbox([get(n) for n in fr["on"]])
    ctr = (lo + hi) / 2
    half_w = max(abs((p - ctr).dot(r)) for p in pts)
    half_h = max(abs((p - ctr).dot(u)) for p in pts)
    depth = max((p - ctr).dot(d) for p in pts)
    lens = fr.get("lens", 85)
    tan_v = 18 / lens
    tan_h = tan_v * PW / PH
    dist = max(half_h / tan_v, half_w / tan_h) * fr.get("margin", 1.15) + depth
    tgt = ctr - u * (fr.get("shift_up", 0.06) * 2 * dist * tan_v)
    # shift_right > 0 moves the subject LEFT on the plate (room for a diagram panel on the right; long-form)
    roll = fr.get("roll", 0)          # 0 or 180: 180 turns the picture upside down (e.g. a hand with fingers up)
    flip = -1.0 if roll == 180 else 1.0
    tgt = tgt + r * (flip * fr.get("shift_right", 0.0) * 2 * dist * tan_h)
    cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d)
    scene.collection.objects.link(cam)
    cam_d.lens = lens; cam_d.sensor_fit = "VERTICAL"; cam_d.sensor_height = 36
    cam.location = tgt + d * dist
    q = (tgt - cam.location).to_track_quat("-Z", "Y")
    if roll == 180:
        from mathutils import Quaternion
        q = q @ Quaternion((0.0, 0.0, 1.0), math.pi)
    cam.rotation_euler = q.to_euler()
    cam_d.clip_start = max(0.001, dist / 200); cam_d.clip_end = dist * 20
    scene.camera = cam

    w = bpy.data.worlds.new("w"); scene.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.006, 0.012, 0.032, 1)
    scene.render.engine = "CYCLES"; scene.cycles.device = "CPU"; scene.cycles.samples = SAMPLES
    scene.cycles.use_denoising = False; scene.cycles.max_bounces = 0
    for k in ("diffuse_bounces", "glossy_bounces", "transmission_bounces", "volume_bounces"):
        setattr(scene.cycles, k, 0)
    scene.cycles.transparent_max_bounces = 48
    scene.render.resolution_x, scene.render.resolution_y, scene.render.resolution_percentage = PW, PH, 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"
    scene.use_nodes = True
    ct = scene.node_tree; ct.nodes.clear()
    rl = ct.nodes.new("CompositorNodeRLayers"); gl = ct.nodes.new("CompositorNodeGlare"); cp = ct.nodes.new("CompositorNodeComposite")
    gl.glare_type = "FOG_GLOW"; gl.threshold = 1.2; gl.size = 8; gl.quality = "MEDIUM"
    ct.links.new(rl.outputs["Image"], gl.inputs["Image"]); ct.links.new(gl.outputs["Image"], cp.inputs["Image"])
    out = OUT / sid
    out.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(out / "base.png")
    bpy.ops.render.render(write_still=True)

    bpy.context.view_layer.update()

    def to2d(p):
        v = world_to_camera_view(scene, cam, p)
        return (v.x, 1.0 - v.y)

    meta = {"plate": [PW, PH], "paths": {}, "anchors": {}}
    for name, toks in shot.get("paths", {}).items():
        p3, prev = [], None
        for t in toks:
            seg = segment(t, prev)
            p3 += seg
            prev = p3[-1]
        meta["paths"][name] = resample([to2d(p) for p in p3])
    for name, tok in shot.get("anchors", {}).items():
        x, y = to2d(point(tok))
        meta["anchors"][name] = [round(x, 5), round(y, 5)]

    if glow:
        for o in role:
            o.hide_render = True
        for o in glow:
            o.hide_render = False
            rgb = color_for(o.name, colors)
            # the organ's own colour at moderate strength: added on top of the base plate it brightens, never whites out
            set_material(o, holo("g_" + o.name, rgb, light, base=0.26, key=0.30, rim=0.9, ao=False))
        w.node_tree.nodes["Background"].inputs[0].default_value = (0, 0, 0, 1)
        gl.threshold = 0.5; gl.size = 9
        scene.render.filepath = str(out / "glow.png")
        bpy.ops.render.render(write_still=True)
        meta["glow"] = True
    meta["objects"] = len(role)
    meta["seconds"] = round(time.time() - t0, 1)
    (out / "meta.json").write_text(json.dumps(meta))
    print(f"SHOT OK {sid}: {len(role)} objects, {meta['seconds']} s", flush=True)


for sid, shot in spec["shots"].items():
    if ONLY and sid not in ONLY:
        continue
    if shot.get("same_as"):
        continue  # reuses another shot's plates
    build(sid, shot)
print("SHOTS DONE", flush=True)
