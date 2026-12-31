"""Write <episode>/script_for_check.md: each sentence with its times and phonemes, then every on-screen text with its times.
python3 pipeline/web3d/check_sheet.py <episode_dir>   (after timeline.py, render.js audit)"""
import json
import re
import sys
from pathlib import Path


def spans(audit, skip=("cap", "brand", "clock", "count")):
    out, last = [], {}
    for t, items in audit:
        for it in items:
            if it["a"] < .5 or it["g"] in skip:
                continue
            k = (it["s"], it["g"])
            if k in last and t - last[k][1] <= .25:
                last[k][1] = t
            else:
                last[k] = [t, t, it["s"]]
                out.append(last[k])
    return out


def main(ep):
    ep = Path(ep)
    b = ep / "build"
    tl, spec = json.loads((b / "timeline.json").read_text()), json.loads((ep / "spec.json").read_text())
    ph = re.findall(r"^\[(\d+)\] (.*)\n\s+(.*)$", (b / "phonemes.txt").read_text(), re.M)
    L = [f"# Script with phonemes and on-screen text - {spec['metadata']['title']}", "",
         f"Voice: Kokoro am_puck, one call per sentence. {len(tl['lines'])} sentences, {tl['total']:.1f} s, {tl['w']}x{tl['h']}.", "",
         "## Narration", ""]
    for ln, (i, said, phon) in zip(tl["lines"], ph):
        L += [f"[{i}] {ln['start']:.2f}-{ln['end']:.2f} s", f"  SAID: {said}", f"  PHONEMES: {phon}", ""]
    L += ["## On-screen text (captions of the narration left out)", "", "| from | to | text |", "|---|---|---|"]
    L += [f"| {a:.1f} | {z:.1f} | {s} |" for a, z, s in spans(json.loads((b / 'text_audit.json').read_text()))]
    (ep / "script_for_check.md").write_text("\n".join(L) + "\n")
    print("script_for_check.md:", len(tl["lines"]), "sentences")


if __name__ == "__main__":
    main(sys.argv[1])
