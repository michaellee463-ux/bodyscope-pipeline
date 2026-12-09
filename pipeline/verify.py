"""Lint a BODYSCOPE episode before anything is rendered.  python pipeline/verify.py <episode_dir>

Fails (exit 1) with a list of problems. It checks structure, sources, the no-advice rule, the
model-licence rule and the upload copy. It cannot judge whether a fact is true: that is the job of
the fact sheet (facts[] with a source you opened) and the independent fact-check.
"""
import json
import re
import sys
from pathlib import Path

FX_TYPES = {"title", "mover", "stream", "burst", "pulse", "spot", "label", "villi", "diagram", "endcard",
            "panel", "chapter", "bigtext", "count"}
NC = re.compile(r"kidney|renal (pelvis|pyramid|column|cortex|medulla|papilla|sinus)|caly[xc]|cochlea|labyrinth|"
                r"semicircular|vestibul|saccule|utricle", re.I)
# Explain, never advise: no instructions, doses, remedies or treatment claims.
ADVICE = re.compile(r"\b(you should|you must|you need to take|should take|take (one|two|three|\d+)|doses?|dosage|"
                    r"\d+\s?mg|milligrams?|cures?|cured|remed(y|ies)|detox|cleanse[sd]?|melts? (belly |liver )?fat|"
                    r"boosts? your immun|safe to take|stop taking|ask your doctor for|best (food|drink|supplement)s?)\b", re.I)


def main(ep):
    ep = Path(ep)
    s = json.loads((ep / "spec.json").read_text())
    bad = []
    for k in ("slug", "topic", "sentences", "shots", "fx", "facts", "thumbnail", "metadata"):
        if k not in s:
            bad.append(f"missing top-level key: {k}")
    if bad:
        fail(bad)
    shots = s["shots"]

    def plate_of(sid):
        return shots[sid].get("same_as", sid)

    for i, x in enumerate(s["sentences"]):
        if not x.get("say") or "shot" not in x:
            bad.append(f"sentence {i}: needs say and shot")
            continue
        if x["shot"] not in shots:
            bad.append(f"sentence {i}: unknown shot {x['shot']!r}")
        if re.search(r"\d", x["say"]):
            bad.append(f"sentence {i}: digits in spoken text (write numbers as words)")
    for sid, sh in shots.items():
        if "same_as" in sh:
            if sh["same_as"] not in shots:
                bad.append(f"shot {sid}: same_as unknown shot")
            continue
        if not sh.get("frame", {}).get("on"):
            bad.append(f"shot {sid}: frame.on is required")
        named = [n for k in ("organs", "see", "vessels", "glow") for n in sh.get(k, [])] + sh.get("frame", {}).get("on", [])
        for n in named:
            if NC.search(n):
                bad.append(f"shot {sid}: {n!r} is a non-commercial model (kidney / inner ear); not allowed")
    for j, fx in enumerate(s["fx"]):
        if fx.get("type") not in FX_TYPES:
            bad.append(f"fx {j}: unknown type {fx.get('type')!r}")
            continue
        a, z = fx.get("span", [None, None])
        if a is None or not (0 <= a <= z < len(s["sentences"])):
            bad.append(f"fx {j}: bad span {fx.get('span')}")
            continue
        sh = shots.get(plate_of(s["sentences"][a]["shot"]), {})
        if "path" in fx and fx["path"] not in sh.get("paths", {}):
            bad.append(f"fx {j}: path {fx['path']!r} is not defined on shot {s['sentences'][a]['shot']!r}")
        for an in ([fx["anchor"]] if "anchor" in fx else []) + list(fx.get("anchors", [])):
            if an not in sh.get("anchors", {}):
                bad.append(f"fx {j}: anchor {an!r} is not defined on shot {s['sentences'][a]['shot']!r}")
    if len(s["facts"]) < 3:
        bad.append("fewer than 3 sourced facts")
    for j, f in enumerate(s["facts"]):
        for k in ("claim", "source", "url", "quote"):
            if not f.get(k):
                bad.append(f"fact {j}: missing {k}")
        if f.get("url") and not f["url"].startswith("http"):
            bad.append(f"fact {j}: url must be a link")
    for c in s.get("calc", []):
        val = eval(c["expr"], {"__builtins__": {}}, {})  # our own arithmetic strings only
        ok = (val == c["equals"]) if "equals" in c else (c["between"][0] <= val <= c["between"][1])
        if not ok:
            bad.append(f"calc {c['id']}: {c['expr']} = {val}, expected {c.get('equals', c.get('between'))}")
    m = s["metadata"]
    for k in ("youtube_title", "description", "hashtags", "youtube_tags", "pinned_comment", "tiktok_caption"):
        if not m.get(k):
            bad.append(f"metadata.{k} missing")
    if not bad:
        if len(m["youtube_title"]) > 100:
            bad.append("youtube_title over 100 characters")
        tags = m["hashtags"]
        if s.get("format") == "long":   # long-form: no #shorts, chapters in the description
            if not (3 <= len(tags) <= 10) or any(x.lower() == "#shorts" for x in tags) or tags[-1].lower() != "#bodyscope":
                bad.append("hashtags (long-form): 3-10, no #shorts, last #bodyscope")
            chap = re.findall(r"^(\d+):(\d\d) ", m["description"], re.M)
            if len(chap) < 3 or chap[0] != ("0", "00"):
                bad.append("long-form description needs chapters: at least 3 lines 'M:SS Title', first 0:00")
        elif len(tags) != 10 or tags[0].lower() != "#shorts" or tags[-1].lower() != "#bodyscope":
            bad.append("hashtags: need exactly 10, first #shorts, last #bodyscope")
        for need in ("Sources:", "Z-Anatomy", "BodyParts3D", "CC BY-SA", "Not medical advice."):
            if need not in m["description"]:
                bad.append(f"description must contain {need!r}")
        for need in ('search "BodyScope"', "Not medical advice."):
            if need not in m["tiktok_caption"]:
                bad.append(f"tiktok_caption must contain {need!r}")
        if "#shorts" in m["tiktok_caption"].lower():
            bad.append("tiktok_caption must not use #shorts")
        text = " ".join([x["say"] + " " + x.get("caption", "") for x in s["sentences"]] +
                        [m["youtube_title"], m["description"].replace("Not medical advice.", ""),
                         m["tiktok_caption"].replace("Not medical advice.", "")] +
                        [fx.get("text", "") + " " + fx.get("title", "") + " " +
                         " ".join(l.get("text", "") for l in fx.get("labels", [])) for fx in s["fx"]])
        hit = ADVICE.search(text)
        if hit:
            bad.append(f"advice / treatment wording found: {hit.group(0)!r} (explain how the body works; never advise)")
    if bad:
        fail(bad)
    n = sum(len(x["say"].split()) for x in s["sentences"])
    print(f"verify ok: {len(s['sentences'])} sentences, {n} words, {len(s['shots'])} shots, {len(s['facts'])} facts")


def fail(bad):
    print("VERIFY FAILED:\n- " + "\n- ".join(bad))
    raise SystemExit(1)


if __name__ == "__main__":
    main(sys.argv[1])
