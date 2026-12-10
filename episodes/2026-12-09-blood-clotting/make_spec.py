"""Builds spec.json for the 2026-12-09 long-form episode (How your blood clots after you get cut).
Run: python3 episodes/2026-12-09-blood-clotting/make_spec.py   (from the repo root)
shots come from shots.json (rendered plates); everything else is written here so the sentence
indices used by fx spans cannot drift.
"""
import json
import sys
from pathlib import Path

EP = Path(__file__).resolve().parent
sys.path.insert(0, str(EP.parent.parent / "pipeline"))
from diagrams import clot_x  # noqa: E402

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


# ---------------------------------------------------------------- script
say("hook", "Cut your finger, and the blood in that cut turns from a liquid into a solid plug.", "finger",
    "Cut your finger, | and the blood in that cut | turns from a *liquid* | into a *solid plug.*", "hook",
    cam(1.18, 1.32, [0.27, 0.3], [0.22, 0.24]))
say("past", "But the blood flowing right past it stays liquid.", "body",
    "But the blood flowing | right past it | stays *liquid.*", None, cam(1.0, 1.08, [0.5, 0.48], [0.5, 0.5]))
say("two", "Your body has to do two opposite things at once, in the same blood.", "hand",
    "Your body has to do | *two opposite things* | at once, | in the same blood.", None, cam(1.25, 1.36, [0.3, 0.45], [0.27, 0.42]))
say("five", "And in lab measurements, the clot forms when less than five percent of its key enzyme has even been made.", "hand",
    "And in lab measurements, | the clot forms | when *less than 5%* | of its key enzyme | has even been made.", "reveal",
    cam(1.36, 1.46, [0.27, 0.42], [0.25, 0.4]))
say("plan", "Let's go step by step, including why the famous clotting cascade from biology class isn't quite what happens in a real cut.",
    "hand", "Let's go *step by step*, | including why the famous | *clotting cascade* | from biology class | "
    "isn't quite what happens | in a real cut.", None, cam(1.2, 1.12, [0.33, 0.45], [0.35, 0.47]), pause=0.45)

# Step 1
say("squeeze", "Step one is immediate: the damaged blood vessels contract, and a clot starts to form.", "finger",
    "Step one is *immediate*: | the damaged blood vessels | *contract*, | and a clot starts to form.", None,
    cam(1.05, 1.14, [0.45, 0.45], [0.42, 0.42]), pause=0.45)

# Step 2
say("crew", "The repair crew is already in your blood: platelets.", "finger",
    "The repair crew | is already in your blood: | *platelets.*", None, cam(1.1, 1.18, [0.42, 0.42], [0.4, 0.4]))
say("mk", "They aren't even whole cells, just fragments shed by cells in your bone marrow called megakaryocytes, and they have no nucleus.",
    "marrow", "They aren't even whole cells, | just *fragments* | shed by cells in your *bone marrow* | called megakaryocytes, | "
    "and they have *no nucleus.*", None, cam(1.05, 1.12, [0.5, 0.55], [0.5, 0.58]))
say("rate", "Your marrow makes about a hundred billion of them every day, over a million every second.", "marrow",
    "Your marrow makes about | *100 billion* of them | every day, | *over a million* every second.", None,
    cam(1.12, 1.2, [0.5, 0.58], [0.5, 0.6]))
say("cube", "A cube of blood just one millimeter on each side holds roughly one hundred fifty thousand to four hundred thousand.",
    "marrow", "A cube of blood | just *1 millimeter* on each side | holds roughly | *150,000 to 400,000.*", None,
    cam(1.2, 1.26, [0.5, 0.6], [0.5, 0.6]))
say("glide", "Normally, they drift through your vessels switched off and non-sticky.", "finger",
    "Normally, | they drift through your vessels | *switched off* | and *non-sticky.*", None, cam(1.05, 1.12, [0.42, 0.42], [0.4, 0.4]))
say("collagen", "But a cut exposes what lies under the vessel lining, including collagen.", "finger",
    "But a cut exposes | what lies under | the vessel lining, | including *collagen.*", None, cam(1.12, 1.2, [0.38, 0.36], [0.35, 0.33]))
say("vwf", "In fast-flowing blood, a protein called von Willebrand factor makes the first catch.", "finger",
    "In fast-flowing blood, | a protein called | *von Willebrand factor* | makes the *first catch.*")
say("stretch", "In lab flow experiments, it stretches from a tight ball into a sticky strand once the flow gets fast enough.", "finger",
    "In lab flow experiments, | it stretches | from a *tight ball* | into a *sticky strand* | once the flow | gets fast enough.",
    None, cam(1.2, 1.28, [0.35, 0.33], [0.33, 0.31]))
say("on", "Platelets that touch the collagen switch on.", "finger", "Platelets that touch | the collagen | *switch on.*")
say("signals", "They change shape and release signals, like A D P and thromboxane, that switch on even more platelets.", "finger",
    "They *change shape* | and release signals, | like *ADP* and *thromboxane*, | that switch on | even more platelets.",
    None, cam(1.1, 1.18, [0.4, 0.4], [0.38, 0.38]))
say("bridge", "Then a receptor on their surface grabs fibrinogen, which links one platelet to the next.", "finger",
    "Then a receptor | on their surface | grabs *fibrinogen*, | which *links* one platelet | to the next.")
say("plug", "The result is a plug of platelets, the first seal over the hole.", "finger",
    "The result is | a *plug of platelets*, | the *first seal* | over the hole.", None, cam(1.18, 1.26, [0.36, 0.36], [0.34, 0.34]))
say("needs", "But that plug still needs reinforcing.", "finger", "But that plug | still needs *reinforcing.*", pause=0.45)

# Step 3
say("cascade", "You may have seen the clotting cascade: a long chain of numbered factors.", "hand",
    "You may have seen | the *clotting cascade*: | a long chain | of numbered factors.", None, cam(1.05, 1.12, [0.45, 0.47], [0.43, 0.46]))
say("xii", "One of its starting points, factor twelve, is crucial for clotting in a test tube.", "hand",
    "One of its starting points, | *factor XII*, | is crucial for clotting | in a *test tube.*")
say("nobleed", "Yet people who lack factor twelve don't bleed excessively.", "hand",
    "Yet people who lack | factor XII | *don't bleed excessively.*", "reveal", cam(1.12, 1.18, [0.43, 0.46], [0.42, 0.45]))
say("outside", "In a real cut, the trigger sits outside the blood.", "finger",
    "In a real cut, | the trigger sits | *outside the blood.*", None, cam(1.05, 1.12, [0.42, 0.4], [0.4, 0.38]))
say("tf", "Cells in the outer wall of your blood vessels carry a protein called tissue factor, kept out of the blood's reach.",
    "finger", "Cells in the *outer wall* | of your blood vessels | carry a protein called | *tissue factor*, | "
    "kept out of the blood's reach.")
say("envelope", "Researchers call it a hemostatic envelope.", "finger",
    "Researchers call it | a *hemostatic envelope.*", None, cam(1.14, 1.2, [0.38, 0.36], [0.37, 0.35]))
say("trace", "When blood touches it, tissue factor teams up with factor seven, and together they set off the first trace of thrombin.",
    "finger", "When blood touches it, | tissue factor teams up | with *factor VII*, | and together they set off | "
    "the *first trace* of thrombin.")
say("switch", "Thrombin is the master switch of clotting.", "finger", "*Thrombin* is | the master switch | of clotting.",
    None, cam(1.08, 1.15, [0.42, 0.4], [0.4, 0.38]))
say("amp", "That first trace switches on platelets, and two helper factors, five and eight.", "finger",
    "That first trace | switches on *platelets*, | and two helper factors, | *V and VIII.*")
say("burst", "Then, on the surface of the switched-on platelets, those helpers build two linked enzyme machines that, together, make thrombin on a massive scale.",
    "finger", "Then, on the surface | of the switched-on platelets, | those helpers build | *two linked enzyme machines* | "
    "that, together, make thrombin | on a *massive scale.*", None, cam(1.15, 1.22, [0.4, 0.38], [0.38, 0.36]))
say("hemo", "This is the stage that fails in hemophilia: one of those machines can't be built, so the big wave is weak or never comes.",
    "finger", "This is the stage | that fails in *hemophilia*: | one of those machines | can't be built, | "
    "so the big wave | is *weak* or *never comes.*")
say("strange", "And here is the strange part.", "hand", "And here is | the *strange part.*", "question",
    cam(1.1, 1.16, [0.42, 0.45], [0.41, 0.44]))
say("lt5", "In lab measurements, the clot forms when less than five percent of the thrombin has been made.", "hand",
    "In lab measurements, | the clot forms | when *less than 5%* | of the thrombin | has been made.")
say("gt95", "More than ninety-five percent arrives afterwards, and more thrombin makes a more stable clot.", "hand",
    "*More than 95%* | arrives *afterwards*, | and more thrombin | makes a *more stable clot.*", "reveal",
    cam(1.16, 1.22, [0.41, 0.44], [0.4, 0.43]), pause=0.45)

# Step 4
say("fgn", "Thrombin's main target is fibrinogen, which your blood plasma carries at about two to four grams in every liter.", "finger",
    "Thrombin's main target | is *fibrinogen*, | which your blood plasma carries | at about *2 to 4 grams* | in every liter.",
    None, cam(1.05, 1.12, [0.42, 0.4], [0.4, 0.38]))
say("net", "Thrombin snips small pieces off it, and the result, fibrin, sticks to itself, building fibers that branch into a three-dimensional net.",
    "finger", "Thrombin *snips* small pieces off it, | and the result, *fibrin*, | sticks to itself, | building fibers | "
    "that branch into | a *3D net.*")
say("trap", "Red blood cells, white blood cells and more platelets get caught in it.", "finger",
    "Red blood cells, | white blood cells | and more platelets | get *caught* in it.", None, cam(1.14, 1.2, [0.4, 0.38], [0.38, 0.36]))
say("xiii", "Then factor thirteen, also switched on by thrombin, cross-links the fibers like staples.", "finger",
    "Then *factor XIII*, | also switched on by thrombin, | *cross-links* the fibers | like staples.")
say("mice", "Filming plugs as they formed in living mice, researchers found they aren't uniform.", "finger",
    "Filming plugs | as they formed | in *living mice*, | researchers found | they *aren't uniform.*", None,
    cam(1.08, 1.14, [0.42, 0.4], [0.41, 0.39]))
say("core", "There's a tightly packed core, where thrombin and fibrin are concentrated, under an unstable shell of less activated platelets.",
    "finger", "There's a tightly packed *core*, | where thrombin and fibrin | are concentrated, | under an *unstable shell* | "
    "of less activated platelets.", None, None, pause=0.45)

# Step 5
say("why", "Why doesn't this chain reaction spread through your whole bloodstream?", "body",
    "Why doesn't this chain reaction | spread through | your *whole bloodstream?*", "question", cam(1.0, 1.08, [0.5, 0.5], [0.5, 0.48]))
say("brakes", "Built-in brakes switch clotting off once a sufficient clot has formed.", "body",
    "Built-in *brakes* | switch clotting off | once a sufficient clot | has formed.", None, cam(1.2, 1.26, [0.62, 0.5], [0.62, 0.5]))
say("at", "A protein called antithrombin shuts thrombin down, and prostacyclin keeps platelets from clumping.", "body",
    "A protein called *antithrombin* | shuts thrombin down, | and *prostacyclin* | keeps platelets | from clumping.")
say("twist", "The cleverest brake is a twist.", "body", "The cleverest brake | is a *twist.*", None, cam(1.26, 1.32, [0.62, 0.48], [0.62, 0.47]))
say("tm", "When thrombin binds a protein on the vessel lining called thrombomodulin, it switches sides.", "body",
    "When thrombin binds | a protein on the vessel lining | called *thrombomodulin*, | it *switches sides.*")
say("pc", "It stops making fibrin, and instead activates protein C, which disables helper factors five and eight.", "body",
    "It stops making fibrin, | and instead activates | *protein C*, | which *disables* | helper factors *V and VIII.*")
say("builder", "So the enzyme that builds the clot can also help shut clotting down.", "body",
    "So the enzyme | that *builds* the clot | can also help | *shut clotting down.*", "reveal", pause=0.45)

# Step 6
say("contract", "Next, platelets pull on the fibrin, and the clot contracts.", "finger",
    "Next, platelets *pull* | on the fibrin, | and the clot *contracts.*", None, cam(1.05, 1.12, [0.42, 0.4], [0.4, 0.38]))
say("poly", "In lab studies, the red blood cells inside get squeezed into tightly packed, many-sided shapes that form a seal.",
    "finger", "In lab studies, | the red blood cells inside | get *squeezed* | into tightly packed, | *many-sided shapes* | "
    "that form a seal.")
say("apart", "And the clot is built to be taken apart.", "finger", "And the clot is built | to be *taken apart.*",
    None, cam(1.12, 1.18, [0.4, 0.38], [0.38, 0.36]))
say("tpa", "The vessel lining releases an enzyme called T P A, which turns plasminogen into plasmin, an enzyme that digests fibrin.",
    "finger", "The vessel lining releases | an enzyme called *tPA*, | which turns plasminogen | into *plasmin*, | "
    "an enzyme that *digests fibrin.*")
say("x500", "Bound to fibrin, T P A works about five hundred times more efficiently, so the clot helps trigger its own breakdown.",
    "finger", "Bound to fibrin, | tPA works about | *500 times* more efficiently, | so the clot helps trigger | "
    "its *own breakdown.*", "reveal", cam(1.18, 1.24, [0.38, 0.36], [0.37, 0.35]), pause=0.45)

# Step 7
say("scaffold", "Meanwhile, the clot doubles as scaffolding for repair.", "finger",
    "Meanwhile, | the clot doubles as | *scaffolding* for repair.", None, cam(1.05, 1.12, [0.42, 0.4], [0.4, 0.38]))
say("gf", "Platelets release growth factors that stimulate skin cells.", "finger",
    "Platelets release | *growth factors* | that stimulate skin cells.")
say("crawl", "As early as twelve hours after an injury, skin cells at the edge switch on, and crawl across to close the gap.",
    "finger", "As early as *12 hours* | after an injury, | skin cells at the edge | switch on, | and *crawl across* | "
    "to close the gap.", None, cam(1.12, 1.18, [0.4, 0.38], [0.38, 0.36]))
say("fibro", "Fibroblasts then replace the fibrin with new tissue, and remodeling can continue for years.", "finger",
    "*Fibroblasts* then replace | the fibrin with new tissue, | and remodeling | can continue for *years.*")
say("scar", "Even then, a scar only regains up to eighty percent of the skin's original strength.", "finger",
    "Even then, | a scar only regains | *up to 80%* | of the skin's | original strength.", "reveal",
    cam(1.18, 1.24, [0.38, 0.36], [0.37, 0.35]), pause=0.45)

# What we still don't know
say("unknown", "What is still unknown?", "hand", "What is still *unknown?*", "question", cam(1.05, 1.1, [0.45, 0.47], [0.44, 0.46]))
say("weisel", "In a twenty seventeen review, two fibrin researchers wrote that some basic aspects of clotting and clot breakdown remain unknown.",
    "hand", "In a *2017 review*, | two fibrin researchers wrote | that some *basic aspects* | of clotting and clot breakdown | "
    "remain *unknown.*")
say("stop", "Even what stops skin cells from crawling once they meet in the middle is described as undetermined.", "hand",
    "Even what *stops* skin cells | from crawling | once they meet in the middle | is described as *undetermined.*",
    None, cam(1.12, 1.18, [0.43, 0.45], [0.42, 0.44]))
say("program", "Every paper cut runs this whole program: liquid everywhere, solid in one exact spot.", "finger",
    "Every paper cut | runs this whole program: | *liquid everywhere*, | *solid* in one exact spot.", "reveal",
    cam(1.18, 1.3, [0.3, 0.3], [0.24, 0.25]))
say("which", "Which step surprised you the most?", "body", "Which step | surprised you *the most?*", "question",
    cam(1.0, 1.06, [0.5, 0.5], [0.5, 0.48]))
say("cta", "Tell us in the comments, and subscribe to BodyScope for more of what really happens inside your body.", "body",
    "Tell us in the comments, | and subscribe to *BodyScope* | for more of what really happens | inside your body.")

# ---------------------------------------------------------------- pronunciation (Kokoro / espeak respellings)
# Checked in build/phonemes.txt: the plain spellings came out FIB-rin, PLAZ-min-o-gen, "uh D P", "T P uh".
import re as _re  # noqa: E402
VOICE_LEX = {"fibrinogen": "fy-brinnogen", "fibrin": "fy-brin", "Fibroblasts": "Fye-bro-blasts",
             "plasminogen": "plaz-minnojen", "thromboxane": "throm-boxane", "thrombomodulin": "thrombo-modulin",
             "A D P": "ADP", "T P A": "TPA"}
for _x in S:
    _x["text"] = _x["say"]                       # what is said, in normal spelling (captions, research.md)
    for _w, _r in VOICE_LEX.items():
        _x["say"] = _re.sub(r"\b" + _re.escape(_w) + r"\b", _r, _x["say"])

# ---------------------------------------------------------------- fx
FX = []


def fx(typ, a, b=None, **kw):
    d = {"type": typ, "span": [K[a], K[b or a]]}
    d.update(kw)
    FX.append(d)


def chapter(key, text, end=None):
    fx("chapter", key, end, text=text, size=32)


def panel(key, kind, title, end=None, chain=None, **kw):
    """chain: 'in' (fade in only), 'mid' (no fades), 'out' (fade out only) for seamless panel sequences."""
    d = dict(kind=kind, title=title)
    if chain in ("mid", "out"):
        d["fade_in"] = 0
    if chain in ("in", "mid"):
        d["fade_out"] = 0
    d.update(kw)
    fx("panel", key, end, **d)


# hook
fx("pulse", "hook", strength=0.75, dim=0.5)
fx("spot", "hook", anchors=["cut"], color=[90, 70, 255], size=60)
fx("title", "hook", text="HOW YOUR BLOOD\n*CLOTS*", size=96, x=1250, y=300, max_w=1150, fade_in=0)
fx("stream", "past", path="aorta", n=18, period=2.2, size=16, color=[90, 90, 255])
fx("label", "past", anchor="aorta", text="STILL *LIQUID*", dx=420, dy=-60, size=46)
fx("spot", "two", "five", anchors=["cut"], color=[90, 70, 255], size=52)
fx("label", "two", anchor="cut", text="*SOLID* HERE", dx=330, dy=40, size=46)
fx("bigtext", "two", text="LIQUID *EVERYWHERE ELSE*", x=1330, y=560, size=60, max_w=900)
fx("bigtext", "five", text="CLOT FORMS AT *< 5%*\nOF ITS KEY ENZYME", x=1330, y=520, size=70, max_w=900)
fx("bigtext", "five", text="LAB MEASUREMENTS", x=1330, y=680, size=30, max_w=600)
fx("bigtext", "plan", text="7 STEPS\nFROM *CUT* TO *SCAR*", x=1330, y=500, size=72, max_w=900)
# step 1
chapter("squeeze", "STEP 1 · THE SQUEEZE")
panel("squeeze", "squeeze", "A DAMAGED VESSEL CONTRACTS", anchor="cut")
# step 2
chapter("crew", "STEP 2 · THE PLATELET PLUG")
panel("crew", "flow", "PLATELETS RIDE ALONG IN THE BLOOD")
panel("mk", "mk", "MEGAKARYOCYTE SHEDS PLATELETS")
fx("label", "mk", anchor="hip", text="BONE MARROW", dx=60, dy=-200, size=42)   # after the panel: not dimmed
fx("bigtext", "rate", text="~*100 BILLION* A DAY", x=1330, y=430, size=76, max_w=980)
fx("bigtext", "rate", text="OVER *1 MILLION* EVERY SECOND", x=1330, y=580, size=52, max_w=980, t0=1.6)
panel("cube", "cube", "1 CUBIC MILLIMETER OF BLOOD",
      labels=[{"text": "150,000 TO 400,000 PLATELETS", "x": 490, "y": 560, "size": 32, "max_w": 820, "after": 1.2}])
panel("glide", "flow", "SWITCHED OFF, NON-STICKY")
panel("collagen", "plug", "A CUT EXPOSES COLLAGEN", p=[0, 1], chain="in")
panel("vwf", "plug", "VON WILLEBRAND FACTOR CATCHES", p=[1, 1.6], chain="mid")
panel("stretch", "plug", "IT STRETCHES IN FAST FLOW", p=[1.6, 2.0], chain="mid", tag="ILLUSTRATION · LAB FLOW EXPERIMENTS")
panel("on", "plug", "PLATELETS SWITCH ON", p=[2, 3], chain="mid")
panel("signals", "plug", "SIGNALS: ADP + THROMBOXANE", p=[3, 4], chain="mid")
panel("bridge", "plug", "FIBRINOGEN LINKS PLATELETS", p=[4, 5], chain="mid")
panel("plug", "plug", "THE PLATELET PLUG", "needs", p=[5, 6], chain="out")
# step 3
chapter("cascade", "STEP 3 · THE THROMBIN BURST")
panel("cascade", "cascade", "THE CLASSIC CASCADE (A LAB MAP)", build=True, chain="in")
panel("xii", "cascade", "FACTOR XII: KEY IN A TEST TUBE", mark=1, chain="mid")
panel("nobleed", "cascade", "LACKING XII: NO EXCESS BLEEDING", mark=2, chain="out")
panel("outside", "envelope", "THE TRIGGER SITS OUTSIDE THE BLOOD", chain="in")
panel("tf", "envelope", "TISSUE FACTOR (GREEN) IN THE OUTER WALL", chain="mid")
panel("envelope", "envelope", "A HEMOSTATIC ENVELOPE", chain="mid")
panel("trace", "envelope", "TISSUE FACTOR + VII: FIRST THROMBIN", cut=True, spark=True, chain="out")
panel("switch", "stages", "1 · START: A TRACE OF THROMBIN", focus=1, chain="in")
panel("amp", "stages", "2 · PLATELETS + HELPERS SWITCH ON", focus=2, chain="mid")
panel("burst", "stages", "3 · THE THROMBIN BURST", focus=3, chain="mid")
panel("hemo", "stages", "HEMOPHILIA A OR B: NO BIG WAVE", focus=3, hemo=True, chain="out")
XC = round(clot_x(0.04), 4)
AX = [{"text": "TOTAL THROMBIN MADE", "x": 250, "y": 44, "size": 26, "max_w": 420},
      {"text": "TIME", "x": 520, "y": 614, "size": 26, "max_w": 300}]
XCP = int(0.12 * 980 + (0.94 - 0.12) * 980 * XC)            # clot time in panel px (k_curve axes)
CLOT = {"text": "CLOT FORMS: UNDER 5% MADE", "x": XCP + 40, "y": 300, "size": 28, "max_w": 420}
panel("strange", "curve", "THROMBIN MADE OVER TIME (LAB)", draw=[0.0, 0.0], chain="in", share=0.04, labels=AX)
panel("lt5", "curve", "THROMBIN MADE OVER TIME (LAB)", draw=[0.0, XC], chain="mid", share=0.04,
      labels=AX + [dict(CLOT, after=3.9)])
panel("gt95", "curve", "MORE THAN 95% COMES AFTER THE CLOT", draw=[XC, 1.0], fill_after=True, chain="out", share=0.04,
      labels=AX + [CLOT, {"text": "OVER 95%", "x": 760, "y": 480, "size": 34, "max_w": 300, "after": 1.5}])
# step 4
chapter("fgn", "STEP 4 · THE FIBRIN NET")
panel("fgn", "fibrin", "FIBRINOGEN: 2–4 G/L OF PLASMA", p=[0, 1], chain="in")
panel("net", "fibrin", "THROMBIN MAKES A FIBRIN NET", p=[1, 2.6], chain="mid")
panel("trap", "fibrin", "CELLS GET CAUGHT", p=[2.6, 3], chain="mid")
panel("xiii", "fibrin", "FACTOR XIII CROSS-LINKS", p=[3, 3.9], chain="out")
panel("mice", "coreshell", "CORE AND SHELL", "core", tag="ILLUSTRATION · MICE",
      labels=[{"text": "SHELL: LESS ACTIVATED PLATELETS", "x": 490, "y": 66, "size": 28, "max_w": 600, "after": 1.0},
              {"text": "CORE: THROMBIN + FIBRIN", "x": 250, "y": 628, "size": 26, "max_w": 460, "after": 1.6}])
# step 5
chapter("why", "STEP 5 · THE BRAKES")
fx("pulse", "why", strength=0.7, dim=0.4)
fx("stream", "why", path="aorta", n=18, period=2.2, size=16, color=[90, 90, 255])
fx("bigtext", "brakes", text="BUILT-IN *BRAKES*", x=1400, y=480, size=80, max_w=900)
panel("at", "brakes", "ANTITHROMBIN + PROSTACYCLIN", focus="at", x=1400, w=900,
      labels=[{"text": "ANTITHROMBIN (BLUE) GRABS THROMBIN (PINK)", "x": 450, "y": 80, "size": 28, "max_w": 820},
              {"text": "PROSTACYCLIN: PLATELETS STAY OFF", "x": 330, "y": 600, "size": 24, "max_w": 600, "after": 1.5}])
TMLAB = {"text": "THROMBOMODULIN", "x": 330, "y": 600, "size": 28, "max_w": 500}
panel("twist", "brakes", "THROMBIN MEETS THROMBOMODULIN", "tm", focus="tm", tt=[0.0, 1.5], chain="in", x=1400, w=900,
      labels=[{"text": "THROMBIN", "x": 420, "y": 70, "size": 28, "max_w": 300}, TMLAB])
PCLAB = [{"text": "THROMBIN, NOW A BRAKE", "x": 300, "y": 392, "size": 26, "max_w": 420}, TMLAB,
         {"text": "PROTEIN C", "x": 600, "y": 360, "size": 26, "max_w": 300}]
panel("pc", "brakes", "PROTEIN C DISABLES V + VIII", focus="tm", tt=[1.4, 3.6], chain="mid", x=1400, w=900, labels=PCLAB)
panel("builder", "brakes", "THE BUILDER BECOMES A BRAKE", focus="tm", tt=[3.6, 3.6], chain="out", x=1400, w=900, labels=PCLAB)
# step 6
chapter("contract", "STEP 6 · SHRINK AND CLEAN UP")
panel("contract", "contract", "THE CLOT CONTRACTS", "poly", tag="ILLUSTRATION · LAB STUDIES")
panel("apart", "lysis", "BUILT TO BE TAKEN APART", p=[0, 0.3], chain="in")
panel("tpa", "lysis", "TPA: PLASMINOGEN → PLASMIN", p=[0.3, 1.3], chain="mid")
panel("x500", "lysis", "ON FIBRIN: ~500 TIMES MORE EFFICIENT", p=[1.3, 2.0], chain="out", tag="ILLUSTRATION · LAB")
# step 7
chapter("scaffold", "STEP 7 · HEALING")
panel("scaffold", "heal", "THE CLOT AS SCAFFOLD", p=[0, 0], tl=[0.1, 0.1], chain="in")
panel("gf", "heal", "GROWTH FACTORS FROM PLATELETS", p=[0, 0.15], tl=[0.1, 0.1], chain="mid")
panel("crawl", "heal", "~12 H: EDGE CELLS SWITCH ON", p=[0.15, 1.0], tl=[0.1, 0.3], chain="mid")
panel("fibro", "heal", "FIBROBLASTS BUILD NEW TISSUE", p=[1.0, 2.0], tl=[0.3, 0.7], chain="mid")
panel("scar", "heal", "A SCAR: UP TO 80% OF THE STRENGTH", p=[2.0, 2.0], tl=[0.7, 0.7], chain="out")
# unknowns
chapter("unknown", "WHAT WE STILL DON'T KNOW")
fx("bigtext", "unknown", text="STILL *UNKNOWN*", x=1330, y=480, size=86, max_w=900)
fx("bigtext", "weisel", text="REVIEW, 2017: SOME *BASIC ASPECTS* OF CLOTTING AND CLOT BREAKDOWN REMAIN *UNKNOWN*",
   x=1330, y=480, size=52, max_w=980)
fx("bigtext", "stop", text="HOW SKIN CELLS *STOP* CRAWLING WHEN THEY MEET: *UNDETERMINED*", x=1330, y=480, size=52, max_w=980)
fx("pulse", "program", strength=0.75, dim=0.5)
fx("spot", "program", anchors=["cut"], color=[90, 70, 255], size=56)
fx("bigtext", "program", text="LIQUID *EVERYWHERE*\n*SOLID* IN ONE SPOT", x=1290, y=330, size=72, max_w=900)
fx("endcard", "which", text="WHICH STEP SURPRISED YOU *THE MOST?*", size=78, max_w=1300, y=470)
fx("endcard", "cta", text="SUBSCRIBE TO *BODYSCOPE*", size=84, max_w=1300, y=470,
   credit="3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0")

# ---------------------------------------------------------------- numbers (checked by verify.py)
CALC = [
    {"id": "platelets_per_second", "what": "10^11 platelets a day (Yun 2016) spread over 86,400 seconds",
     "expr": "1e11 / 86400", "between": [1.0e6, 1.2e6]},
    {"id": "per_mm3_low", "what": "150 x 10^9 per litre -> per cubic millimetre (1 mm^3 = 1 microlitre = 1e-6 L)",
     "expr": "150e9 * 1e-6", "equals": 150000.0},
    {"id": "per_mm3_high", "what": "400 x 10^9 per litre -> per cubic millimetre",
     "expr": "400e9 * 1e-6", "equals": 400000.0},
    {"id": "share_at_clot", "what": ">95% of thrombin made after clotting (Mann 2003) -> <5% made before",
     "expr": "100 - 95", "equals": 5},
    {"id": "fibrinogen_g_per_l_low", "what": "2 mg/mL fibrinogen in plasma -> g per liter of plasma (x1000 mL/L, /1000 mg/g)",
     "expr": "2 * 1000 / 1000", "equals": 2.0},
    {"id": "fibrinogen_g_per_l_high", "what": "4 mg/mL fibrinogen in plasma -> g per liter of plasma",
     "expr": "4 * 1000 / 1000", "equals": 4.0},
    {"id": "hundred_billion", "what": "10^11 written out", "expr": "10 ** 11", "equals": 100000000000},
]

# ---------------------------------------------------------------- facts (quotes opened by us; see research.md)
D = "https://doi.org/"
FACTS = [
    {"claim": "Immediately after injury, damaged vessels contract and a clot forms.",
     "source": "Wilkinson & Hardman, Open Biol 2020 (PMC7536089)", "url": D + "10.1098/rsob.200223",
     "quote": "Immediately after injury, damaged blood vessels rapid contract and a blood clot forms preventing exsanguination from vascular damage"},
    {"claim": "Platelets are anucleate fragments shed by bone-marrow megakaryocytes; about 10^11 are made daily; normal level 150-400 x 10^9/L.",
     "source": "Yun et al., Biomed Res Int 2016 (PMC4925965)", "url": D + "10.1155/2016/9060143",
     "quote": "Platelets are generated from the nucleated precursor cells known as megakaryocytes in the bone marrow and enter the bloodstream without nuclei. ... A steady supply is secured by a continuous production and clearance of 10^11 platelets daily to maintain 150–400 × 10^9/L of blood level"},
    {"claim": "Platelets normally circulate inactive and non-adhesive.",
     "source": "Yun et al., Biomed Res Int 2016", "url": D + "10.1155/2016/9060143",
     "quote": "Platelets normally circulate through the vasculature in an inactive, nonadhesive state."},
    {"claim": "Under high shear, VWF bridges exposed collagen and platelets; collagen activates platelets, which change shape, release ADP/TxA2 that activate more platelets; fibrinogen on GP IIb/IIIa cross-links platelets.",
     "source": "Yun et al., Biomed Res Int 2016", "url": D + "10.1155/2016/9060143",
     "quote": "Under the conditions of high shear, von Willebrand factor (vWF) forms a bridge between exposed collagen and the platelet glycoprotein (GP) Ib-IX-V receptor complex ... Activated during this process, platelets change shape and release the contents of their granules. ... Bound fibrinogen or vWF to GP IIb/IIIa cross-links platelets"},
    {"claim": "In a microfluidic (lab) device, VWF switches from a globule to a stretched form above a critical shear rate; this makes a sticky grid for platelets.",
     "source": "Schneider et al., PNAS 2007 (PMC1876544)", "url": D + "10.1073/pnas.0608422104",
     "quote": "we find that VWF displays a reversible globule-stretch transition at a critical shear rate ... a \"sticky\" grid necessary for blood platelet adhesion under high shear flow"},
    {"claim": "Factor XII is crucial for fibrin formation in vitro, but its deficiency is not associated with excessive bleeding.",
     "source": "Renne et al., Blood 2012 (PMC3507141)", "url": D + "10.1182/blood-2012-07-292094",
     "quote": "FXIIa is of crucial importance for fibrin formation in vitro, but deficiency in the protease is not associated with excessive bleeding."},
    {"claim": "Tissue factor sits in the vessel adventitia, sequestered from blood: a hemostatic envelope.",
     "source": "Drake, Morrissey & Edgington, Am J Pathol 1989 (PMC1879887)", "url": "https://pubmed.ncbi.nlm.nih.gov/2719077/",
     "quote": "It was anatomically sequestered from blood ... TF was present in vascular adventitia ... the normal distribution of TF represents a hemostatic \"envelope\" ready to activate coagulation when vascular integrity is disrupted."},
    {"claim": "Coagulation runs in three overlapping stages on cells: initiation on tissue-factor cells, amplification (platelets + cofactors), propagation (large thrombin generation on platelets).",
     "source": "Hoffman & Monroe, Thromb Haemost 2001", "url": "https://pubmed.ncbi.nlm.nih.gov/11434702/",
     "quote": "We propose that coagulation occurs not as a \"cascade\", but in three overlapping stages: 1) initiation, which occurs on a tissue factor bearing cell; 2) amplification, in which platelets and cofactors are activated to set the stage for large scale thrombin generation; and 3) propagation, in which large amounts of thrombin are generated on the platelet surface."},
    {"claim": "Initiation makes small amounts of FXa, FIXa and thrombin (tissue factor sets off the first thrombin); the activated cofactors then form two linked complexes, the intrinsic FX activator (FVIIIa-FIXa, makes FXa) and prothrombinase (FVa-FXa, makes thrombin), which together generate the bulk of thrombin.",
     "source": "Mann, Brummel & Butenas, J Thromb Haemost 2003; Dahlback & Villoutreix, FEBS Lett 2005",
     "url": D + "10.1046/j.1538-7836.2003.00298.x",
     "quote": "During an initiation phase, small amounts of factor (F)Xa, FIXa and thrombin are generated. The latter activates the procofactors FV and FVIII to the activated cofactors which together with their companion serine proteases form the intrinsic FX activator (FVIIIa-FIXa) and prothrombinase (FVa-FXa) which generate the bulk of FXa and thrombin during a propagation phase. [Dahlback 2005: factors VIIIa and Va, cofactors in the activation of factor X and prothrombin, respectively]"},
    {"claim": "Clotting happens at the start of propagation; >95% of thrombin is made after clotting; hemophilia A/B blood cannot build the intrinsic FXase and cannot support propagation.",
     "source": "Mann, Brummel & Butenas, J Thromb Haemost 2003", "url": D + "10.1046/j.1538-7836.2003.00298.x",
     "quote": "The clotting process (fibrin formation) occurs at the inception of the propagation phase when only 5-10 nM thrombin has been produced. Consequently, the vast majority (greater than 95%) of thrombin is produced after clotting ... The blood of individuals with either hemophilia A or hemophilia B has no ability to generate the intrinsic FXase"},
    {"claim": "Hemophilia severity correlates with how much factor VIII or IX remains, and thrombin generation is severely impaired; with Mann 2003 (no intrinsic FXase, no propagation) this gives 'the big wave is weak or never comes'.",
     "source": "Riedl, Ay & Pabinger, Thromb Res 2017", "url": D + "10.1016/j.thromres.2017.05.013",
     "quote": "Hemophilia A and B are inherited bleeding disorders due to deficiencies of the clotting factors VIII and IX, respectively. The severity of the disease correlates with remaining factor levels ... While thrombin generation is severely impaired in persons with hemophilia"},
    {"claim": "Fibrinogen is normally present in blood PLASMA at about 1.5-4 g/L (about 3 g/L typical); said as about two to four grams per liter of plasma.",
     "source": "Weisel & Litvinov, Subcell Biochem 2017 (PMC5536120); Chapin & Hajjar, Blood Rev 2015",
     "url": D + "10.1007/978-3-319-49674-0_13",
     "quote": "It is a 340-kDa glycoprotein, normally present in human blood plasma at a concentration of about 1.5–4 g/L ... in normal human plasma with a fibrinogen concentration of about 3 g/L [Chapin & Hajjar 2015 give 2–4 mg/mL]"},
    {"claim": "Fibrinogen is thrombin's major target; higher thrombin makes more stable clots; FXIIIa (activated by thrombin) cross-links fibrin; cells become incorporated.",
     "source": "Chapin & Hajjar, Blood Rev 2015 (PMC4314363)", "url": D + "10.1016/j.blre.2014.09.003",
     "quote": "Thrombin's major molecular target is fibrinogen ... higher thrombin concentrations generate more stable clots ... circulating red blood cells, white blood cells, and platelets become incorporated into its structure. In addition, fibrin becomes cross-linked through the action of factor XIIIa, which is also activated by thrombin"},
    {"claim": "Fibrin fibers branch into a three-dimensional network; some basic aspects of clotting and fibrinolysis remain unknown.",
     "source": "Weisel & Litvinov, Subcell Biochem 2017 (PMC5536120)", "url": D + "10.1007/978-3-319-49674-0_13",
     "quote": "which aggregate laterally to make fibers, which then branch to yield a three-dimensional network ... much about the molecular mechanisms of the biological functions of fibrin(ogen) remains unknown, including some basic aspects of clotting, fibrinolysis"},
    {"claim": "In living mice, hemostatic plugs have a core of fully activated platelets (with thrombin and fibrin) under an unstable shell of less-activated platelets.",
     "source": "Stalker et al., Blood 2013 (PMC3591806)", "url": D + "10.1182/blood-2012-09-457739",
     "quote": "a core of fully activated platelets was overlaid with an unstable shell of less-activated platelets ... Thrombin activity and fibrin formation were found primarily in the innermost core."},
    {"claim": "Once a clot has formed, coagulation is switched off: prostacyclin inhibits platelet aggregation and antithrombin inhibits thrombin.",
     "source": "Wilkinson & Hardman, Open Biol 2020", "url": D + "10.1098/rsob.200223",
     "quote": "Once a sufficient clot has formed, the coagulation process is switched off, preventing excessive thrombosis. Here, platelet aggregation is inhibited by prostacylin, thrombin inhibited by antithrombin III"},
    {"claim": "Thrombomodulin-bound thrombin cannot cleave fibrinogen or activate platelets; it produces activated protein C, which inactivates Va and VIIIa.",
     "source": "Chapin & Hajjar, Blood Rev 2015; Dahlback & Villoutreix, FEBS Lett 2005", "url": D + "10.1016/j.blre.2014.09.003",
     "quote": "Unlike free thrombin, TM-bound thrombin is unable to cleave fibrinogen, activate platelets ... Instead, TM-bound thrombin acquires an anticoagulant role ... by producing activated protein C, which can inactivate procoagulant cofactors Va and VIIIa"},
    {"claim": "Contracted clots (lab) compress red cells into polyhedra and form an impermeable barrier; platelets and fibrin generate the force.",
     "source": "Cines et al., Blood 2014 (PMC3945867)", "url": D + "10.1182/blood-2013-08-523860",
     "quote": "a close-packed, tessellated array of compressed polyhedral erythrocytes within ... contracted clots form an impermeable barrier important for hemostasis and wound healing"},
    {"claim": "tPA is released by endothelial cells; fibrin-bound tPA is ~500-fold more efficient (a lab kinetics comparison with tPA in solution: tagged LAB on screen); fibrin facilitates its own destruction.",
     "source": "Chapin & Hajjar, Blood Rev 2015", "url": D + "10.1016/j.blre.2014.09.003",
     "quote": "Whereas tPA is synthesized and released by endothelial cells ... Fibrin-bound tPA, for example, shows an approximately 500-fold increase in catalytic efficiency of plasminogen activation compared to tPA in the fluid phase ... they facilitate their own destruction"},
    {"claim": "Platelet growth factors stimulate skin cells; keratinocytes activate from 12 h and migrate; stopping mechanism undetermined; remodelling lasts years; scars reach only up to 80% strength.",
     "source": "Wilkinson & Hardman, Open Biol 2020", "url": D + "10.1098/rsob.200223",
     "quote": "the platelet secretome also contains growth factors that stimulate resident skin cells ... As early as 12 h post-injury, keratinocytes are activated ... migration terminates (via an undetermined mechanism) ... ending several years later ... wound scar tissue confers only up to 80% of pre-wounding strength post-injury"},
]

SOURCES = [
    "Hoffman M & Monroe DM, A cell-based model of hemostasis, Thromb Haemost 2001, https://pubmed.ncbi.nlm.nih.gov/11434702/",
    "Mann KG, Brummel K & Butenas S, What is all that thrombin for?, J Thromb Haemost 2003, https://doi.org/10.1046/j.1538-7836.2003.00298.x",
    "Riedl J, Ay C & Pabinger I, Platelets and hemophilia: A review of the literature, Thromb Res 2017, https://doi.org/10.1016/j.thromres.2017.05.013",
    "Yun SH et al., Platelet Activation: The Mechanisms and Potential Biomarkers, Biomed Res Int 2016, https://doi.org/10.1155/2016/9060143",
    "Schneider SW et al., Shear-induced unfolding triggers adhesion of von Willebrand factor fibers, PNAS 2007, https://doi.org/10.1073/pnas.0608422104",
    "Renné T et al., In vivo roles of factor XII, Blood 2012, https://doi.org/10.1182/blood-2012-07-292094",
    "Drake TA, Morrissey JH & Edgington TS, Selective cellular expression of tissue factor in human tissues, Am J Pathol 1989, https://pubmed.ncbi.nlm.nih.gov/2719077/",
    "Chapin JC & Hajjar KA, Fibrinolysis and the control of blood coagulation, Blood Rev 2015, https://doi.org/10.1016/j.blre.2014.09.003",
    "Weisel JW & Litvinov RI, Fibrin Formation, Structure and Properties, Subcell Biochem 2017, https://doi.org/10.1007/978-3-319-49674-0_13",
    "Stalker TJ et al., Hierarchical organization in the hemostatic response, Blood 2013, https://doi.org/10.1182/blood-2012-09-457739",
    "Dahlbäck B & Villoutreix BO, The anticoagulant protein C pathway, FEBS Lett 2005, https://doi.org/10.1016/j.febslet.2005.03.001",
    "Cines DB et al., Clot contraction: compression of erythrocytes into tightly packed polyhedra, Blood 2014, https://doi.org/10.1182/blood-2013-08-523860",
    "Wilkinson HN & Hardman MJ, Wound healing: cellular mechanisms and pathological outcomes, Open Biol 2020, https://doi.org/10.1098/rsob.200223",
]

# YouTube needs every chapter >= 10 s: Step 1 is one 6 s sentence, so it shares a chapter with Step 2
CHAPTERS = [("hook", "Liquid here, solid there"), ("squeeze", "Steps 1-2: The squeeze and the platelet plug"),
            ("cascade", "Step 3: The thrombin burst"), ("fgn", "Step 4: The fibrin net"), ("why", "Step 5: The brakes"),
            ("contract", "Step 6: Shrink and clean up"), ("scaffold", "Step 7: Healing"),
            ("unknown", "What we still don't know")]

HASHTAGS = ["#humanbody", "#anatomy", "#bloodclotting", "#science", "#3danimation", "#bodyscope"]


def chapter_lines():
    tj = EP / "build" / "timings.json"
    if not tj.exists():
        starts = [0] * len(S)
    else:
        starts = [x["start"] for x in json.loads(tj.read_text())["sentences"]]
    out = []
    for key, name in CHAPTERS:
        t = 0 if key == "hook" else int(starts[K[key]])
        out.append(f"{t // 60}:{t % 60:02d} {name}")
    return "\n".join(out)


DESC = """Cut your finger and the blood in that cut becomes a solid plug, while the blood flowing right past it stays liquid. Here is how your body does both at once, step by step, on real 3D anatomy plus labeled illustrations.

Platelets are fragments shed by megakaryocytes in your bone marrow, with no nucleus; your body makes about 100 billion a day. A cut exposes collagen, von Willebrand factor makes the first catch in fast-flowing blood, and switched-on platelets recruit more and link up through fibrinogen. The real trigger for the rest sits outside the blood: tissue factor in the outer wall of your vessels, a "hemostatic envelope". It starts a trace of thrombin, which switches on platelets and helper factors V and VIII, and then a thrombin burst on the platelet surface. In lab measurements the clot forms when less than 5% of the thrombin has been made. Thrombin turns fibrinogen into a fibrin net that factor XIII cross-links. Brakes such as antithrombin, prostacyclin and protein C keep it local, the clot contracts, tPA on the fibrin takes it apart, and the skin rebuilds underneath.

Some numbers come from lab studies (the thrombin timing, von Willebrand stretching, clot contraction, the tPA boost on fibrin) or mice (the core and shell of a plug), and the video says so where they appear.

{chapters}

Which step surprised you the most? Tell us in the comments. 👇

{tags}

The 3D anatomy is from the Z-Anatomy atlas. Platelets, proteins, fibers and cells are drawn illustrations, marked on screen, and are not to scale.

Sources:
{sources}

3D models: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), based on BodyParts3D, The Database Center for Life Science (CC BY-SA 2.1 Japan). This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""

TIKTOK = ("Cut your finger and the blood in the cut turns solid, while the blood right next to it stays liquid 🩸 "
          "Platelets, a thrombin burst, a fibrin net, and brakes that keep it all in one spot. "
          "Which step surprised you the most? 👇\n"
          "▶ More inside-the-body science on YouTube: search \"BodyScope\" 🫀\n"
          "#anatomy #humanbody #bloodclotting #sciencetok #learnontiktok #bodyscope\n"
          "3D models: Z-Anatomy / BodyParts3D (CC BY-SA). Cells and proteins are illustrations. Sources in the YouTube description. "
          "Not medical advice.")

USING_VIDIQ = ("vidIQ balance 0 credits (free plan, renews 2026-12-22), so no paid vidIQ lookups ran. Metricool brand 8613814 "
               "(read-only analytics): the knuckle-cracking Short had 1,147 views, 24 s average view duration on a 70.8 s video "
               "(~34%), 21 likes, 0 comments/shares; the flu Short had no data yet. Web check: most clotting explainers teach "
               "the textbook cascade in order. Angle: the two-opposite-jobs puzzle (solid here, liquid everywhere else), the "
               "cell-based model, and the <5% thrombin paradox teased in the hook and paid off in Step 3.")

spec = {
    "slug": "2026-12-09-blood-clotting",
    "series": "One-off",
    "format": "long",
    "topic": "How your blood clots after you get cut",
    "using_vidiq": USING_VIDIQ,
    "sentences": S,
    "shots": json.loads((EP / "shots.json").read_text()),
    "fx": FX,
    "calc": CALC,
    "voice_lex": VOICE_LEX,
    "facts": FACTS,
    "thumbnail": {"shot": "hand", "zoom": 1.45, "center": [0.3, 0.42], "mark": "cut",
                  "inset": {"kind": "fibrin", "p": 3.0, "x": 1330, "y": 430, "r": 300, "t": 2.0},
                  "text": "LIQUID TO *SOLID*", "text_y": 900, "size": 150, "tag": "ILLUSTRATION"},
    "metadata": {
        "youtube_title": "How Your Blood Clots After a Cut 🩸 And Why It Doesn't Clot Everywhere Else",
        "description": DESC.format(chapters=chapter_lines(), tags=" ".join(HASHTAGS),
                                   sources="\n".join("• " + s for s in SOURCES)),
        "hashtags": HASHTAGS,
        "youtube_tags": ["how blood clots", "blood clotting explained", "coagulation cascade", "platelets",
                         "thrombin", "fibrin", "what happens when you get cut", "wound healing", "hemostasis",
                         "human body", "3d anatomy", "bodyscope"],
        "pinned_comment": "Which step surprised you most: the platelet plug, the thrombin burst, or the off switch? 👇",
        "tiktok_caption": TIKTOK,
    },
}

(EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
n = sum(len(x["say"].split()) for x in S)
print(f"spec.json: {len(S)} sentences, {n} words, {len(FX)} fx, clot_x={XC}")
