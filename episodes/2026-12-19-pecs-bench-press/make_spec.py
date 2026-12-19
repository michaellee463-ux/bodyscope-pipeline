"""Builds spec.json for the 2026-12-19 Short (pecs + bench press: do muscles grow by tearing?).
Run from the repo root:  python3 episodes/2026-12-19-pecs-bench-press/make_spec.py [--layout]
Shots come from shots.json (rendered plates); everything else is written here so the sentence
indices used by fx spans cannot drift. --layout prints where every label / text box lands on screen
(needs the rendered plates in build/shots) so boxes are measured before any video is rendered.
"""
import json
import re
import sys
from pathlib import Path

EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "pipeline"))

S = []          # sentences
K = {}          # key -> index


def say(key, text, shot, caption=None, kind=None, cam=None, pause=None):
    d = {"say": text, "shot": shot}
    if caption:
        d["caption"] = caption
    if kind:
        d["kind"] = kind
    if cam:
        d["cam"] = cam
    if pause is not None:
        d["pause_after"] = pause
    K[key] = len(S)
    S.append(d)


def cam(z0, z1, c0, c1=None):
    return {"z": [z0, z1], "c0": c0, "c1": c1 or c0}


# ---------------------------------------------------------------- script (every claim is sourced in FACTS)
say("hook", "You've been told bench press tears your pecs so they grow back bigger.", "chest",
    "You've been told | bench press *tears* | your pecs | so they grow | back *bigger.*", "hook",
    cam(1.22, 1.32, [0.5, 0.5]))
say("half", "Only half of that holds up.", "chest", "Only *half* | of that | holds up.", None,
    cam(1.42, 1.5, [0.5, 0.48]))
say("heads", "Each pec has a clavicular head from your collarbone and a sternocostal head from your breastbone "
    "and rib cartilage.", "pec",
    "Each pec has | a *clavicular head* | from your collarbone | and a *sternocostal head* | from your breastbone | "
    "and rib cartilage.", None, cam(1.0, 1.1, [0.5, 0.42]))
say("attach", "Both attach to your upper arm bone.", "pec", "Both attach | to your | *upper arm bone.*", None,
    cam(1.35, 1.5, [0.66, 0.42], [0.7, 0.41]), pause=0.3)
say("lower", "As you lower the bar, those fibers lengthen while still pulling.", "bench",
    "As you *lower* | the bar, | those fibers | *lengthen* | while still pulling.", None, cam(1.0, 1.05, [0.5, 0.3]))
say("curls", "In untrained men doing arm curls, about eighty percent of sampled fibers showed disruption after "
    "lowering, a third after lifting.", "bench",
    "In untrained men | doing arm curls, | about *80%* | of sampled fibers | showed disruption | after *lowering,* | "
    "a third | after lifting.", "reveal", cam(1.1, 1.16, [0.52, 0.3]))
say("zdisc", "Under an electron microscope, you see smeared Z-discs, the anchors of each tiny contracting unit.",
    "micro", "Under an | electron microscope, | you see | *smeared Z-discs,* | the anchors | of each tiny | "
    "contracting unit.", None, cam(1.25, 1.32, [0.45, 0.3]))
say("membrane", "In rats, the fiber's membrane breaks in places too.", "micro",
    "*In rats,* | the fiber's membrane | *breaks* | in places too.", None, cam(1.36, 1.42, [0.42, 0.3]))
say("repair", "Inflammation follows, now seen as part of repair, and stem cells called satellite cells multiply "
    "within days.", "micro",
    "*Inflammation* follows, | now seen as | part of *repair,* | and stem cells | called | *satellite cells* | "
    "multiply | within days.", None, cam(1.3, 1.22, [0.5, 0.3]))
say("protein", "The muscle also builds protein faster for a day or two.", "micro",
    "The muscle | also builds | *protein* faster | for a day or two.", None, cam(1.18, 1.26, [0.55, 0.3]), pause=0.45)
say("week1", "But in a ten-week study of ten men's thigh muscles, damage was highest in week one, when protein "
    "building did not track growth.", "weeks",
    "But in a | ten-week study | of ten men's | thigh muscles, | damage was *highest* | in week one, | "
    "when protein building | did *not* | track growth.", None, cam(1.0, 1.06, [0.5, 0.3]))
say("week10", "By week ten, damage was minimal, and protein building tracked growth.", "weeks",
    "By week ten, | damage was *minimal,* | and protein building | *tracked growth.*", None,
    cam(1.1, 1.15, [0.5, 0.3]))
say("real", "So the damage is real, but probably not what makes your pecs grow.", "end",
    "So the damage | is *real,* | but *probably not* | what makes | your pecs grow.", "reveal",
    cam(1.25, 1.36, [0.5, 0.5]))
say("tension", "A twenty twenty-five review calls mechanical tension the main driver, and whether damage adds "
    "anything is still debated.", "end",
    "A 2025 review | calls *mechanical tension* | the main driver, | and whether damage | adds anything | "
    "is *still debated.*", None, cam(1.36, 1.22, [0.5, 0.49]))
# caption " " = spoken but not captioned: the end card already shows FOLLOW BODYSCOPE (it was on screen twice)
say("follow", "Follow BodyScope for more.", "end", " ", None, cam(1.2, 1.26, [0.5, 0.5]))

# am_puck reads "tears" as the crying kind (teers): the voice gets "tares", captions keep the normal spelling
VOICE_LEX = {"tears": "tares"}
for _x in S:
    _x["text"] = _x["say"]                       # what is said, in normal spelling (captions, research.md)
    for _w, _r in VOICE_LEX.items():
        _x["say"] = re.sub(r"\b" + re.escape(_w) + r"\b", _r, _x["say"])

# ---------------------------------------------------------------- fx
FX = []


def fx(typ, a, b=None, **kw):
    d = {"type": typ, "span": [K[a], K[b or a]]}
    d.update(kw)
    FX.append(d)


PANEL = dict(x=540, y=1000, w=1000, h=460, dim=0.1, title_size=30)   # under the 3D pec, above the captions


def panel(key, kind, title, end=None, chain=None, **kw):
    """chain: 'in' (fade in only), 'mid' (no fades), 'out' (fade out only) for seamless panel sequences."""
    d = dict(PANEL, kind=kind, title=title)
    if chain in ("mid", "out"):
        d["fade_in"] = 0
    if chain in ("in", "mid"):
        d["fade_out"] = 0
    d.update(kw)
    fx("panel", key, end, **d)


ORANGE, RED, WARM = [255, 168, 51], [237, 64, 64], [255, 240, 200]

# hook: both pecs, the question on frame 1 (pulse first: it dims everything drawn before it)
fx("pulse", "hook", "half", strength=0.8, dim=0.4, period=1.3)
fx("title", "hook", "half", text="DO PECS GROW\nBY *TEARING?*", size=100, y=330, fade_in=0)
fx("bigtext", "half", text="WHICH *HALF?*", x=540, y=545, size=74, t0=0.1)

# the two heads on the real model
fx("pulse", "heads", "attach", strength=0.55, dim=0.3, period=1.6)
fx("stream", "heads", path="f1", n=10, period=2.2, size=13, color=WARM, t0=0.8)
fx("stream", "heads", path="f2", n=10, period=2.2, size=13, color=WARM, t0=3.0)
fx("stream", "heads", path="f3", n=10, period=2.2, size=13, color=WARM, t0=3.0)
# adx/ady move the pointer end 60 px up its own leader (21, -56), off the lower edge of the band and into its
# middle (fact-check polish); dx/dy are reduced by the same amount so the text box stays where it was
fx("label", "heads", anchor="clav", text="*CLAVICULAR HEAD*\nFROM THE COLLARBONE", adx=21, ady=-56, dx=63, dy=-165,
   size=38, max_w=700, t0=0.8)
fx("label", "heads", anchor="stern", text="*STERNOCOSTAL HEAD*\nBREASTBONE + RIB CARTILAGE", dx=-40, dy=-533,
   size=38, max_w=760, t0=3.0)
for _p in ("f1", "f2", "f3"):
    fx("stream", "attach", path=_p, n=9, period=1.6, size=14, color=WARM, grow=0.3)
fx("spot", "attach", anchors=["ins"], color=[120, 225, 255], size=44)
fx("label", "attach", anchor="ins", text="*UPPER ARM BONE*\n(HUMERUS)", dx=-190, dy=-470, size=44,
   max_w=760, t0=0.1)

# bench press: 3D pec on top, the drawn lift below
fx("pulse", "lower", "curls", strength=0.5, dim=0.25, period=1.5)
for _p in ("f1", "f2", "f3"):
    fx("stream", "lower", path=_p, n=8, period=1.8, size=12, color=WARM, grow=0.3)
panel("lower", "bench", "ILLUSTRATION: BENCH PRESS FROM THE HEAD END", chain="in", anchor="stern", anchor_to="top",
      tag="", rep_down=2.5, rep_hold=1.2)
panel("curls", "bars", "FIBERS SHOWING DISRUPTION, RIGHT AFTER", chain="out",
      tag="GIBALA 1995 · 8 UNTRAINED MEN",
      bars=[{"label": "ARM THAT ONLY LOWERED", "value": 82, "text": "82%", "color": [255, 120, 70], "at": 2.4},
            {"label": "ARM THAT ONLY LIFTED", "value": 33, "text": "33%", "color": [120, 225, 255], "at": 6.3}],
      max=100, note="ARM CURLS: BICEPS, NOT PECS", note_size=22)

# inside one fibre: sarcomere damage, membrane, repair, new protein
fx("pulse", "zdisc", "protein", strength=0.45, dim=0.3, period=1.7)
panel("zdisc", "sarcomere", "INSIDE A FIBER: ROWS OF CONTRACTING UNITS", chain="in", mode="damage", at=1.9,
      anchor="stern", anchor_to="top")
fx("bigtext", "zdisc", text="SOME RESEARCHERS READ THIS AS\n*REMODELING*, NOT DAMAGE", x=540, y=575, size=34, max_w=900,
   t0=2.7)
panel("membrane", "fiber", "ONE MUSCLE FIBER, SIDE VIEW", chain="mid", mode="break", at=0.9, y0=0.34, y1=0.66,
      tag="ILLUSTRATION · MEMBRANE DATA FROM RATS",
      labels=[{"text": "MEMBRANE *BREAK*", "x": 618, "y": 78, "size": 27, "after": 1.1},
              {"text": "SHOWN IN *RATS*\nAFTER DOWNHILL RUNNING", "x": 222, "y": 70, "size": 23,
               "max_w": 420, "after": 0.15}])
panel("repair", "fiber", "REPAIR: INFLAMMATION + SATELLITE CELLS", chain="mid", mode="repair", y0=0.34, y1=0.66,
      labels=[{"text": "*INFLAMMATION:* PART OF REPAIR\nCELL DETAILS: ANIMAL STUDIES", "x": 250, "y": 70, "size": 22,
               "max_w": 460, "after": 0.2},
              {"text": "*SATELLITE CELLS* MULTIPLY\nPEAK AT 72 H · 52 YOUNG MEN", "x": 300, "y": 396, "size": 23,
               "max_w": 520, "after": 3.0}])
panel("protein", "sarcomere", "NEW PROTEIN: AT FIRST, LIKELY FOR REPAIR", chain="out", mode="repair",
      region=[0.02, 0.6],
      labels=[{"text": "PROTEIN BUILDING\nVS REST", "x": 812, "y": 60, "size": 24, "max_w": 340, "after": 0.1},
              {"text": "3 H: *+112%*\n24 H: *+65%*\n48 H: *+34%*", "x": 812, "y": 196, "size": 32, "max_w": 340,
               "after": 0.3},
              {"text": "PHILLIPS 1997\n8 UNTRAINED VOLUNTEERS", "x": 812, "y": 322, "size": 19, "max_w": 340,
               "after": 0.3}])

# the 10-week study as a table of words
ROWS = [{"label": "MUSCLE DAMAGE",
         "cells": [["HIGHEST", [255, 90, 90]], ["LOWER", [255, 170, 60]], ["MINIMAL", [120, 255, 170]]]},
        {"label": "PROTEIN BUILDING\nTRACKS GROWTH?",
         "cells": [["NO", [255, 90, 90]], ["YES", [120, 255, 170]], ["YES", [120, 255, 170]]]}]
fx("pulse", "week1", "week10", strength=0.45, dim=0.3, period=1.7)
panel("week1", "weeks", "10 WEEKS OF TRAINING · 10 MEN · THIGH MUSCLE", chain="in", rows=ROWS, focus=[0],
      tag="DAMAS 2016 · J PHYSIOL")
panel("week10", "weeks", "10 WEEKS OF TRAINING · 10 MEN · THIGH MUSCLE", chain="out", rows=ROWS, focus=[1, 2],
      instant=True, tag="DAMAS 2016 · J PHYSIOL")

# payoff on the real pecs
fx("pulse", "real", "tension", strength=0.75, dim=0.4, period=1.4)
fx("bigtext", "real", text="DAMAGE: *REAL*", x=540, y=330, size=84, t0=0.6)
fx("bigtext", "real", text="WHAT MAKES PECS GROW?\n*PROBABLY NOT THIS*", x=540, y=500, size=48, max_w=900, t0=1.3)
fx("bigtext", "real", text="BIOPSY EVIDENCE: ARM + THIGH MUSCLES, NOT PECS", x=540, y=1195, size=28, max_w=1000, t0=0.3)
for _p in ("fL1", "fL2", "fL3", "fR1", "fR2", "fR3"):
    fx("stream", "tension", path=_p, n=9, period=1.5, size=14, color=WARM, grow=0.25)
fx("bigtext", "tension", text="MAIN DRIVER (2025 REVIEW)\n*MECHANICAL TENSION*", x=540, y=335, size=50, max_w=940,
   t0=1.3)
fx("bigtext", "tension", text="DOES DAMAGE ADD ANYTHING?\n*STILL DEBATED*", x=540, y=540, size=44, max_w=940, t0=4.3)
fx("endcard", "follow", text="FOLLOW *BODYSCOPE*", y=700,
   credit="3D models: Z-Anatomy (CC BY-SA 4.0),\nbased on BodyParts3D")   # two even lines (one line is 1,007 px wide)
# after the end card (so it is not dimmed): the one-word comment prompt, up from the last line to the end
fx("bigtext", "tension", "follow", text="WERE YOU TOLD IT WAS TEARING?\nCOMMENT *YES* OR *NO*", x=540, y=1150, size=40,
   max_w=940, t0=5.2)

# ---------------------------------------------------------------- arithmetic checked by verify.py
CALC = [
    {"id": "about_eighty", "what": "82% right after and 80% at 48 h in the lowering arm are 'about eighty percent'",
     "expr": "(82 + 80) / 2", "between": [78, 84]},
    {"id": "a_third", "what": "33% of sampled fibers in the lifting arm right after = 'a third' (37% at 48 h)",
     "expr": "33 / 100", "between": [0.30, 0.37]},
    {"id": "protein_falls", "what": "Phillips 1997: +112% at 3 h, +65% at 24 h, +34% at 48 h, falling but still above rest "
     "at 48 h = 'for a day or two'", "expr": "112 > 65 > 34 > 0", "equals": True},
    {"id": "weeks", "what": "Damas 2016: T1 = week 1, T2 = week 3, T3 = week 10 of a 10-week programme", "expr": "10 - 1",
     "equals": 9},
]

# ---------------------------------------------------------------- sourced facts (exact quotes; see research.md)
FACTS = [
    {"claim": "The pectoralis major has two heads, clavicular and sternocostal, named for where they start.",
     "source": "Solari F, Burns B. Anatomy, Thorax, Pectoralis Major. StatPearls (last update July 24, 2023)",
     "url": "https://www.ncbi.nlm.nih.gov/books/NBK525991/",
     "quote": "There are 2 heads of the pectoralis major, the clavicular and the sternocostal, which reference their "
              "area of origin"},
    {"claim": "Both heads attach to the upper arm bone (humerus).",
     "source": "Solari F, Burns B. Anatomy, Thorax, Pectoralis Major. StatPearls (last update July 24, 2023)",
     "url": "https://www.ncbi.nlm.nih.gov/books/NBK525991/",
     "quote": "The insertion of the pectoralis major is at the lateral lip of the intertubercular sulcus of the humerus."},
    {"claim": "Lowering a weight is an eccentric contraction: the working muscle is lengthened while it pulls.",
     "source": "Proske U, Morgan DL. J Physiol 2001",
     "url": "https://doi.org/10.1111/j.1469-7793.2001.00333.x",
     "quote": "In eccentric exercise the contracting muscle is forcibly lengthened; in concentric exercise it shortens."},
    {"claim": "In eight untrained men doing arm curls, 82% of sampled biceps fibers showed disruption right after the "
              "lowering-only arm versus 33% after the lifting-only arm (electron microscopy).",
     "source": "Gibala MJ et al. J Appl Physiol 1995",
     "url": "https://doi.org/10.1152/jappl.1995.78.2.702",
     "quote": "Significantly more fibers were disrupted in post-Ecc (82%) and 48 h-Ecc (80%) samples compared with "
              "post-Con (33%) and 48 h-Con (37%), respectively."},
    {"claim": "Under the electron microscope the hallmark is Z-disc streaming / smearing; these authors read it as "
              "remodeling rather than damage.",
     "source": "Yu JG, Carlsson L, Thornell LE. Histochem Cell Biol 2004",
     "url": "https://doi.org/10.1007/s00418-004-0625-9",
     "quote": "We show that the ultrastructural hallmarks of DOMS, Z-disc streaming, Z-disc smearing, and Z-disc "
              "disruption were present in the biopsies and were significantly more frequent in biopsies taken 2-3 days "
              "and 7-8 days after exercise than in those from controls and 1 h after exercise."},
    {"claim": "The Z-disc anchors the filaments of the sarcomere, the basic contracting unit.",
     "source": "Lange S et al. Biochim Biophys Acta Mol Cell Res 2020",
     "url": "https://doi.org/10.1016/j.bbamcr.2019.02.003",
     "quote": "Two transverse structures, the Z-disc and the M-band, anchor the thin (actin and associated proteins) and "
              "thick (myosin and associated proteins) filaments to the elastic filament system composed of titin."},
    {"claim": "In rats run downhill, 6.9 times more triceps fibers had plasma-membrane wounds than in unexercised controls.",
     "source": "McNeil PL, Khakee R. Am J Pathol 1992 (PMID 1374591)",
     "url": "https://pubmed.ncbi.nlm.nih.gov/1374591/",
     "quote": "The most striking finding of this study was a 6.9-fold increase relative to unexercised controls in the "
              "number of wounded cells in the medial head immediately after eccentric exercise."},
    {"claim": "Inflammation is now generally seen as part of muscle repair (cell-level detail is mostly from animals).",
     "source": "Peake JM et al. J Appl Physiol 2017",
     "url": "https://doi.org/10.1152/japplphysiol.00971.2016",
     "quote": "it is now generally accepted that inflammatory responses, if tightly regulated, are integral to muscle "
              "repair and regeneration"},
    {"claim": "Satellite cells (muscle stem cells) rest on the fiber and multiply within days of hard eccentric exercise.",
     "source": "Snijders T et al. Front Physiol 2015",
     "url": "https://doi.org/10.3389/fphys.2015.00283",
     "quote": "An increase in satellite cell number becomes apparent at 24 h, and peaks at 72 h of post-exercise recovery."},
    {"claim": "Muscle protein synthesis stays above rest for up to about two days after one resistance session.",
     "source": "Phillips SM et al. Am J Physiol 1997",
     "url": "https://doi.org/10.1152/ajpendo.1997.273.1.E99",
     "quote": "Exercise resulted in significant increases above rest in muscle FSR at all times: 3 h = 112%, 24 h = 65%, "
              "48 h = 34% (P < 0.01)."},
    {"claim": "In a 10-week study of ten young men (thigh biopsies), damage and protein synthesis were highest in week 1 "
              "and neither tracked growth; at weeks 3 and 10 protein synthesis did.",
     "source": "Damas F et al. J Physiol 2016",
     "url": "https://doi.org/10.1113/JP272472",
     "quote": "When muscle damage was the highest, so was the integrated MyoPS (at T1), but neither were related to "
              "hypertrophy; however, integrated MyoPS at T2 and T3 were correlated with hypertrophy."},
    {"claim": "Damage was highest in week 1, lower at week 3 and minimal at week 10.",
     "source": "Damas F et al. J Physiol 2016",
     "url": "https://doi.org/10.1113/JP272472",
     "quote": "Muscle damage (Z-band streaming) was the highest during post-RE recovery at T1, lower at T2 and minimal "
              "at T3."},
    {"claim": "A 2025 review names mechanical tension as the primary driver of muscle growth.",
     "source": "Van Every DW, Lees MJ, Wilson B, Nippard J, Phillips SM. J Sport Health Sci 2025",
     "url": "https://doi.org/10.1016/j.jshs.2025.101104",
     "quote": "mechanical tension is widely recognized as the primary driver of muscle growth"},
    {"claim": "Damage is probably not essential for growth; whether it can add to growth is still unclear.",
     "source": "Wackerhage H et al. J Appl Physiol 2019",
     "url": "https://doi.org/10.1152/japplphysiol.00685.2018",
     "quote": "While exercise-induced muscle damage is probably not essential for hypertrophy, it is still unclear "
              "whether and how such muscle damage could augment a hypertrophic response."},
    {"claim": "Researchers have argued both ways about whether damage contributes to growth.",
     "source": "Schoenfeld BJ. J Strength Cond Res 2012",
     "url": "https://doi.org/10.1519/JSC.0b013e31824f207e",
     "quote": "Other researchers, however, have questioned this hypothesis, noting that hypertrophy can occur in the "
              "relative absence of muscle damage."},
    {"claim": "A true pectoralis major tear is most often at the tendon's attachment to the upper arm bone "
              "(description only; wording asked for by the independent fact-check).",
     "source": "Bak K, Cameron EA, Henderson IJ. Knee Surg Sports Traumatol Arthrosc 2000",
     "url": "https://doi.org/10.1007/s001670050197",
     "quote": "Most reported ruptures are complete and are located at the insertion to the humerus."},
]

SOURCES = [
    "Solari F, Burns B. Anatomy, Thorax, Pectoralis Major. StatPearls, updated July 24, 2023, "
    "https://www.ncbi.nlm.nih.gov/books/NBK525991/",
    "Proske U, Morgan DL. J Physiol 2001, https://doi.org/10.1111/j.1469-7793.2001.00333.x",
    "Gibala MJ et al. J Appl Physiol 1995, https://doi.org/10.1152/jappl.1995.78.2.702",
    "Yu JG, Carlsson L, Thornell LE. Histochem Cell Biol 2004, https://doi.org/10.1007/s00418-004-0625-9",
    "Lange S et al. Biochim Biophys Acta Mol Cell Res 2020, https://doi.org/10.1016/j.bbamcr.2019.02.003",
    "McNeil PL, Khakee R. Am J Pathol 1992, https://pubmed.ncbi.nlm.nih.gov/1374591/",
    "Peake JM et al. J Appl Physiol 2017, https://doi.org/10.1152/japplphysiol.00971.2016",
    "Snijders T et al. Front Physiol 2015, https://doi.org/10.3389/fphys.2015.00283",
    "Phillips SM et al. Am J Physiol 1997, https://doi.org/10.1152/ajpendo.1997.273.1.E99",
    "Damas F et al. J Physiol 2016, https://doi.org/10.1113/JP272472",
    "Damas F, Libardi CA, Ugrinowitsch C. Eur J Appl Physiol 2018, https://doi.org/10.1007/s00421-017-3792-9",
    "Wackerhage H et al. J Appl Physiol 2019, https://doi.org/10.1152/japplphysiol.00685.2018",
    "Schoenfeld BJ. J Strength Cond Res 2012, https://doi.org/10.1519/JSC.0b013e31824f207e",
    "Van Every DW et al. J Sport Health Sci 2025, https://doi.org/10.1016/j.jshs.2025.101104",
    "Ferreira DV et al. Physiol Behav 2017, https://doi.org/10.1016/j.physbeh.2017.06.001",
    "Kakwani RG et al. Int Orthop 2007, https://doi.org/10.1007/s00264-006-0171-2",
    "Bak K et al. Knee Surg Sports Traumatol Arthrosc 2000, https://doi.org/10.1007/s001670050197",
]

HASHTAGS = ["#shorts", "#humanbody", "#anatomy", "#3danimation", "#science", "#howitworks", "#benchpress",
            "#musclegrowth", "#chestday", "#bodyscope"]

DESC = """You have probably heard that bench press tears your pecs and they grow back bigger. Only half of that holds up.

Your pectoralis major has two heads: a clavicular head from the collarbone and a sternocostal head from the breastbone and rib cartilages. Both attach to the upper arm bone (humerus). As the bar comes down, those fibers are pulled longer while still producing force: an eccentric (lengthening) contraction.

That lowering phase is where most disruption shows up. In a 1995 study, eight untrained men did arm curls, one arm only lowering the weight and the other only lifting it. Under the electron microscope, 82% of sampled biceps fibers showed disruption right after lowering, against 33% after lifting. The hallmark is "Z-disc streaming": the Z-discs that anchor each sarcomere (the tiny contracting unit) look smeared. Some researchers read those changes as remodeling rather than damage. In rats run downhill, 6.9 times more fibers in the exercised muscle had membrane wounds than in unexercised controls.

Then the response. Inflammation is now generally seen as part of repair (much of the cell-level detail comes from animal studies). Satellite cells, the muscle's stem cells, increase within a day and peak about 72 hours after one hard lengthening workout in young men. Muscle protein building rises too: 112% above rest at 3 hours, 65% at 24 hours and 34% at 48 hours in eight untrained volunteers.

The twist: in a 10-week study of ten young men (thigh biopsies), damage and protein building were both highest in week 1, and neither tracked growth. By weeks 3 and 10 the damage had faded (minimal at week 10) and protein building did track growth. Fiber size had measurably increased only at week 10. The same group argues the early protein building is likely directed at repair. A 2025 review names mechanical tension as the primary driver of muscle growth. A 2019 review calls damage "probably not essential" and says it is "still unclear" whether it can add to growth. So the damage is real, most of all when an exercise is new, but it is probably not the trigger, and scientists still disagree on whether it contributes at all.

Limits: these biopsy studies used arm and thigh muscles, not pecs. For bench press itself the evidence is indirect: in trained men, eight hard sets left the pecs sore for 72 hours with a temporary loss of strength. A true pec tear (most often the tendon tearing away at or near the upper arm bone) is a different, relatively rare injury.

Were you told muscles grow by tearing? YES or NO 👇

{tags}

The 3D anatomy is from the Z-Anatomy atlas (its separate "abdominal part" is coloured with the sternocostal head). The lifter, the sarcomeres and the muscle fiber are drawn illustrations, marked on screen, and are not to scale.

Sources:
{sources}

3D models: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), based on BodyParts3D, The Database Center for Life Science (CC BY-SA 2.1 Japan). This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""

TIKTOK = ("Bench press \"tears\" your pecs so they grow back bigger? Only half of that holds up 🏋️ The damage is real, "
          "but research says it is probably not the trigger. Were you told it was tearing? YES or NO 👇\n"
          "▶ More inside-the-body science on YouTube: search \"BodyScope\" 🫀\n"
          "#anatomy #humanbody #benchpress #musclegrowth #sciencetok #bodyscope\n"
          "3D models: Z-Anatomy / BodyParts3D (CC BY-SA). The lifter, sarcomeres and fiber are illustrations. "
          "Sources in the YouTube description. Not medical advice.")

USING_VIDIQ = ("Using vidIQ: 0 credits (free plan, renews 2026-12-22), so no paid lookups ran; vidiq_balance was called "
               "and returned totalCredits 0. Fallback, as planned: Metricool brand 8613814 read-only analytics "
               "(2026-11-19 to 2026-12-19): pill Short 1,784 views / 26 s average view duration / 60 likes / 11 shares; "
               "flu Short 1,365 views / 30 s / 44 likes / 6 shares; knuckles Short 1,357 views / 24 s / 32 likes / 1 share; "
               "blood-clotting long-form 3 views; 0 comments on every video. Web trend check (search results, titles "
               "only): fitness media are running 'micro-tear myth' pieces (Arnold's Pump Club 'The Muscle Micro-tear "
               "Myth', AOL 'New Research Debunks Major Muscle Building Myths'), and the Nov 2025 review 'Load-induced "
               "human skeletal muscle hypertrophy: Mechanisms, myths, and misconceptions' names mechanical tension as "
               "the primary driver (that review does not discuss damage itself). What that changed: the flu Short's "
               "inverted-myth hook has the longest average view duration, so this one opens on the myth and holds the "
               "answer to the second half ('Only half of that holds up'); the title keeps the plain question + emoji + "
               "twist shape of the best-viewed Short; and because no video has a comment yet, the last 5 s show a "
               "one-word YES/NO comment prompt on screen, repeated in the pinned comment.")

spec = {
    "slug": "2026-12-19-pecs-bench-press",
    "series": "One-off",
    "topic": "a shorter video about specifically the pecs and what happens during a bench press to muscles tearing "
             "and then getting built back up (Michael's queue, Shorts)",
    "using_vidiq": USING_VIDIQ,
    "sentences": S,
    "shots": json.loads((EP / "shots.json").read_text()),
    "fx": FX,
    "calc": CALC,
    "voice_lex": {"tears": "tares (am_puck reads the correct spelling as 'teers', the crying kind)"},
    "facts": FACTS,
    "thumbnail": {"shot": "chest", "zoom": 1.22, "center": [0.5, 0.5], "top": "DO PECS GROW",
                  "bottom": "*BY TEARING?*"},
    "metadata": {
        "youtube_title": "What Does Bench Press Do to Your Pecs? 🏋️ Tearing Probably Isn't Why They Grow",
        "youtube_tags": ["what happens to your pecs when you bench press", "bench press muscles worked",
                         "do muscles grow by tearing", "micro tears muscle growth", "muscle damage and hypertrophy",
                         "pectoralis major anatomy", "how muscles grow", "mechanical tension", "human body",
                         "3d anatomy", "bodyscope"],
        "hashtags": HASHTAGS,
        "description": DESC.format(tags=" ".join(HASHTAGS), sources="\n".join("• " + s for s in SOURCES)),
        "pinned_comment": "Were you told muscles grow by tearing? YES or NO 👇",
        "tiktok_caption": TIKTOK,
    },
}

assert len(spec["metadata"]["description"]) <= 4900, "YouTube descriptions stop at 5,000 characters"
assert sum(len(t) for t in spec["metadata"]["youtube_tags"]) + len(spec["metadata"]["youtube_tags"]) <= 480, "tags over ~500"
(EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
n = sum(len(x["say"].split()) for x in S)
print(f"spec.json: {len(S)} sentences, {n} words, {len(FX)} fx, title {len(spec['metadata']['youtube_title'])} chars, "
      f"description {len(spec['metadata']['description'])} chars")


# ---------------------------------------------------------------- layout report (boxes measured in code)
def layout():
    import compose
    PW, PH, W, H = 1620, 2880, 1080, 1920
    shots = spec["shots"]

    def P(shot, c, u, p):
        z = c["z"][0] + (c["z"][1] - c["z"][0]) * u
        w, h = PW / z, PH / z
        cx = c["c0"][0] + (c["c1"][0] - c["c0"][0]) * u
        cy = c["c0"][1] + (c["c1"][1] - c["c0"][1]) * u
        x0 = min(PW - w, max(0.0, cx * PW - w / 2))
        y0 = min(PH - h, max(0.0, cy * PH - h / 2))
        s = W / w
        return (p[0] * PW - x0) * s, (p[1] * PH - y0) * s

    bad = 0
    for f in FX:
        a = f["span"][0]
        sen = S[a]
        plate = shots[sen["shot"]].get("same_as", sen["shot"])
        c = sen.get("cam") or shots[sen["shot"]].get("cam", {"z": [1, 1.08], "c0": [0.5, 0.5], "c1": [0.5, 0.5]})
        if f["type"] == "label":
            meta = json.loads((EP / "build" / "shots" / plate / "meta.json").read_text())
            spr = compose.text_sprite(f["text"], f.get("size", 44), f.get("max_w", 640), stroke=4, box=(8, 16, 38, 215))
            hh, ww = spr.shape[:2]
            for u in (0.0, 1.0):
                ax, ay = P(sen["shot"], c, u, meta["anchors"][f["anchor"]])
                ax, ay = ax + f.get("adx", 0), ay + f.get("ady", 0)
                lx, ly = ax + f.get("dx", 0), ay + f.get("dy", -160)
                cl_x = min(W - ww / 2 - 24, max(ww / 2 + 24, lx))
                cl_y = min(1385 - 190, max(230, ly))
                flag = "" if (abs(cl_x - lx) < 1 and abs(cl_y - ly) < 1) else "  <-- CLAMPED"
                lines = f["text"].count("\n") + 1
                wrapped = round((hh - 52) / (f.get("size", 44) * 1.14))
                if wrapped != lines:
                    flag += f"  <-- WRAPS to {wrapped} lines"
                bad += bool(flag)
                print(f"label  s{a} u={u:.0f} anchor=({ax:.0f},{ay:.0f}) box x {cl_x - ww / 2:.0f}-{cl_x + ww / 2:.0f} "
                      f"y {cl_y - hh / 2:.0f}-{cl_y + hh / 2:.0f} | {f['text'][:28]!r}{flag}")
        elif f["type"] in ("bigtext", "title"):
            if f["type"] == "title":
                spr = compose.text_sprite(f["text"], f.get("size", 78), f.get("max_w", 960), stroke=10)
                pad = 18
            else:
                spr = compose.text_sprite(f["text"], f.get("size", 64), f.get("max_w", 900), stroke=7, box=(8, 16, 38, 215))
                pad = 29
            hh, ww = spr.shape[:2]
            x, y = f.get("x", 540), f.get("y", 330 if f["type"] == "title" else 960)
            lines = f["text"].count("\n") + 1
            size = f.get("size", 78 if f["type"] == "title" else 64)
            wrapped = round((hh - 2 * pad) / (size * 1.14))
            flag = "" if wrapped == lines else f"  <-- WRAPS to {wrapped} lines"
            if x - ww / 2 < 10 or x + ww / 2 > 1070 or y + hh / 2 > 1262:
                flag += "  <-- OFF / INTO CAPTIONS"
            bad += bool(flag)
            print(f"{f['type']:7s}s{a} box x {x - ww / 2:.0f}-{x + ww / 2:.0f} y {y - hh / 2:.0f}-{y + hh / 2:.0f} | "
                  f"{f['text'][:28]!r}{flag}")
        elif f["type"] == "panel":
            x, y, w, h = f["x"], f["y"], f["w"], f["h"]
            t = compose.text_sprite(f["title"], f.get("title_size", 34), w - 60, stroke=4, box=(70, 30, 12, 235))
            tl = round((t.shape[0] - 52) / (f.get("title_size", 34) * 1.14))
            tag = compose.text_sprite(f.get("tag", "ILLUSTRATION"), 22, 700, fill=(205, 215, 235), stroke=2, box=(30, 18, 10, 230))
            flag = "" if tl == 1 else f"  <-- TITLE WRAPS to {tl} lines"
            print(f"panel  s{a} {f['kind']:9s} y {y - h / 2:.0f}-{y + h / 2:.0f} title w {t.shape[1]} (top {y - h / 2 - t.shape[0] + 6:.0f}) "
                  f"tag box x {w - tag.shape[1] - 14:.0f}-{w - 14:.0f} y {h - tag.shape[0] - 12:.0f}-{h - 12:.0f} | {f['title'][:30]!r}{flag}")
            bad += bool(flag)
            boxes = []
            for lab in f.get("labels", []):
                spr = compose.text_sprite(lab["text"], lab.get("size", 30), lab.get("max_w", 460), stroke=3, box=(8, 16, 38, 225))
                hh, ww = spr.shape[:2]
                x0, y0, x1, y1 = lab["x"] - ww / 2, lab["y"] - hh / 2, lab["x"] + ww / 2, lab["y"] + hh / 2
                lines = lab["text"].count("\n") + 1
                wrapped = round((hh - 50) / (lab.get("size", 30) * 1.14))
                flag = "" if wrapped == lines else f"  <-- WRAPS to {wrapped} lines"
                if x0 < 4 or x1 > w - 4 or y0 < 4 or y1 > h - 4:
                    flag += "  <-- OUTSIDE PANEL"
                if x1 > w - tag.shape[1] - 14 and y1 > h - tag.shape[0] - 12:
                    flag += "  <-- ON THE TAG"
                for (bx0, by0, bx1, by1, bt) in boxes:
                    if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                        flag += f"  <-- OVERLAPS {bt!r}"
                boxes.append((x0, y0, x1, y1, lab["text"][:14]))
                bad += bool(flag)
                print(f"   lab x {x0:.0f}-{x1:.0f} y {y0:.0f}-{y1:.0f} | {lab['text'][:30]!r}{flag}")
    print("LAYOUT", "OK" if not bad else f"{bad} flag(s)")


if "--layout" in sys.argv:
    layout()
