"""Lint a web3d BodyScope episode before anything is rendered.  python3 pipeline/web3d/lint.py <episode_dir>

Checks structure, that every number in the script and the upload copy is covered by a fact or a computed
value, the no-advice rule, the atlas credit, the caption-to-speech match and the upload copy's limits.
It cannot judge whether a fact is true: that is the fact sheet's job (facts[] with a quote and a source you
opened) and the independent fact-check's.
"""
import json
import re
import sys
from pathlib import Path

NC = re.compile(r"z-anatomy", re.I)      # the kidney and inner-ear Z-Anatomy models are banned; this episode uses BodyParts3D
ADVICE = re.compile(r"\b(you should|you must|you need to|make sure you|try to |should take|take (one|two|three|\d+)|"
                    r"take \d+\s?mg|\d+\s?mg (a day|daily|twice|per day)|detox|cleanse[sd]?|safe to (take|drink)|"
                    r"(cure|remedy|remedies|fix) (for|your|a |the )|cures it|drink (less|more|water instead)|"
                    r"stop drinking|ask your doctor|best (food|drink|supplement)s?|"
                    r"how much you can drink|limit yourself|we recommend|i recommend)", re.I)
URLISH = re.compile(r"https?://\S+|doi[: ]\S+|PMID\s*\d+|\b10\.\d{4}/\S+|#\w+")   # numbers inside these are addresses, not claims
NUM = re.compile(r"\d[\d,.]*%?")
WORDNUM = re.compile(r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
                     r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|"
                     r"ninety|hundred|thousand|million|billion)\b", re.I)


COUNTERS = ("clock", "count")            # numbers running up to a value that is checked itself


def main(ep):
    ep = Path(ep)
    s = json.loads((ep / "spec.json").read_text())
    bad = []
    for k in ("slug", "topic", "renderer", "format", "using_vidiq", "sentences", "facts", "calc", "metadata", "thumbnail", "atlas"):
        if k not in s:
            bad.append(f"missing top-level key: {k}")
    if bad:
        fail(bad)
    # allowed values: every fact number, every computed value, every explicitly allowed number
    vals = set()
    for f in s["facts"]:
        for k in ("what", "value", "source", "quote"):
            for m in NUM.finditer(str(f.get(k, ""))):
                vals.add(m.group(0).rstrip('.').replace(",", ""))
    for c in s["calc"]:
        v = eval(c["expr"], {"__builtins__": {}}, {})          # plain arithmetic only
        lo, hi = c["between"]
        if not (lo <= v <= hi):
            bad.append(f"calc {c['id']}: {c['expr']} = {v}, not within {lo}..{hi}")
        vals.add(str(round(v, 4)).rstrip("0").rstrip("."))
        vals.add(str(int(v)) if float(v).is_integer() else str(v))
    for n in s.get("allowed_numbers", []):
        vals.add(str(n["n"]))
    def known(tok):
        t = tok.rstrip("%").rstrip(".").replace(",", "")
        if t in vals or t.rstrip("0").rstrip(".") in vals:
            return True
        try:
            f = float(t)
        except ValueError:
            return True
        return any(abs(f - float(v)) < 1e-9 for v in vals if re.fullmatch(r"-?\d+(\.\d+)?", v))
    texts = []
    for i, x in enumerate(s["sentences"]):
        if not x.get("say"):
            bad.append(f"sentence {i}: no say")
            continue
        if re.search(r"\d", x["say"]):
            bad.append(f"sentence {i}: digits in say (numbers must be words for the voice): {x['say']}")
        if ADVICE.search(x["say"]):
            bad.append(f"sentence {i}: reads as advice: {x['say']}")
        if (s["format"].get("kind") == "short") and not x.get("captions"):
            bad.append(f"sentence {i}: no captions, and every spoken word has to be on screen: {x['say']!r}")
        cap = (x.get("caption") or x["say"]).replace("*", "")
        if x.get("captions"):                 # Shorts: "two to four | *key* words", digits spelled out by cap_map
            cm = s.get("cap_map") or {}
            cap = " ".join(cm.get(w.strip(".,:;?!"), w) for w in x["captions"].replace("*", "").replace("|", " ").split())
            for ch in x["captions"].split("|"):
                if len(ch.split()) > 5:
                    bad.append(f"sentence {i}: caption chunk over 5 words: {ch.strip()!r}")
        a = re.sub(r"[^a-z]+", " ", x["say"].lower()).split()
        b = re.sub(r"[^a-z]+", " ", cap.replace("|", " ").lower()).split()
        if a != b:
            d = [w for w in b if w not in a][:4] + [w for w in a if w not in b][:4]
            bad.append(f"sentence {i}: caption words differ from the speech ({d})")
        texts.append(x["say"])
    au = ep / "build" / "text_audit.json"       # everything the scene file really draws, once the audit has run
    drawn = sorted({it["s"] for _, items in json.loads(au.read_text()) for it in items if it["g"] not in COUNTERS}) if au.exists() else []
    for t in s.get("screen_texts", []) + drawn:
        for m in NUM.finditer(t):
            if not known(m.group(0)):
                bad.append(f"UNVERIFIED NUMBER {m.group(0)} on screen: {t[:70]!r}")
    md = s["metadata"]
    for k in ("title", "description", "tags", "pinned_comment"):
        if k not in md:
            bad.append(f"metadata.{k} missing")
    d = md.get("description", "")
    if len(d.encode()) > 4900:
        bad.append(f"description {len(d.encode())} bytes, over 4,900")
    if not d.rstrip().endswith("Not medical advice."):
        bad.append("description must end with 'Not medical advice.'")
    if "BodyParts3D" not in d:
        bad.append("description must credit the atlas (BodyParts3D, CC BY-SA 2.1 Japan)")
    if ADVICE.search(URLISH.sub(" ", d)) or ADVICE.search(md.get("title", "")):
        bad.append("upload copy reads as advice")
    tags = re.findall(r"#\w+", d)
    if (s.get("format") or {}).get("kind") == "short" and (len(tags) != 10 or tags[0] != "#shorts" or tags[-1] != "#bodyscope"):
        bad.append(f"a Short's description needs 10 hashtags from #shorts to #bodyscope, found {len(tags)}")
    if len(md.get("title", "")) > 100:
        bad.append("title over 100 characters")
    for m in NUM.finditer(URLISH.sub(" ", d) + " " + md.get("title", "")):
        if not known(m.group(0)):
            bad.append(f"UNVERIFIED NUMBER {m.group(0)} in the upload copy")
    for f in s["facts"]:
        for k in ("id", "what", "source", "quote"):
            if not f.get(k):
                bad.append(f"fact {f.get('id', '?')}: {k} missing")
    if NC.search(json.dumps(s)):
        bad.append("Z-Anatomy models are not used in this episode; the kidney and inner-ear models are banned")
    if bad:
        fail(bad)
    words = sum(len(x["say"].split()) for x in s["sentences"])
    print(f"lint ok: {len(s['sentences'])} sentences, {words} words, {len(s['facts'])} facts, "
          f"{len(s['calc'])} computed values, {len(drawn)} texts drawn on screen, description {len(d.encode())} bytes")


def fail(bad):
    print("LINT FAILED - fix before rendering")
    for b in bad:
        print(" -", b)
    sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1])
