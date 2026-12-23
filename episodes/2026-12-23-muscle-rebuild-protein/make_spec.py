"""Builds spec.json for the 2026-12-23 long-form episode (what happens inside a muscle after a workout, hour by
hour, and where the protein goes).

Run from the repo root:
    python3 episodes/2026-12-23-muscle-rebuild-protein/make_spec.py            writes spec.json
    python3 episodes/2026-12-23-muscle-rebuild-protein/make_spec.py --layout   + prints the layout and dwell checks

Shots come from shots.json (the rendered Z-Anatomy plates). Everything else is written here so the sentence
indices used by fx spans cannot drift. Label / bar times are read from build/word_times.tsv (written by
pipeline/narration_qc.py), so run voice.py + audio.py + narration_qc.py once, then this file again.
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


# ---------------------------------------------------------------- script (46 sentences)
# hook
say("h1", "Right now, your muscles are taking themselves apart and rebuilding.", "body",
    "Right now, | your muscles are | *taking themselves apart* | and *rebuilding.*", "hook")
say("h2", "In one study of eight young men, about one and a half percent of the contractile protein in a resting "
          "thigh muscle was newly built every single day.", "body",
    "In one study | of 8 young men, | about *1.5%* | of the contractile protein | in a resting thigh muscle | "
    "was *newly built* | every single day.", "reveal")
say("h3", "A workout does not build muscle on the spot: it tips that balance for the next day or two.", "body",
    "A workout | does *not* build muscle | on the spot: | it *tips that balance* | for the next day or two.")
say("h4", "Let's follow one workout hour by hour, and see why tiny tears and the famous protein limit are both "
          "shakier than they sound.", "body",
    "Let's follow one workout | *hour by hour,* | and see why *tiny tears* | and the famous *protein limit* | "
    "are both shakier | than they sound.", None, cam(1.05, 1.1, [0.5, 0.5]))
# hour 0: the workout
say("d1", "Take the big muscle on the front of your thigh, which several of these studies sampled.", "thigh",
    "Take the big muscle | on the *front of your thigh,* | which several | of these studies sampled.", None,
    cam(1.22, 1.3, [0.36, 0.55], [0.37, 0.56]))
say("d2", "Its fibers are packed with repeating units called sarcomeres, where filaments of actin and myosin "
          "produce the pull.", "thigh",
    "Its fibers are packed | with repeating units | called *sarcomeres,* | where filaments of | "
    "*actin* and *myosin* | produce the pull.", None, cam(1.0, 1.05, [0.5, 0.5]))
say("d3", "During the exercise itself, protein building in muscle does not speed up: it appears to slow down.", "thigh",
    "During the exercise itself, | protein building in muscle | does *not* speed up: | it appears to *slow down.*")
say("d4", "What the muscle registers is tension, widely seen as the main trigger for growth, though its sensor is "
          "still not pinned down.", "thigh",
    "What the muscle registers | is *tension,* | widely seen as | the main trigger for growth, | "
    "though its sensor | is still *not pinned down.*")
# hours 1-3: the switch
say("f1", "After the last rep, a signaling hub inside the fibers, called mTOR complex one, switches on.", "thigh",
    "After the last rep, | a signaling hub | inside the fibers, | called *mTOR complex 1,* | *switches on.*")
say("f2", "When volunteers took a drug that blocks it before exercising, the early rise in protein building did "
          "not happen.", "thigh",
    "When volunteers took a drug | that *blocks* it | before exercising, | the early rise | "
    "in protein building | did *not* happen.")
say("f3", "That building is done by ribosomes: molecular machines that join amino acids into new protein.", "thigh",
    "That building is done | by *ribosomes:* | molecular machines | that join amino acids | into *new protein.*")
say("f4", "In eight untrained volunteers, muscle protein building was up one hundred twelve percent three hours "
          "after a workout, sixty-five percent after a day, and still thirty-four percent after two days.", "body",
    "In 8 untrained volunteers, | muscle protein building | was up *112%* | 3 hours after a workout, | "
    "*65%* after a day, | and still *34%* | after two days.")
say("f5", "But breakdown rose too, and because they had not eaten, the muscle was still losing more protein than "
          "it made.", "body",
    "But *breakdown* rose too, | and because they | had not eaten, | the muscle was still | "
    "*losing more protein* | than it made.")
# the meal
say("m1", "This is where food comes in.", "journey", "This is where | *food* comes in.")
say("m2", "Protein is broken down in your stomach and small intestine, and its amino acids are absorbed.", "journey",
    "Protein is broken down | in your *stomach* | and *small intestine,* | and its amino acids | are *absorbed.*")
say("m3", "In a tracer study of twelve young men at rest, the gut and liver kept about forty-five percent of the "
          "amino acids from a twenty-gram protein drink.", "journey",
    "In a tracer study | of 12 young men at rest, | the *gut and liver* | kept about *45%* | "
    "of the amino acids | from a 20-gram protein drink.")
say("m4", "The rest reached the bloodstream, and after five hours, an estimated eleven percent of the drink had "
          "been built into muscle protein.", "journey",
    "The rest reached | the *bloodstream,* | and after 5 hours, | an estimated *11%* | of the drink | "
    "had been built | into *muscle protein.*")
say("m5", "In the muscle, amino acids do two jobs: they are the raw material, and one of them, leucine, is also a "
          "signal that helps switch mTOR on.", "thigh",
    "In the muscle, | amino acids do *two jobs:* | they are the *raw material,* | and one of them, *leucine,* | "
    "is also a *signal* | that helps switch mTOR on.")
say("m6", "Exercise makes that response bigger: in six men given amino acids by drip, protein building rose about "
          "one hundred forty percent at rest, and about two hundred ninety percent after exercise.", "thigh",
    "Exercise makes | that response *bigger:* | in 6 men given | amino acids by drip, | protein building rose | "
    "about *140%* at rest, | and about *290%* | after exercise.")
say("m7", "Only with amino acids available does the balance tip from losing to gaining.", "thigh",
    "Only with amino acids available | does the balance tip | from *losing* to *gaining.*")
# a day later
say("n1", "And the effect lasts: in fifteen young men, a muscle trained to failure still responded more strongly "
          "to protein a full day later.", "body",
    "And the effect *lasts:* | in 15 young men, | a muscle trained to failure | still responded | "
    "*more strongly* to protein | a full day later.")
# myth check
say("t1", "You have probably heard that muscles grow by repairing tiny tears.", "body",
    "You have probably heard | that muscles grow | by repairing *tiny tears.*", None, cam(1.08, 1.14, [0.5, 0.46]))
say("t2", "Unfamiliar exercise can damage muscle, most of all when it is lengthened under load.", "thigh",
    "Unfamiliar exercise | can *damage* muscle, | most of all | when it is *lengthened* | under load.")
say("t3", "But in ten young men followed for ten weeks, that damage was highest at the start and minimal by week "
          "ten, and protein building tracked growth only once it had eased.", "thigh",
    "But in 10 young men | followed for 10 weeks, | that damage was *highest* | at the start | "
    "and *minimal* by week 10, | and protein building | tracked growth | only once it had eased.")
say("t4", "Repair also involves satellite cells, which can fuse with muscle fibers and add new nuclei.", "thigh",
    "Repair also involves | *satellite cells,* | which can fuse | with muscle fibers | and add *new nuclei.*")
say("t5", "So repair is real, but damage is probably not what drives growth, and whether it adds anything is still "
          "debated.", "body",
    "So repair is *real,* | but damage is *probably not* | what drives growth, | and whether it adds anything | "
    "is *still debated.*")
# the debate: protein per meal
say("p1", "How much protein can a muscle use from one meal?", "journey",
    "How much protein | can a muscle use | from *one meal?*", "question", None, 0.75)
say("p2", "In two thousand nine, six young men drank up to forty grams of egg protein after leg exercise, and over "
          "four hours, muscle protein building topped out at twenty.", "journey",
    "In 2009, | 6 young men drank | up to 40 grams | of egg protein | after leg exercise, | and over 4 hours, | "
    "muscle protein building | *topped out at 20.*")
say("p3", "That became a famous ceiling: twenty to twenty-five grams, with anything more assumed to be burned.",
    "journey", "That became | a famous *ceiling:* | *20 to 25 grams,* | with anything more | assumed to be *burned.*")
say("p4", "In twenty twenty-three, thirty-six young men got no protein, twenty-five grams, or a hundred grams of "
          "milk protein after a full-body workout, and were tracked for twelve hours.", "journey",
    "In 2023, | 36 young men got | no protein, 25 grams, | or 100 grams | of milk protein | "
    "after a full-body workout, | and were tracked | for 12 hours.")
say("p5", "The hundred-gram drink took longer to digest, and muscle protein building stayed higher than with "
          "twenty-five grams for the whole twelve hours.", "journey",
    "The 100-gram drink | took *longer to digest,* | and muscle protein building | stayed *higher* | "
    "than with 25 grams | for the whole 12 hours.")
say("p6", "But it was one session in healthy young men, and its authors say they do not know whether it carries "
          "over to other groups.", "journey",
    "But it was *one session* | in healthy young men, | and its authors say | they *do not know* | "
    "whether it carries over | to other groups.")
say("p7", "One more surprise: most of the amino acids built into new muscle protein came not from the drink, but "
          "from the body's own recycled protein.", "journey",
    "One more surprise: | most of the amino acids | built into new muscle protein | came *not from the drink,* | "
    "but from the body's own | *recycled protein.*")
# months later
say("o1", "Over months, pooled trials, including a twenty twenty-five analysis, found the timing of protein around "
          "training made no important difference to lean mass.", "body",
    "Over months, | pooled trials, | including a 2025 analysis, | found the *timing* of protein | "
    "around training | made *no important difference* | to lean mass.")
say("o2", "Across forty-nine trials with one thousand eight hundred sixty-three people, extra protein added about "
          "three hundred grams of lean mass on top of training.", "body",
    "Across 49 trials | with 1,863 people, | extra protein added | about *300 grams* | of lean mass | "
    "on top of training.")
say("o3", "That gain leveled off at a total of about one point six grams of protein per kilogram of body weight a "
          "day.", "body",
    "That gain *leveled off* | at a total of about | *1.6 grams* of protein | per kilogram of body weight | a day.")
say("o4", "A twenty twenty-six review puts it this way: resistance exercise is the primary driver, with protein "
          "playing a minor supporting role.", "body",
    "A 2026 review | puts it this way: | resistance exercise | is the *primary driver,* | with protein playing | "
    "a *minor supporting role.*")
say("o5", "And people differ: after the same twelve weeks of arm training, the biceps of five hundred eighty-five "
          "people changed in size by anything from minus two to plus fifty-nine percent.", "body",
    "And people *differ:* | after the same 12 weeks | of arm training, | the biceps of 585 people | "
    "changed in size | by anything from | *minus 2* | to *plus 59 percent.*")
# what we still don't know
say("u1", "What is still unknown?", "thigh", "What is still *unknown?*", "question")
say("u3", "Early spikes in protein building have not predicted how much muscle people eventually gain.", "thigh",
    "*Early spikes* | in protein building | have *not predicted* | how much muscle | people eventually gain.")
say("u4", "And a twenty eighteen review of this field put it bluntly: we are far from understanding exactly how "
          "muscle growth develops.", "thigh",
    "And a 2018 review | of this field | put it bluntly: | we are *far from understanding* | exactly how | "
    "muscle growth develops.")
say("u5", "So the workout is the signal, the building runs for a day or two, and protein from your plate adds raw "
          "material and helps tip the balance.", "body",
    "So the workout | is *the signal,* | the building runs | for *a day or two,* | and protein from your plate | "
    "adds *raw material* | and helps tip the balance.")
say("u6", "Which had you heard before: tiny tears, or the protein limit?", "body", " ", "question")
say("u7", "Tell us in the comments, and subscribe to BodyScope for more.", "body", " ")

# caption tokens of this episode -> the spoken words (pipeline/narration_qc.py CAP_MAP + spec.json "cap_map")
CAP = {
    "8": "eight", "6": "six", "3": "three", "5": "five", "15": "fifteen", "36": "thirty-six", "40": "forty",
    "20": "twenty", "25": "twenty-five", "49": "forty-nine", "59": "fifty-nine", "300": "three hundred",
    "585": "five hundred eighty-five", "1,863": "one thousand eight hundred sixty-three",
    "1.5%": "one and a half percent", "112%": "one hundred twelve percent", "65%": "sixty-five percent",
    "34%": "thirty-four percent", "45%": "forty-five percent", "11%": "eleven percent",
    "140%": "one hundred forty percent", "290%": "two hundred ninety percent", "1.6": "one point six",
    "20-gram": "twenty-gram", "100-gram": "hundred-gram", "2009": "two thousand nine",
    "2023": "twenty twenty-three", "2026": "twenty twenty-six", "2018": "twenty eighteen",
}

# ---------------------------------------------------------------- pronunciation (Kokoro / espeak respellings)
# Checked in build/phonemes.txt: "tears" alone is read "teers" (crying), "mTOR" is not read as a word,
# "ribosomes" came out RIB-o-somes and "nuclei" NEW-klee-ee. Each respelling is ONE token, so the word count
# (and with it the caption timing) stays the same.
VOICE_LEX = {"tears": "tares", "mTOR": "em-tor", "ribosomes": "rybosomes", "nuclei": "nucleye"}
for _x in S:
    _x["text"] = _x["say"]                       # what is said, in normal spelling (captions, research.md)
    for _w, _r in VOICE_LEX.items():
        _x["say"] = re.sub(r"\b" + re.escape(_w) + r"\b", _r, _x["say"])

# ---------------------------------------------------------------- word times (for labels that land on a word)
WT, DUR, STALE = {}, {}, []
_wt, _tj = EP / "build" / "word_times.tsv", EP / "build" / "timings.json"
if _wt.exists() and _tj.exists():
    _ts = json.loads(_tj.read_text())["sentences"]
    if len(_ts) == len(S):
        for _l in _wt.read_text().strip().split("\n")[1:]:
            _i, _w, _a, _b = _l.split("\t")
            WT.setdefault(int(_i), []).append((_w, float(_a), float(_b)))
        for _i, _t in enumerate(_ts):
            DUR[_i] = _t["end"] - _t["start"]
            if [w for w, _, _ in WT.get(_i, [])] != S[_i]["say"].split():
                STALE.append(_i)
                WT.pop(_i, None)
            else:
                WT[_i] = [(w, a - _t["start"], b - _t["start"]) for w, a, b in WT[_i]]


def at(key, word, nth=1, lead=0.12, keep=3.4, default=None):
    """Seconds from the start of sentence `key` to the nth spoken `word` (estimate, pipeline/align.py), minus a
    small lead. keep = the item must stay up at least this long before the sentence ends (None = no limit)."""
    i = K[key]
    if i not in WT:
        return 0.6 if default is None else default
    hits = [a for w, a, _ in WT[i] if re.sub(r"[^a-z'-]", "", w.lower()) == word.lower()]
    assert len(hits) >= nth, (key, word, [w for w, _, _ in WT[i]])
    t = max(0.0, hits[nth - 1] - lead)
    if keep is not None:
        t = max(0.0, min(t, DUR[i] - keep))
    return round(t, 2)


# ---------------------------------------------------------------- fx
FX = []
GREEN, RED, AMBER, GREY, CYAN = [120, 255, 170], [255, 110, 110], [255, 200, 70], [150, 160, 180], [120, 225, 255]


def fx(typ, a, b=None, **kw):
    d = {"type": typ, "span": [K[a], K[b or a]]}
    d.update({k: v for k, v in kw.items() if v is not None})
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


def big(key, text, y, size=60, end=None, x=1340, max_w=900, **kw):
    fx("bigtext", key, end, text=text, x=x, y=y, size=size, max_w=max_w, **kw)


def src(key, text, end=None, **kw):
    """The source strip: always in the same place, under the panel area."""
    fx("bigtext", key, end, text=text, x=1340, y=862, size=26, max_w=950, **kw)


# balance panels: the state line sits left of centre so that it ends before the ILLUSTRATION tag
STATE = dict(state_x=0.40, state_w=0.70)

# ---- hook (body)
fx("pulse", "h1", strength=0.7, dim=0.42)
fx("title", "h1", text="INSIDE YOUR MUSCLES\n*AFTER A WORKOUT*", size=76, x=1345, y=330, max_w=1150, fade_in=0)
panel("h2", "balance", "A RESTING THIGH MUSCLE", chain="in", build=1.0, brk=1.0, tilt=0.0,
      state="*~1.5%* NEWLY BUILT EVERY DAY", state_at=at("h2", "about", keep=None), state_size=30, **STATE)
src("h2", "WILKINSON 2014 · 8 YOUNG MEN · NON-EXERCISED LEG")
panel("h3", "balance", "AFTER A WORKOUT", chain="out", build=1.5, brk=1.2, tilt_from=0.0, tilt=0.5,
      tilt_at=at("h3", "tips", keep=None), state="TOWARD *BUILDING* FOR 24-48 H",
      state_at=at("h3", "for"), state_size=30, **STATE)
src("h3", "TIME COURSE: PHILLIPS 1997 · SCHEMATIC DRAWING")
fx("pulse", "h4", strength=0.6, dim=0.4)
big("h4", "ONE WORKOUT,\n*HOUR BY HOUR*", y=330, size=84)
big("h4", "*TINY TEARS?*", y=570, size=60, t0=at("h4", "tiny"))
big("h4", "A *PROTEIN LIMIT?*", y=710, size=60, t0=at("h4", "protein"))

# ---- hour 0: the workout (thigh)
chapter("d1", "HOUR 0 · THE WORKOUT", "d4")
fx("pulse", "d1", strength=0.7, dim=0.4)
fx("label", "d1", anchor="rf", text="*QUADRICEPS*\n(FRONT OF THE THIGH)", dx=520, dy=-250, size=44, max_w=700)
fx("label", "d1", anchor="vl", text="VASTUS LATERALIS:\nSAMPLED IN *SEVERAL*\nOF THESE STUDIES", dx=560, dy=150,
   size=38, max_w=700, t0=0.5)
panel("d2", "sarcomere", "SARCOMERES: ACTIN + MYOSIN", chain="in", anchor="vl", mode="intact")
src("d2", "SWEENEY & HAMMERS 2018 (REVIEW) · DRAWN, NOT TO SCALE")
panel("d3", "squat", "DURING THE WORKOUT", chain="mid", ox=0.3, gauge="drop", drop_at=at("d3", "does", keep=None))
src("d3", "KUMAR 2009 (REVIEW) · LEVEL IS SCHEMATIC ONLY")
panel("d4", "squat", "TENSION ON THE MUSCLE", chain="out", ox=0.3, arrows=True,
      labels=[{"text": "*TENSION:* WIDELY SEEN AS\nTHE MAIN TRIGGER FOR GROWTH", "x": 712, "y": 230, "size": 24,
               "max_w": 500, "after": at("d4", "tension")},
              {"text": "ITS SENSOR:\n*NOT PINNED DOWN*", "x": 712, "y": 430, "size": 30, "max_w": 500,
               "after": at("d4", "though")}])
src("d4", "VAN EVERY 2025 · WACKERHAGE 2019 (REVIEWS)")

# ---- hours 1-3: the switch (thigh, then body)
chapter("f1", "HOURS 1-3 · THE SWITCH", "f3")
panel("f1", "mtor", "A SIGNALING HUB: mTORC1", chain="in", anchor="vl", inputs=["tension"], sensor_q=True,
      on=[0.0, 1.0], on_at=at("f1", "switches", keep=None),
      labels=[{"text": "INSIDE THE MUSCLE FIBER", "x": 490, "y": 110, "size": 28, "max_w": 700},
              {"text": "mTORC1 = *mTOR COMPLEX 1*", "x": 490, "y": 545, "size": 30, "max_w": 700,
               "after": at("f1", "called")}])
src("f1", "DRUMMOND 2009 · MEASURED IN HUMAN MUSCLE")
panel("f2", "mtor", "WITH A DRUG THAT BLOCKS IT", chain="mid", inputs=["tension"], sensor_q=True, on=[1.0, 1.0],
      block=True, block_at=at("f2", "drug", keep=None),
      labels=[{"text": "INSIDE THE MUSCLE FIBER", "x": 490, "y": 110, "size": 28, "max_w": 700},
              {"text": "EARLY RISE IN PROTEIN BUILDING\n(~40% AT 1-2 H): *BLOCKED*", "x": 490, "y": 528, "size": 28,
               "max_w": 760, "after": at("f2", "early")}])
src("f2", "DRUMMOND 2009 · HUMAN VOLUNTEERS · DRUG: RAPAMYCIN")
panel("f3", "ribosome", "RIBOSOMES BUILD NEW PROTEIN", chain="out")
src("f3", "FIGUEIREDO & McCARTHY 2019 (REVIEW) · NOT TO SCALE")
chapter("f4", "HOURS 3-48 · THE BUILD", "f5")
X4 = 0.3        # the f4 bars stay this long into f5, so that the last value (+34%) is readable for 3 s
panel("f4", "bars", "PROTEIN BUILDING VS REST", chain="in", max=125, top=0.07, bottom=0.87, label_size=28, t1=X4,
      bars=[{"label": "3 HOURS AFTER THE WORKOUT", "value": 112, "text": "+112%", "color": GREEN,
             "at": at("f4", "one", keep=None)},
            {"label": "24 HOURS AFTER", "value": 65, "text": "+65%", "color": GREEN,
             "at": at("f4", "sixty-five", keep=None)},
            {"label": "48 HOURS AFTER", "value": 34, "text": "+34%", "color": GREEN,
             "at": at("f4", "thirty-four", keep=3.1)}])
src("f4", "PHILLIPS 1997 · 8 UNTRAINED VOLUNTEERS · NOT FED", t1=X4, fade_out=0)
panel("f5", "balance", "SAME STUDY: THE NET RESULT", chain="out", build=1.6, brk=1.3, tilt_from=-0.8, tilt=-0.4, t0=X4,
      tilt_at=max(0.0, at("f5", "breakdown", keep=None) - X4), state="NOT FED: STILL A *NET LOSS*",
      state_at=at("f5", "the") - X4, state_size=30, **STATE)
src("f5", "PHILLIPS 1997 · SMALLER LOSS THAN AT REST", t0=X4, fade_in=0)

# ---- the meal (journey, then thigh)
chapter("m1", "THE MEAL · WHERE PROTEIN GOES", "m4")
fx("pulse", "m4", strength=0.55, dim=0.2, t0=at("m4", "an", keep=None))
fx("mover", "m1", "m2", path="eat", sprite="dot", halo=70, size=0.9, color=AMBER)
panel("m2", "digest", "PROTEIN → AMINO ACIDS", p=[0.0, 1.75])
fx("label", "m2", anchor="stomach", text="STOMACH", dx=-330, dy=-170, size=40, t0=at("m2", "stomach", keep=None))
fx("label", "m2", anchor="gut", text="SMALL INTESTINE", dx=-295, dy=110, size=40, t0=at("m2", "small", keep=None))
src("m2", "PINCKAERS 2021 (REVIEW) · DRAWN, NOT TO SCALE")
fx("stream", "m3", "m4", path="toliver", n=12, period=2.6, size=13, color=AMBER)
fx("spot", "m3", anchors=["gut", "liver"], color=AMBER, size=42, stagger=0.3, t0=at("m3", "gut", keep=None))
fx("label", "m3", "m4", anchor="liver", text="LIVER", dx=-330, dy=-70, size=40)
fx("label", "m3", "m4", anchor="gut", text="GUT", dx=-330, dy=90, size=40)
big("m3", "A *20 G* PROTEIN DRINK", y=230, size=54, end="m4")
big("m3", "*~45%* KEPT BY GUT + LIVER", y=390, size=56, end="m4", t0=at("m3", "kept", keep=None))
src("m3", "GROEN 2015 · 12 YOUNG MEN AT REST · OVER 5 HOURS", "m4")
fx("stream", "m4", path="toheart", n=10, period=2.2, size=13, color=AMBER, grow=0.3)
fx("stream", "m4", path="tolegL", n=16, period=3.0, size=13, color=AMBER, grow=0.5)
fx("stream", "m4", path="tolegR", n=16, period=3.0, size=13, color=AMBER, grow=0.5)
big("m4", "*~55%* REACHED THE BLOOD", y=550, size=56, t0=at("m4", "rest", keep=None))
big("m4", "*~11%* OF THE DRINK: BUILT INTO\nMUSCLE PROTEIN (ESTIMATE)", y=716, size=40, t0=at("m4", "an"))
chapter("m5", "THE MEAL · WHERE PROTEIN GOES", "m7")
T6 = at("m6", "in", keep=None)
panel("m5", "mtor", "AMINO ACIDS: TWO JOBS", chain="in", anchor="vl", inputs=["tension", "leucine"], t1=T6,
      on=[0.35, 1.0], on_at=at("m5", "leucine", keep=None) + 0.5,
      labels=[{"text": "1 · *RAW MATERIAL* FOR NEW PROTEIN", "x": 490, "y": 95, "size": 28, "max_w": 800,
               "after": at("m5", "they")},
              {"text": "2 · *LEUCINE* IS ALSO A SIGNAL", "x": 470, "y": 590, "size": 28, "max_w": 800,
               "after": at("m5", "leucine")}])
src("m5", "PINCKAERS 2021 · SENSOR: CELL STUDY, WOLFSON 2016", t1=T6, fade_out=0)
panel("m6", "bars", "RISE IN PROTEIN BUILDING", chain="mid", max=330, top=0.1, bottom=0.84, label_size=28, t0=T6,
      bars=[{"label": "AMINO ACIDS AT REST", "value": 141, "text": "+141%", "color": AMBER,
             "at": at("m6", "one", keep=None) - T6},
            {"label": "AMINO ACIDS AFTER EXERCISE", "value": 291, "text": "+291%", "color": GREEN,
             "at": at("m6", "two", keep=3.1) - T6}])
src("m6", "BIOLO 1997 · 6 UNTRAINED MEN · AMINO ACIDS BY DRIP", t0=T6, fade_in=0)
panel("m7", "balance", "WITH AMINO ACIDS AVAILABLE", chain="out", build=1.9, brk=1.2, tilt_from=-0.4, tilt=0.8,
      tilt_at=at("m7", "does", keep=None), state="THE BALANCE TIPS TO *NET GAIN*", state_at=at("m7", "does"),
      state_size=30, **STATE)
src("m7", "KUMAR 2009 (REVIEW)")

# ---- a day later + myth check (body, thigh, body)
chapter("n1", "24 HOURS LATER")
fx("pulse", "n1", strength=0.7, dim=0.42)
fx("pulse", "t1", strength=0.6, dim=0.4)
big("n1", "A FULL DAY LATER:", y=330, size=48)
big("n1", "STILL *MORE RESPONSIVE*\nTO PROTEIN", y=500, size=56)
src("n1", "BURD 2011 · 15 YOUNG MEN · TRAINED TO FAILURE")
chapter("t1", "MYTH CHECK · TINY TEARS")
big("t1", "“MUSCLES GROW BY\nREPAIRING *TINY TEARS*”", y=430, size=64)
chapter("t2", "MYTH CHECK · TINY TEARS", "t4")
panel("t2", "sarcomere", "AFTER UNFAMILIAR EXERCISE", chain="in", anchor="vl", mode="damage", at=1.1)
src("t2", "SCHOENFELD 2012 · DAMAS 2016: “Z-BAND STREAMING”")
panel("t3", "weeks", "10 WEEKS OF TRAINING", chain="mid", cols=["WEEK 1", "WEEK 3", "WEEK 10"],
      delay=at("t3", "that", keep=None), stagger=(at("t3", "minimal", keep=None) - at("t3", "that", keep=None)) / 2,
      rows=[{"label": "MUSCLE DAMAGE", "cells": [["HIGHEST", RED], ["LOWER", AMBER], ["MINIMAL", GREEN]]},
            {"label": "BUILDING LINKED\nTO GROWTH?", "cells": [["NO", GREY], ["YES", GREEN], ["YES", GREEN]]}])
src("t3", "DAMAS 2016 · 10 YOUNG MEN · THIGH BIOPSIES")
panel("t4", "fiber", "SATELLITE CELLS ADD NUCLEI", chain="out", mode="fuse", fuse_at=0.9,
      labels=[{"text": "MUSCLE FIBER", "x": 150, "y": 205, "size": 26, "max_w": 700},
              {"text": "*SATELLITE CELLS*", "x": 215, "y": 585, "size": 28, "max_w": 400},
              {"text": "ONE FUSES WITH THE FIBER:\nA *NEW NUCLEUS*", "x": 570, "y": 170, "size": 28, "max_w": 560,
               "after": 1.7}])
src("t4", "SNIJDERS 2015 · MURACH 2021 · NOT TO SCALE")
chapter("t5", "MYTH CHECK · TINY TEARS")
fx("pulse", "t5", strength=0.6, dim=0.4)
big("t5", "REPAIR: *REAL*", y=290, size=60)
big("t5", "DAMAGE AS THE DRIVER:\n*PROBABLY NOT*", y=460, size=46, t0=at("t5", "but"))
big("t5", "DOES IT ADD ANYTHING?\n*STILL DEBATED*", y=660, size=46, t0=at("t5", "and"))
src("t5", "WACKERHAGE 2019 · DAMAS 2018 (REVIEWS)")

# ---- the debate: protein per meal (journey)
chapter("p1", "THE DEBATE · PROTEIN PER MEAL", "p7")
fx("mover", "p1", path="eat", sprite="dot", halo=70, size=0.9, color=AMBER)
big("p1", "HOW MUCH PROTEIN CAN A MUSCLE\nUSE FROM *ONE MEAL?*", y=430, size=42, max_w=940)
panel("p2", "weeks", "EGG PROTEIN AFTER EXERCISE", cols=["5-10 G", "20 G", "40 G"], ys=[0.5],
      delay=at("p2", "up", keep=None), stagger=1.1,
      rows=[{"label": "MUSCLE PROTEIN\nBUILDING", "cells": [["RISING", AMBER], ["MAX", GREEN], ["NO HIGHER", GREY]]}])
src("p2", "MOORE 2009 · 6 YOUNG MEN · MEASURED OVER 4 HOURS")
big("p3", "THE FAMOUS CEILING", y=290, size=48)
big("p3", "*20-25 G* PER MEAL", y=440, size=88)
big("p3", "ANYTHING MORE: *ASSUMED* TO BE BURNED", y=610, size=34, t0=at("p3", "with"))
src("p3", "THE BELIEF, AS DESCRIBED BY SCHOENFELD & ARAGON 2018")
panel("p4", "glasses", "2023: THREE DRINKS, 12 HOURS", chain="in", note="MILK PROTEIN AFTER A FULL-BODY WORKOUT",
      stagger=1.4)
src("p4", "TROMMELEN 2023 · 36 YOUNG MEN · RANDOMIZED TRIAL")
fx("stream", "p5", path="eat", n=14, period=3.2, size=13, color=AMBER, grow=0.2)
panel("p5", "bars", "100 G VS 25 G: PROTEIN BUILDING", chain="out", max=60, right=0.5, top=0.1, bottom=0.84,
      label_size=28, value_size=44, title_size=32,
      bars=[{"label": "HOURS 0-4", "value": 20, "text": "~20% HIGHER", "color": GREEN,
             "at": at("p5", "muscle", keep=None)},
            {"label": "HOURS 4-12", "value": 40, "text": "~40% HIGHER", "color": GREEN,
             "at": at("p5", "stayed", keep=3.6)}])
fx("label", "p5", anchor="gut", text="100 G: STILL BEING\nABSORBED AT 12 H", dx=-330, dy=120, size=34, max_w=420)
src("p5", "TROMMELEN 2023 · 100 G GROUP VS 25 G GROUP")
big("p6", "*ONE SESSION* · HEALTHY YOUNG MEN", y=290, size=38)
big("p6", "“…DO NOT KNOW IF OUR OBSERVATIONS\nCAN BE EXTRAPOLATED TO OTHER\nPOPULATIONS AND/OR CONDITIONS”",
    y=520, size=38)
src("p6", "THE AUTHORS' OWN WORDS · TROMMELEN 2023")
panel("p7", "bars", "AMINO ACIDS BUILT INTO MUSCLE", max=100, top=0.08, bottom=0.82, label_size=26, right=0.7,
      note="THE REST CAME FROM THE DRINK: 9% AND 27%",
      bars=[{"label": "25 G DRINK: FROM THE BODY'S OWN PROTEIN", "value": 91, "text": "91%", "color": CYAN,
             "at": at("p7", "came", keep=None)},
            {"label": "100 G DRINK: FROM THE BODY'S OWN PROTEIN", "value": 73, "text": "73%", "color": CYAN,
             "at": at("p7", "came", keep=None) + 0.7}])
src("p7", "TROMMELEN 2023 · OVER 12 HOURS AFTER EXERCISE")

# ---- months later (body)
chapter("o1", "MONTHS LATER · WHAT ADDS UP", "o5")
fx("pulse", "o1", "o2", strength=0.5, dim=0.4)
fx("pulse", "o4", strength=0.5, dim=0.4)
big("o1", "*TIMING* OF PROTEIN\nAROUND TRAINING", y=290, size=54)
big("o1", "*NO IMPORTANT DIFFERENCE*\nTO LEAN MASS", y=500, size=54, t0=at("o1", "made"))
# fact-check round 1, item 3: the 2013 pooled analysis did find a small effect before total protein was accounted for
big("o1", "2025: 5 STUDIES, EACH 4 WEEKS OR LONGER:\nPROTEIN BEFORE VS AFTER TRAINING\n"
          "2013: 23 STUDIES, 525 PEOPLE: NO SIGNIFICANT EFFECT\nONCE TOTAL PROTEIN WAS ACCOUNTED FOR",
    y=704, size=26, max_w=950)
src("o1", "CASUSO 2025 · SCHOENFELD 2013 (META-ANALYSES)")
big("o2", "*49 TRIALS* · 1,863 PEOPLE", y=270, size=50)
big("o2", "EXTRA PROTEIN, ON TOP OF TRAINING:", y=420, size=34, t0=at("o2", "extra"))
big("o2", "ABOUT *+300 G* OF LEAN MASS", y=560, size=46, t0=at("o2", "extra"))
# fact-check round 1, item 2: the +0.30 kg is pooled from the 27 trials in the fat-free-mass analysis (Morton 2018, table 1)
big("o2", "FAT-FREE MASS +0.30 KG (95% CI 0.09 TO 0.52)\nPOOLED FROM 27 OF THE TRIALS", y=716, size=28, max_w=950,
    t0=at("o2", "extra"))
src("o2", "MORTON 2018 · TRIALS OF 6 WEEKS OR LONGER")
# fact-check round 1, item 1: the break point is its own analysis (42 study arms, 723 people) with a wide interval
panel("o3", "plateau", "WHERE THE GAIN LEVELED OFF", knee_note="(95% CI 1.03 TO 2.20)")
src("o3", "MORTON 2018 · 42 STUDY GROUPS, 723 PEOPLE · NOT ADVICE")
big("o4", "“RESISTANCE EXERCISE IS THE\n*PRIMARY DRIVER,* WITH PROTEIN\nPLAYING A *MINOR SUPPORTING ROLE*”",
    y=450, size=42, max_w=940)
src("o4", "GREYVENSTEIN ET AL. · PHYSIOLOGY 2026 (REVIEW)")
panel("o5", "range", "SAME PROGRAM, DIFFERENT GAINS", anchor="armL", title_size=32, top="CHANGE IN BICEPS SIZE AFTER 12 WEEKS",
      note="585 PEOPLE · THE SAME ARM TRAINING PROGRAM")
src("o5", "HUBAL 2005 · 585 PEOPLE · BICEPS MEASURED BY MRI")

# ---- what we still don't know (thigh), recap + end cards (body)
chapter("u1", "WHAT WE STILL DON'T KNOW", "u4")
fx("pulse", "u1", "u4", strength=0.55, dim=0.42)
big("u1", "STILL *UNKNOWN*", y=250, size=84, end="u4")
big("u3", "EARLY SPIKES IN PROTEIN BUILDING\n*DID NOT PREDICT* LATER GROWTH", y=490, size=42)
src("u3", "DAMAS 2015 · DAMAS 2018 (REVIEWS)")
big("u4", "“WE ARE *FAR FROM UNDERSTANDING*\nEXACTLY HOW MUSCLE HYPERTROPHY\nDEVELOPS”", y=520, size=38)
big("u4", "HYPERTROPHY = MUSCLE GROWTH · 2026 REVIEW: PRECISE\nMECHANISMS “REMAIN INCOMPLETELY UNDERSTOOD”", y=706, size=26,
    max_w=950)
src("u4", "DAMAS ET AL. 2018 · GREYVENSTEIN ET AL. 2026 (REVIEWS)")
fx("pulse", "u5", strength=0.6, dim=0.4)
big("u5", "THE WORKOUT: *THE SIGNAL*", y=300, size=46)
big("u5", "THE BUILDING: *A DAY OR TWO*", y=450, size=46, t0=at("u5", "the", nth=3))
big("u5", "FOOD PROTEIN: *RAW MATERIAL*", y=600, size=46, t0=at("u5", "and"))
fx("endcard", "u6", text="WHICH HAD YOU HEARD BEFORE?\n*TINY TEARS* OR THE *PROTEIN LIMIT*", size=66, max_w=1500, y=450)
fx("endcard", "u7", text="TELL US IN THE COMMENTS\n*SUBSCRIBE* TO BODYSCOPE", size=76, max_w=1400, y=450,
   credit="3D models: Z-Anatomy (CC BY-SA 4.0), based on BodyParts3D")

# chapter chips are drawn last, so that a pulse or a panel's dim never greys them out
FX.sort(key=lambda d: d["type"] == "chapter")

# ---------------------------------------------------------------- arithmetic (verify.py evaluates every line)
CALC = [
    {"id": "resting_leg_rounding", "what": "1.45 %/day (Wilkinson 2014, non-exercised leg, days 0-2) is said as 'about one and a half percent': the gap",
     "expr": "1.5 - 1.45", "between": [0.04, 0.06]},
    {"id": "blood_share", "what": "100 - 44.7 % kept by gut and liver = share that reached the blood (Groen 2015 gives 55.3)",
     "expr": "100 - 44.7", "between": [55.29, 55.31]},
    {"id": "gut_liver_rounding", "what": "44.7 % (Groen 2015) is said as 'about forty-five percent': the gap",
     "expr": "45 - 44.7", "between": [0.29, 0.31]},
    {"id": "muscle_grams", "what": "~11 % of a 20 g drink in grams (Groen 2015 gives 2.2 +/- 0.3 g)",
     "expr": "0.11 * 20", "between": [2.19, 2.21]},
    {"id": "muscle_share_of_blood", "what": "11 % built into muscle out of the 55.3 % that reached the blood, in % (the abstract says 'about 20%' is taken up by muscle)",
     "expr": "11 / 55.3 * 100", "between": [19, 21]},
    {"id": "two_days", "what": "48 hours in days ('after two days')", "expr": "48 / 24", "equals": 2},
    {"id": "own_supply_25", "what": "100 - 9 % from the drink = share from the body's own protein, 25 g group (Trommelen 2023 gives 91)",
     "expr": "100 - 9", "equals": 91},
    {"id": "own_supply_100", "what": "100 - 27 % from the drink = share from the body's own protein, 100 g group (Trommelen 2023 gives 73)",
     "expr": "100 - 27", "equals": 73},
    {"id": "lean_mass_grams", "what": "0.30 kg fat-free mass (Morton 2018) in grams, said as 'about three hundred grams'",
     "expr": "0.30 * 1000", "between": [299.9, 300.1]},
    {"id": "plateau_rounding", "what": "1.62 g/kg/day (Morton 2018) is said as 'about one point six': the gap",
     "expr": "1.62 - 1.6", "between": [0.01, 0.03]},
    {"id": "biolo_rest_rounding", "what": "141 % (Biolo 1997, at rest) is said as 'about one hundred forty percent'; the bar shows +141%: the gap",
     "expr": "141 - 140", "equals": 1},
    {"id": "biolo_ex_rounding", "what": "291 % (Biolo 1997, after exercise) is said as 'about two hundred ninety percent'; the bar shows +291%: the gap",
     "expr": "291 - 290", "equals": 1},
    {"id": "trial_size", "what": "1,863 people in 49 trials (Morton 2018): average trial size, sanity check only",
     "expr": "1863 // 49", "equals": 38},
]

# ---------------------------------------------------------------- sources
def doi(x):
    return "https://doi.org/" + x


U = {
    "wilkinson2014": doi("10.1152/ajpendo.00650.2013"), "trommelen2021": doi("10.1017/S0029665120008034"),
    "phillips1997": doi("10.1152/ajpendo.1997.273.1.E99"), "kumar2009": doi("10.1152/japplphysiol.91481.2008"),
    "sweeney2018": doi("10.1101/cshperspect.a023200"), "vanevery2025": doi("10.1016/j.jshs.2025.101104"),
    "wackerhage2019": doi("10.1152/japplphysiol.00685.2018"), "drummond2009": doi("10.1113/jphysiol.2008.163816"),
    "figueiredo2019": doi("10.1152/physiol.00034.2018"), "pinckaers2021": doi("10.1007/s40279-021-01540-8"),
    "groen2015": doi("10.1371/journal.pone.0141582"), "wolfson2016": doi("10.1126/science.aab2674"),
    "biolo1997": doi("10.1152/ajpendo.1997.273.1.E122"), "burd2011": doi("10.3945/jn.110.135038"),
    "schoenfeld2012": doi("10.1519/JSC.0b013e31824f207e"), "damas2016": doi("10.1113/JP272472"),
    "snijders2015": doi("10.3389/fphys.2015.00283"), "murach2021": doi("10.1096/fj.202101096R"),
    "damas2018": doi("10.1007/s00421-017-3792-9"), "moore2009": doi("10.3945/ajcn.2008.26401"),
    "schoenfeld2018": doi("10.1186/s12970-018-0215-1"), "macnaughton2016": doi("10.14814/phy2.12893"),
    "trommelen2023": doi("10.1016/j.xcrm.2023.101324"), "schoenfeld2013": doi("10.1186/1550-2783-10-53"),
    "casuso2025": doi("10.3390/nu17132070"), "morton2018": doi("10.1136/bjsports-2017-097608"),
    "greyvenstein2026": doi("10.1152/physiol.00034.2025"), "hubal2005": "https://pubmed.ncbi.nlm.nih.gov/15947721/",
    "damas2015": doi("10.1007/s40279-015-0320-0"),
}
N = {
    "wilkinson2014": "Wilkinson et al., Am J Physiol Endocrinol Metab 2014 (PubMed 24381002)",
    "trommelen2021": "Trommelen et al., Proc Nutr Soc 2021 (PubMed 33487181)",
    "phillips1997": "Phillips et al., Am J Physiol 1997 (PubMed 9252485)",
    "kumar2009": "Kumar et al., J Appl Physiol 2009 (PubMed 19164770)",
    "sweeney2018": "Sweeney & Hammers, Cold Spring Harb Perspect Biol 2018 (PubMed 29419405)",
    "vanevery2025": "Van Every et al., J Sport Health Sci 2025 (PubMed 41276164)",
    "wackerhage2019": "Wackerhage et al., J Appl Physiol 2019 (PubMed 30335577)",
    "drummond2009": "Drummond et al., J Physiol 2009 (PubMed 19188252)",
    "figueiredo2019": "Figueiredo & McCarthy, Physiology 2019 (PubMed 30540235)",
    "pinckaers2021": "Pinckaers et al., Sports Med 2021 (PubMed 34515966, full text PMC8566416)",
    "groen2015": "Groen et al., PLoS One 2015 (PubMed 26556791, full text PMC4640549)",
    "wolfson2016": "Wolfson et al., Science 2016 (PubMed 26449471)",
    "biolo1997": "Biolo et al., Am J Physiol 1997 (PubMed 9252488)",
    "burd2011": "Burd et al., J Nutr 2011 (PubMed 21289204)",
    "schoenfeld2012": "Schoenfeld, J Strength Cond Res 2012 (PubMed 22344059)",
    "damas2016": "Damas et al., J Physiol 2016 (PubMed 27219125)",
    "snijders2015": "Snijders et al., Front Physiol 2015 (PubMed 26557092)",
    "murach2021": "Murach et al., FASEB J 2021 (PubMed 34480776)",
    "damas2018": "Damas, Libardi & Ugrinowitsch, Eur J Appl Physiol 2018 (PubMed 29282529)",
    "moore2009": "Moore et al., Am J Clin Nutr 2009 (PubMed 19056590)",
    "schoenfeld2018": "Schoenfeld & Aragon, J Int Soc Sports Nutr 2018 (PubMed 29497353)",
    "macnaughton2016": "Macnaughton et al., Physiol Rep 2016 (PubMed 27511985)",
    "trommelen2023": "Trommelen et al., Cell Rep Med 2023 (PubMed 38118410, full text PMC10772463)",
    "schoenfeld2013": "Schoenfeld, Aragon & Krieger, J Int Soc Sports Nutr 2013 (PubMed 24299050)",
    "casuso2025": "Casuso & Goossens, Nutrients 2025 (PubMed 40647175)",
    "morton2018": "Morton et al., Br J Sports Med 2018 (PubMed 28698222)",
    "greyvenstein2026": "Greyvenstein, Newbold & Phillips, Physiology 2026 (PubMed 41324917)",
    "hubal2005": "Hubal et al., Med Sci Sports Exerc 2005 (PubMed 15947721)",
    "damas2015": "Damas et al., Sports Med 2015 (PubMed 25739559)",
}


def fact(claim, key, quote):
    return {"claim": claim, "source": N[key], "url": U[key], "quote": quote}


FACTS = [
    fact("Body tissues, muscle included, are constantly broken down and rebuilt (h1).", "trommelen2021",
         "All human tissues are in a constant state of remodelling, regulated by the balance between tissue protein synthesis and breakdown rates."),
    fact("Eight young men; resting (non-exercised) thigh muscle built about 1.5% of its myofibrillar (contractile) protein per day (h2).", "wilkinson2014",
         "In the nonexercised leg, MyoPS was 1.45 ± 0.10, 1.47 ± 0.06, and 1.35 ± 0.07%/day at 0-2, 0-4, and 0-8 days, respectively (~0.05-0.06%/h)."),
    fact("Who was tested in that study, and where the muscle samples came from (h2, d1).", "wilkinson2014",
         "Eight men (22 ± 3.5 yr) undertook one-legged resistance exercise over an 8-day period (4 × 8-10 repetitions, 80% 1RM every 2nd day, to yield \"nonexercised\" vs. \"exercise\" leg comparisons), with vastus lateralis biopsies taken bilaterally at 0, 2, 4, and 8 days."),
    fact("Net muscle protein balance stays raised for up to two days after one workout (h3).", "phillips1997",
         "We conclude that exercise resulted in an increase in muscle net protein balance that persisted for up to 48 h after the exercise bout and was unrelated to the type of muscle contraction performed."),
    fact("Sarcomeres: repeating arrays of actin and myosin filaments that power contraction (d2).", "sweeney2018",
         "Skeletal and cardiac muscles are known as striated muscles, because the filaments of actin and myosin that power their contraction are organized into repeating arrays, called sarcomeres, that have a striated microscopic appearance."),
    fact("During exercise itself, muscle protein synthesis appears to be depressed (d3).", "kumar2009",
         "Exercise of both the resistance and nonresistance types appears to depress muscle protein synthesis (MPS), whereas muscle protein breakdown (MPB) probably remains unchanged during exercise."),
    fact("Mechanical tension is widely seen as the primary stimulus for growth (d4).", "vanevery2025",
         "Mechanical tension is widely recognized as the primary stimulus underlying the molecular mechanisms that influence muscle hypertrophy induced by resistance training."),
    fact("The sensor that detects the mechanical signal is not fully characterised (d4).", "wackerhage2019",
         "Mechanical signals are the prime hypertrophy stimuli candidates, and a filamin-C-BAG3-dependent regulation of mTORC1, Hippo, and autophagy signaling is a plausible albeit still incompletely characterized hypertrophy sensor."),
    fact("mTORC1 signalling and muscle protein synthesis are stimulated together after contraction in humans (f1).", "drummond2009",
         "Muscle protein synthesis and mTORC1 signalling are concurrently stimulated following muscle contraction in humans."),
    fact("A drug that inhibits mTORC1 (rapamycin), given before the contractions, blocked the early rise in muscle protein synthesis (f2).", "drummond2009",
         "Here we show that rapamycin treatment blocks the early (1-2 h) acute contraction-induced increase ( approximately 40%) in human muscle protein synthesis."),
    fact("Ribosomes are the machines that make protein (f3).", "figueiredo2019",
         "The ribosome is the enzymatic macromolecular machine responsible for protein synthesis."),
    fact("Eight untrained volunteers, not fed: muscle protein synthesis +112% at 3 h, +65% at 24 h, +34% at 48 h (f4).", "phillips1997",
         "Exercise resulted in significant increases above rest in muscle FSR at all times: 3 h = 112%, 24 h = 65%, 48 h = 34% (P < 0.01)."),
    fact("Who was tested, and that they were fasted (f4, f5).", "phillips1997",
         "Subjects were eight untrained volunteers (4 males, 4 females). ... Subjects were studied in the fasted state on four occasions: at rest and 3, 24, and 48 h after a resistance exercise bout."),
    fact("Breakdown rose too, and net balance stayed negative at every time point (f5).", "phillips1997",
         "Muscle net balance was significantly increased after exercise at all time points [(in %/h) rest = -0.0573 +/- 0.003 (SE), 3 h = -0.0298 +/- 0.003, 24 h = -0.0413 +/- 0.004, and 48 h = -0.0440 +/- 0.005], and was significantly different from zero at all time points (P < 0.05)."),
    fact("Protein is digested in the stomach and small intestine (the source also lists the mouth) (m2).", "pinckaers2021",
         "Protein digestion occurs in the mouth, stomach, and small intestine, where protein undergoes mechanical and chemical breakdown into smaller constituents [40]."),
    fact("Twelve young men at rest, 20 g labelled protein: about 45% kept by the gut and liver region, 55.3% reached the circulation in 5 h (m3, m4).", "groen2015",
         "In this experiment, post-prandial L-[1-13C]-phenylalanine retention in the splanchnic area averaged 44.7±2.7%, with thus 55.3±2.7% of the ingested L-[1-13C]-phenylalanine appearing in the circulation during the 5 h post-prandial period."),
    fact("What 'splanchnic area' means here: precursors for gut and liver protein (m3).", "groen2015",
         "The other dietary protein derived amino acids (~45%) are retained in the splanchnic area, providing precursors for gut and liver protein synthesis to help sustain their functional mass [52]."),
    fact("About 11% of the drink's amino acids were built into muscle protein within 5 hours (an estimate for all limb muscle) (m4).", "groen2015",
         "Following ingestion of 20 g casein, ~11% of the dietary protein derived amino acids (2.2±0.3 g) were incorporated in de novo muscle protein within the 5 h post-prandial period."),
    fact("Leucine is both a building block and a signal that activates mTORC1 (m5).", "pinckaers2021",
         "Leucine is sensed by sestrin2, which promotes translocation of mammalian target of rapamycin complex 1 (mTORC1) to the lysosome membrane where it becomes activated, resulting in the activation of the downstream anabolic signalling pathways that control muscle tissue protein synthesis [59-61]."),
    fact("The leucine sensor was identified in cell experiments (m5, on-screen limit).", "wolfson2016",
         "These results indicate that Sestrin2 is a leucine sensor for the mTORC1 pathway."),
    fact("Six untrained men, amino acids by drip: synthesis rose 141% at rest and 291% after exercise (m6).", "biolo1997",
         "Increases in muscle protein synthesis were also greater after exercise than at rest (291 +/- 42% vs. 141 +/- 45%)."),
    fact("Net balance turns positive only when amino acid availability is raised (m7).", "kumar2009",
         "Positive net balance is achieved only when amino acid availability is increased, thereby raising MPS markedly."),
    fact("Fifteen young men: a muscle exercised to failure was still more sensitive to protein 24 h later (n1).", "burd2011",
         "Our results suggest that resistance exercise performed until failure confers a sensitizing effect on human skeletal muscle for at least 24 h that is specific to the myofibrillar protein fraction."),
    fact("Damage comes mainly from unaccustomed exercise and is greatest when muscles are lengthened under load (t2).", "schoenfeld2012",
         "Although concentric and isometric actions contribute to EIMD, the greatest damage to muscle tissue is seen with eccentric exercise, where muscles are forcibly lengthened."),
    fact("Ten young men, 10 weeks: damage highest in week 1, minimal in week 10; protein synthesis correlated with growth only at weeks 3 and 10 (t3).", "damas2016",
         "Muscle damage (Z-band streaming) was the highest during post-RE recovery at T1, lower at T2 and minimal at T3. When muscle damage was the highest, so was the integrated MyoPS (at T1), but neither were related to hypertrophy; however, integrated MyoPS at T2 and T3 were correlated with hypertrophy."),
    fact("Satellite cells take part in repair and can fuse with fibers, adding nuclei (t4).", "murach2021",
         "The fusion of satellite cells, driven by cell-autonomous and/or extrinsic factors, contributes new myonuclei to muscle fibers, associates with load-induced hypertrophy, and may support focal membrane damage repair and long-term myonuclear transcriptional output."),
    fact("Damage is probably not essential for growth; whether it adds anything is unclear (t5).", "wackerhage2019",
         "While exercise-induced muscle damage is probably not essential for hypertrophy, it is still unclear whether and how such muscle damage could augment a hypertrophic response."),
    fact("2009: six young men, 0 to 40 g egg protein after leg exercise, 4 h; synthesis maximal at 20 g (p2).", "moore2009",
         "MPS displayed a dose response to dietary protein ingestion and was maximally stimulated at 20 g."),
    fact("The 20-25 g ceiling belief, with the rest assumed to be oxidised (p3).", "schoenfeld2018",
         "It has been proposed that muscle protein synthesis is maximized in young adults with an intake of ~ 20-25 g of a high-quality protein; anything above this amount is believed to be oxidized for energy or transaminated to form urea and other organic acids."),
    fact("2023: 36 young men; 0, 25 or 100 g milk protein after whole-body exercise; 100 g gave a larger and longer (>12 h) response (p4, p5).", "trommelen2023",
         "In line with this, myofibrillar protein synthesis rates were only ~20% higher during the early 0- to 4-h period but ~40% higher during the subsequent 4- to 12- h period in 100PRO when compared to 25 PRO."),
    fact("The larger drink took longer to digest and absorb: 53% had reached the blood by 12 h and it had not levelled off (p5).", "trommelen2023",
         "In contrast, dietary-protein-derived amino acid release into the circulation following ingestion of 100 g protein did not plateau, with 26%, 44%, and 53% of the ingested-protein-derived amino acids appearing over 4, 8, and 12 h, respectively."),
    fact("The authors' own limits (p6).", "trommelen2023",
         "A final consideration is that we investigated healthy, young men following a bout of whole-body resistance exercise and do not know if our observations can be extrapolated to other populations and/or conditions."),
    fact("Most amino acids built into muscle came from the body's own protein: 91% (25 g) and 73% (100 g) (p7).", "trommelen2023",
         "Despite the dose-dependent increase in exogenous-protein-derived amino acid incorporation, endogenous amino acids provided a greater contribution to total amino acid incorporation in the postprandial state (91% and 73% in 25PRO and 100PRO, respectively)."),
    fact("2025 meta-analysis (5 studies, protein before vs after training): timing made no important difference to lean mass (o1).", "casuso2025",
         "Protein timing does not importantly modify exercise-induced changes in lean body mass."),
    fact("2013 meta-analysis (23 studies in the hypertrophy analysis): no significant timing effect in the full model (o1).", "schoenfeld2013",
         "In the full meta-regression model controlling for all covariates, however, no significant differences were found between treatment and control for strength or hypertrophy."),
    fact("2013 meta-analysis, on screen (o1): 23 studies, 525 people in the hypertrophy analysis; with total protein intake as the only covariate, the timing effect was not significant (full text).", "schoenfeld2013",
         "To confirm that total protein intake was mediator variable in the relationship between protein timing and hypertrophy, a model with only total protein intake as a covariate was created. The difference between treatment and control was not significant (difference = 0.14 ± 0.11; CI: -0.07, 0.35,; P = 0.19)."),
    fact("49 trials, 1,863 people: protein supplementation added 0.30 kg of fat-free mass during training (o2).", "morton2018",
         "Data from 49 studies with 1863 participants showed that dietary protein supplementation significantly (all p<0.05) increased changes (means (95% CI)) in: strength-one-repetition-maximum (2.49 kg (0.64, 4.33)), FFM (0.30 kg (0.09, 0.52)) and muscle size-muscle fibre cross-sectional area (CSA; 310 µm^2^ (51, 570)) and mid-femur CSA (7.2 mm^2^ (0.20, 14.30)) during periods of prolonged RET."),
    fact("On screen (o2): the +0.30 kg of fat-free mass is pooled from 27 of the 49 trials (full text, table 1; the quote is the table row, written out).", "morton2018",
         "Table 1 Meta-regression output. Model: No covariates. 1RM (kg): N 28, Coeff. (95% CI) 2.49 (0.64 to 4.33). Fat-free mass (kg): N 27, Coeff. (95% CI) 0.30 (0.09 to 0.52)"),
    fact("No further gain beyond a total of about 1.6 g of protein per kg per day (o3).", "morton2018",
         "Protein supplementation beyond total protein intakes of 1.62 g/kg/day resulted in no further RET-induced gains in FFM."),
    fact("On screen (o3): the break point comes from a separate analysis of 42 study arms with 723 people; 1.62 g/kg/day, 95% CI 1.03 to 2.20 (full text).", "morton2018",
         "Biphasic regression (42 study arms, 723 participants) explained more variation than a linear regression between the change in FFM and daily protein intake (break point=1.62 (1.03, 2.20) g/kg/day, slope=1.75, R^2^=0.19, df=36) and is presented as a segmental regression despite not being statistically significant (p=0.079;figure 5)"),
    fact("2026 review: exercise is the primary driver, protein a minor supporting role (o4, quoted on screen).", "greyvenstein2026",
         "External variables, such as resistance exercise and dietary protein, influence hypertrophy; however, resistance exercise is the primary driver, with protein playing a minor supporting role."),
    fact("585 people, 12 weeks of arm training: biceps size changed by -2% to +59% (o5).", "hubal2005",
         "Size changes ranged from -2 to +59% (-0.4 to +13.6 cm), 1RM strength gains ranged from 0 to +250% (0 to +10.2 kg), and MVC changes ranged from -32 to +149% (-15.9 to +52.6 kg)."),
    fact("Early rises in protein synthesis do not correlate with later growth (u3).", "damas2015",
         "the initial responses of MPS to RE and nutrition are not correlated with subsequent hypertrophy."),
    fact("How growth develops is still not understood (u4, quoted on screen).", "damas2018",
         "Despite substantial advances, we are far from understanding exactly how muscle hypertrophy develops during RT."),
]

# description: short citations (authors, journal, year, link); the full list with quotes is in research.md
ORDER = ["wilkinson2014", "trommelen2021", "phillips1997", "kumar2009", "sweeney2018", "vanevery2025",
         "wackerhage2019", "drummond2009", "figueiredo2019", "pinckaers2021", "groen2015", "wolfson2016",
         "biolo1997", "burd2011", "schoenfeld2012", "damas2016", "snijders2015", "murach2021", "damas2018",
         "moore2009", "schoenfeld2018", "trommelen2023", "schoenfeld2013", "casuso2025", "morton2018",
         "greyvenstein2026", "hubal2005", "damas2015"]
SOURCES = [re.sub(r" \(PubMed [^)]*\)", "", N[k]) + ": " + U[k] for k in ORDER]

CHAPTERS = [("h1", "Your muscles rebuild every day"), ("d1", "Hour 0: the workout"),
            ("f1", "Hours 1-48: the switch and the build"), ("m1", "The meal: where the protein goes"),
            ("t1", "Myth check: tiny tears"), ("p1", "The debate: how much protein per meal?"),
            ("o1", "Months later: what adds up"), ("u1", "What we still don't know")]

HASHTAGS = ["#howmusclesgrow", "#musclegrowth", "#protein", "#anatomy", "#humanbody", "#science", "#3danimation",
            "#bodyscope"]


def chapter_lines():
    tj = EP / "build" / "timings.json"
    if not tj.exists():
        starts = [0] * len(S)
    else:
        starts = [x["start"] for x in json.loads(tj.read_text())["sentences"]]
        if len(starts) != len(S):
            starts = [0] * len(S)
    out = []
    for key, name in CHAPTERS:
        t = 0 if key == "h1" else int(starts[K[key]])
        out.append(f"{t // 60}:{t % 60:02d} {name}")
    return "\n".join(out)


DESC = """How do muscles grow after a workout? Here is what happens inside them hour by hour, and where the protein you eat goes, on real 3D anatomy plus labeled illustrations. Every number comes from a study, and the screen says who was tested.

Muscle protein is always being broken down and rebuilt: in one study of 8 young men, about 1.5% of a resting thigh muscle's contractile protein was newly built per day. A workout does not add muscle on the spot. Tension is widely seen as the main signal, protein building stays raised for a day or two, and without food the balance stays negative. From a 20 g protein drink, the gut and liver kept about 45%, and an estimated 11% was built into muscle within 5 hours.

Where scientists disagree: "tiny tears" (the damage is real, but probably not what drives growth), the 20-25 g per-meal ceiling (a 2023 trial in 36 young men found a larger, longer response to 100 g after one session), and how much timing matters. This video reports what studies measured. It does not recommend any amount of protein or exercise.

{chapters}

Which one had you heard before: tiny tears, or the 25 g limit? Tell us in the comments. 👇

{tags}

Muscles and organs are from the Z-Anatomy atlas. Sarcomeres, ribosomes, signals, cells and charts are drawn illustrations, marked on screen, and are not to scale.

Sources: found and read through PubMed.
{sources}

3D models: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), based on BodyParts3D, The Database Center for Life Science (CC BY-SA 2.1 Japan). This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""

TIKTOK = ("Your muscles are taking themselves apart and rebuilding right now 💪 Here is what a workout changes, hour "
          "by hour, and where the protein you eat goes.\n"
          "▶ More inside-the-body science on YouTube: search \"BodyScope\"\n"
          "#anatomy #humanbody #musclegrowth #sciencetok #learnontiktok #bodyscope\n"
          "3D models: Z-Anatomy / BodyParts3D (CC BY-SA). Cells and charts are illustrations. Sources in the YouTube "
          "description. Not medical advice.")

USING_VIDIQ = (
    "Using vidIQ: 120 credits at the start of the run, 10 used (one keyword lookup, one long-form outlier search), "
    "110 left; the balance renews 2027-01-22. Keyword \"how muscles grow\": about 60,400 searches a month, volume "
    "score 71, competition 47, overall 64, searches up 102% in vidIQ's trend; \"what makes muscles grow\": about "
    "44,100 a month, up 41%. Breakout to learn from: \"What Happens INSIDE Your Muscles After a Workout (Hour by "
    "Hour)\" from a 508-subscriber channel, 111.2K views, 112x that channel's usual, 5:47 long; also \"What Makes "
    "Muscles Grow (Stop Doing This)\" 411.3K views, 207x. Metricool brand 8613814 (read-only, 2026-11-20 to "
    "12-23): pecs Short 1,264 views, 20 s average view, 20 likes; pill Short 1,789 views, 26 s, 61 likes, 11 "
    "shares; flu Short 1,370 views, 30 s; knuckles Short 1,359 views, 24 s; the Dec 9 long-form (blood clotting) "
    "5 views, 15 s; 0 comments on every video. Angle taken from this: the search phrase as the title question, the "
    "hour-by-hour timeline as the structure, a first hard number within the first 8 s, and the two beliefs viewers already hold "
    "(tiny tears, the 25 g limit) named in the hook and paid off later.")

TITLE = "How Do Muscles Grow After a Workout? 💪 Hour by Hour, and Where the Protein Really Goes"
TAGS = ["how muscles grow", "how do muscles grow", "what happens to muscles after a workout", "muscle growth explained",
        "muscle protein synthesis", "protein after workout", "how much protein per meal", "muscle recovery",
        "tiny tears muscle myth", "mTOR", "satellite cells", "muscle anatomy", "human body", "3d anatomy", "bodyscope"]
PINNED = ("Which one had you heard before: “muscles grow by repairing tiny tears” or “your body can only use about "
          "25 g of protein per meal”? 👇")

spec = {
    "slug": "2026-12-23-muscle-rebuild-protein",
    "series": "One-off",
    "format": "long",
    "topic": "What happens to muscles when you work and then they rebuild using protein",
    "using_vidiq": USING_VIDIQ,
    "sentences": S,
    "shots": json.loads((EP / "shots.json").read_text()),
    "fx": FX,
    "calc": CALC,
    "voice_lex": VOICE_LEX,
    "cap_map": CAP,
    "facts": FACTS,
    "thumbnail": {"shot": "thigh", "zoom": 1.7, "center": [0.465, 0.75], "text": "TINY\nTEARS?\n*NOT*\n*QUITE*",
                  "text_y": 540, "text_x": 1430, "text_w": 980, "size": 190, "band": False,
                  # a cropped piece of the model (pale blue, x 1030-1139, y 0-29) sat alone on the top edge
                  "erase": [[1016, 0, 1154, 44]]},
    "metadata": {
        "youtube_title": TITLE,
        "description": DESC.format(chapters=chapter_lines(), tags=" ".join(HASHTAGS),
                                   sources="\n".join("• " + s for s in SOURCES)),
        "hashtags": HASHTAGS,
        "youtube_tags": TAGS,
        "pinned_comment": PINNED,
        "tiktok_caption": TIKTOK,
    },
}

_d = spec["metadata"]["description"]
assert len(_d.encode("utf-8")) < 4900, len(_d.encode("utf-8"))     # YouTube stops at 5,000 BYTES
assert len(TITLE) <= 100, len(TITLE)
assert len(", ".join(TAGS)) <= 480, len(", ".join(TAGS))
assert not re.search(r"[<>]", _d), "YouTube rejects < and > in descriptions"
(EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
_n = sum(len(x["say"].split()) for x in S)
print(f"spec.json: {len(S)} sentences, {_n} words, {len(FX)} fx; description {len(_d)} chars / "
      f"{len(_d.encode('utf-8'))} bytes; title {len(TITLE)} chars; tags {len(', '.join(TAGS))} chars; "
      f"word times {'for ' + str(len(WT)) + ' sentences' if WT else 'NOT available yet (defaults used)'}"
      + (f"; STALE word times for sentences {STALE}" if STALE else ""))


# ---------------------------------------------------------------- layout + dwell checks (run with --layout)
def layout():
    import compose
    compose.set_format("long")
    PW, PH, W, H = 2880, 1620, 1920, 1080
    shots = spec["shots"]
    tj = EP / "build" / "timings.json"
    ts = json.loads(tj.read_text())["sentences"] if tj.exists() else None
    if ts and len(ts) != len(S):
        ts = None
    starts = [t["start"] for t in ts] + [ts[-1]["end"] + 1.6] if ts else None
    # shot groups (same rule as compose.load): consecutive sentences on the same shot
    group_end = {}
    i = 0
    while i < len(S):
        j = i
        while j + 1 < len(S) and S[j + 1]["shot"] == S[i]["shot"]:
            j += 1
        for k in range(i, j + 1):
            group_end[k] = j
        i = j + 1
    seg_of = {}                                   # camera segment of every sentence
    cur = None
    for i, s in enumerate(S):
        if i == 0 or S[i - 1]["shot"] != s["shot"] or "cam" in s:
            cur = s.get("cam") or shots[s["shot"]].get("cam", {"z": [1.0, 1.08], "c0": [0.5, 0.5], "c1": [0.5, 0.5]})
        seg_of[i] = cur

    def P(c, u, p):
        z = c["z"][0] + (c["z"][1] - c["z"][0]) * u
        w, h = PW / z, PH / z
        c1 = c.get("c1", c["c0"])
        cx = c["c0"][0] + (c1[0] - c["c0"][0]) * u
        cy = c["c0"][1] + (c1[1] - c["c0"][1]) * u
        x0 = min(PW - w, max(0.0, cx * PW - w / 2))
        y0 = min(PH - h, max(0.0, cy * PH - h / 2))
        s = W / w
        return (p[0] * PW - x0) * s, (p[1] * PH - y0) * s

    def vis(f, extra_t0=0.0):
        """Seconds an fx item is on screen (None before the narration exists)."""
        if not starts:
            return None
        a, z = f["span"]
        z = min(z, group_end[a])
        return starts[z + 1] - (starts[a] + f.get("t0", 0.0) + extra_t0)

    def nwords(text):
        return len(re.findall(r"[A-Za-z0-9%+~.,'-]+", text.replace("*", "")))

    bad = 0
    boxes = {}        # sentence index -> [(name, x0, y0, x1, y1, t_from, t_to)]
    for f in FX:
        a = f["span"][0]
        sen = S[a]
        plate = shots[sen["shot"]].get("same_as", sen["shot"])
        c = seg_of[a]
        flag = ""
        if f["type"] == "label":
            meta = json.loads((EP / "build" / "shots" / plate / "meta.json").read_text())
            spr = compose.text_sprite(f["text"], f.get("size", 44), f.get("max_w", 640), stroke=4, box=(8, 16, 38, 215))
            hh, ww = spr.shape[:2]
            for u in (0.0, 1.0):
                ax, ay = P(c, u, meta["anchors"][f["anchor"]])
                lx, ly = ax + f.get("dx", 0), ay + f.get("dy", -160)
                cl_x = min(W - ww / 2 - 24, max(ww / 2 + 24, lx))
                cl_y = min(990 - 110, max(120, ly))
                fl = "" if (abs(cl_x - lx) < 1 and abs(cl_y - ly) < 1) else "  <-- CLAMPED"
                lines = f["text"].count("\n") + 1
                wrapped = round((hh - 52) / (f.get("size", 44) * 1.14))
                if wrapped != lines:
                    fl += f"  <-- WRAPS to {wrapped} lines"
                flag += fl
                print(f"label   s{a} u={u:.0f} anchor=({ax:.0f},{ay:.0f}) box x {cl_x - ww / 2:.0f}-{cl_x + ww / 2:.0f} "
                      f"y {cl_y - hh / 2:.0f}-{cl_y + hh / 2:.0f} | {f['text'][:30]!r}{fl}")
            boxes.setdefault(a, []).append((f["text"][:20], cl_x - ww / 2, cl_y - hh / 2, cl_x + ww / 2, cl_y + hh / 2, f))
            d = vis(f)
            if d is not None and d < 3.0:
                flag += f"  <-- ON SCREEN ONLY {d:.1f} s"
                print(f"        dwell {d:.1f} s  <-- SHORT")
        elif f["type"] in ("bigtext", "title"):
            if f["type"] == "title":
                size = f.get("size", 78)
                spr = compose.text_sprite(f["text"], size, f.get("max_w", 960), stroke=10)
                pad = 18
            else:
                size = f.get("size", 64)
                spr = compose.text_sprite(f["text"], size, f.get("max_w", 900), stroke=7, box=(8, 16, 38, 215))
                pad = 29
            hh, ww = spr.shape[:2]
            x, y = f.get("x", W / 2), f.get("y", 330 if f["type"] == "title" else H / 2)
            lines = f["text"].count("\n") + 1
            wrapped = round((hh - 2 * pad) / (size * 1.14))
            if wrapped != lines:
                flag += f"  <-- WRAPS to {wrapped} lines"
            if x - ww / 2 < (820 if f["type"] == "title" else 850) or x + ww / 2 > 1900 or y - hh / 2 < 100 or y + hh / 2 > 925:
                flag += "  <-- OUTSIDE THE TEXT AREA (x 850-1900, y 100-925)"
            d = vis(f)
            need = max(3.0, 0.3 * nwords(f["text"]))
            if d is not None and d < need:
                flag += f"  <-- ON SCREEN {d:.1f} s, needs {need:.1f}"
            print(f"{f['type']:7s} s{a} box x {x - ww / 2:.0f}-{x + ww / 2:.0f} y {y - hh / 2:.0f}-{y + hh / 2:.0f} "
                  f"dwell {d if d is None else round(d, 1)} | {f['text'][:34]!r}{flag}")
            boxes.setdefault(a, []).append((f["text"][:20], x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2, f))
        elif f["type"] == "panel":
            x, y, w, h = f.get("x", 1340), f.get("y", 470), f.get("w", 980), f.get("h", 680)
            t = compose.text_sprite(f["title"], f.get("title_size", 34), w - 60, stroke=4, box=(70, 30, 12, 235))
            tl = round((t.shape[0] - 52) / (f.get("title_size", 34) * 1.14))
            tag = compose.text_sprite(f.get("tag", "ILLUSTRATION"), 22, 700, fill=(205, 215, 235), stroke=2, box=(30, 18, 10, 230))
            if tl != 1:
                flag += f"  <-- TITLE WRAPS to {tl} lines"
            if x + t.shape[1] / 2 > 1697:
                flag += f"  <-- TITLE RUNS INTO THE WATERMARK (right edge {x + t.shape[1] / 2:.0f} > 1697)"
            d = vis(f)
            print(f"panel   s{a} {f['kind']:9s} title w {t.shape[1]} (x {x - t.shape[1] / 2:.0f}-{x + t.shape[1] / 2:.0f}) "
                  f"dwell {d if d is None else round(d, 1)} | {f['title'][:32]!r}{flag}")
            tagbox = (w - tag.shape[1] - 14, h - tag.shape[0] - 12, w - 14, h - 12)
            lb = []
            for lab in f.get("labels", []):
                spr = compose.text_sprite(lab["text"], lab.get("size", 30), lab.get("max_w", 460), stroke=3, box=(8, 16, 38, 225))
                hh, ww = spr.shape[:2]
                x0, y0, x1, y1 = lab["x"] - ww / 2, lab["y"] - hh / 2, lab["x"] + ww / 2, lab["y"] + hh / 2
                lines = lab["text"].count("\n") + 1
                wrapped = round((hh - 50) / (lab.get("size", 30) * 1.14))
                fl = "" if wrapped == lines else f"  <-- WRAPS to {wrapped} lines"
                if x0 < 4 or x1 > w - 4 or y0 < 4 or y1 > h - 4:
                    fl += "  <-- OUTSIDE PANEL"
                if x0 < tagbox[2] and x1 > tagbox[0] and y0 < tagbox[3] and y1 > tagbox[1]:
                    fl += "  <-- OVER THE TAG"
                for (n2, a0, b0, a1, b1) in lb:
                    if x0 < a1 and x1 > a0 and y0 < b1 and y1 > b0:
                        fl += f"  <-- OVERLAPS {n2!r}"
                lb.append((lab["text"][:16], x0, y0, x1, y1))
                dl = vis(f, lab.get("after", 0.0))
                need = max(3.0, 0.3 * nwords(lab["text"]))
                if dl is not None and dl < need:
                    fl += f"  <-- ON SCREEN {dl:.1f} s, needs {need:.1f}"
                print(f"        label x {x0:.0f}-{x1:.0f} y {y0:.0f}-{y1:.0f} after {lab.get('after', 0):.1f} "
                      f"dwell {dl if dl is None else round(dl, 1)} | {lab['text'][:34]!r}{fl}")
                flag += fl
            for bar in f.get("bars", []):
                if starts:
                    left = starts[f["span"][1] + 1] - (starts[a] + bar["at"])
                    fl = "" if left >= 3.0 else f"  <-- value on screen only {left:.1f} s"
                    print(f"        bar {bar['label'][:28]!r} {bar['text']} at {bar['at']:.1f} s, stays {left:.1f} s{fl}")
                    flag += fl
            # words that the drawing itself brings in at a set time (not labels): each must stay readable too
            if starts:
                timed = []
                if f["kind"] == "balance" and f.get("state"):
                    timed.append((f["state"], f.get("state_at", 0.9) + 0.3))
                if f["kind"] == "weeks":
                    for ci, name in enumerate(f.get("cols", ["WEEK 1", "WEEK 3", "WEEK 10"])):
                        cells = " / ".join(r["cells"][ci][0] for r in f["rows"])
                        timed.append((f"column {name}: {cells}", f.get("delay", 0.15) + ci * f.get("stagger", 0.35) + 0.3))
                if f["kind"] == "glasses":
                    for gi, it in enumerate(f.get("items", [["0 G"], ["25 G"], ["100 G"]])):
                        name = it[0] if isinstance(it, (list, tuple)) else (it.get("label") if isinstance(it, dict) else str(it))
                        timed.append((f"glass {name}", 0.2 + gi * f.get("stagger", 0.5) + 0.4))
                if f["kind"] == "plateau":
                    timed.append((f.get("knee_text", "~1.6") + (" " + f["knee_note"] if f.get("knee_note") else "") + " / "
                                  + f.get("flat_text", "NO FURTHER GAIN"), f.get("draw_s", 2.6)))
                if f["kind"] == "range":
                    timed.append((f.get("lo_text", "-2%") + " .. " + f.get("hi_text", "+59%"), 2.0))
                for text, when in timed:
                    left = vis(f, when)
                    need = max(3.0, 0.3 * nwords(text.split(": ", 1)[-1]))
                    fl = "" if left >= need else f"  <-- ON SCREEN {left:.1f} s, needs {need:.1f}"
                    print(f"        drawn text {text[:44]!r} complete at {when:.1f} s, stays {left:.1f} s{fl}")
                    flag += fl
        elif f["type"] == "chapter":
            spr = compose.text_sprite(f["text"], f.get("size", 34), 1100, stroke=3, box=(70, 30, 12, 225))
            if 48 + spr.shape[1] > 840:
                flag += "  <-- CHIP REACHES THE PANEL TITLE AREA"
            print(f"chapter s{a} chip x 48-{48 + spr.shape[1]} | {f['text']!r}{flag}")
        bad += bool(flag)
    # overlaps between text boxes that are on screen in the same sentence
    for f in FX:
        pass
    items = []
    for a, lst in boxes.items():
        for it in lst:
            items.append(it)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            n1, a0, b0, a1, b1, f1 = items[i]
            n2, c0, d0, c1, d1, f2 = items[j]
            s1 = set(range(f1["span"][0], min(f1["span"][1], group_end[f1["span"][0]]) + 1))
            s2 = set(range(f2["span"][0], min(f2["span"][1], group_end[f2["span"][0]]) + 1))
            if s1 & s2 and a0 < c1 and a1 > c0 and b0 < d1 and b1 > d0:
                print(f"OVERLAP in s{sorted(s1 & s2)}: {n1!r} and {n2!r}")
                bad += 1
    # panels and big text must not share a sentence (the panel covers x 850-1830, y 130-810)
    for f in FX:
        if f["type"] != "panel":
            continue
        for a, lst in boxes.items():
            for (n2, c0, d0, c1, d1, f2) in lst:
                s1 = set(range(f["span"][0], f["span"][1] + 1))
                s2 = set(range(f2["span"][0], min(f2["span"][1], group_end[f2["span"][0]]) + 1))
                if s1 & s2 and c1 > 850 and c0 < 1830 and d1 > 100 and d0 < 810:
                    print(f"TEXT UNDER PANEL in s{sorted(s1 & s2)}: {n2!r} vs panel {f['title']!r}")
                    bad += 1
    # captions: every chunk on one line
    for i, s in enumerate(S):
        for ck in compose.chunks(s.get("caption") or s["say"], 5):
            spr = compose.text_sprite(ck.upper(), 50, 1560, stroke=7)
            if round((spr.shape[0] - 30) / (50 * 1.14)) != 1:
                print(f"CAPTION WRAPS s{i}: {ck!r}")
                bad += 1
            if spr.shape[1] > 1500:
                print(f"CAPTION WIDE s{i}: {ck!r} {spr.shape[1]} px")
    # YouTube chapters: first 0:00, each at least 10 s
    if starts:
        cs = [0 if k == "h1" else int(starts[K[k]]) for k, _ in CHAPTERS] + [int(starts[-1])]
        for (k, name), a, b in zip(CHAPTERS, cs, cs[1:]):
            fl = "" if b - a >= 10 else "  <-- SHORTER THAN 10 s"
            bad += bool(fl)
            print(f"chapter {a // 60}:{a % 60:02d} {name} ({b - a} s){fl}")
        print(f"narration {starts[-1] - 1.6:.1f} s, {sum(len(x['say'].split()) for x in S)} words")
    print("LAYOUT:", "OK" if not bad else f"{bad} item(s) flagged")


if "--layout" in sys.argv:
    layout()
