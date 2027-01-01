"""Builds spec.json for the Short "Why Do We Get Hiccups? Count the Ones in This Video".

    python3 episodes/2027-01-01-what-a-hiccup-does/make_spec.py

Every number that is spoken, drawn or written comes from facts[] (quoted in research/quotes.md) or from calc[]
(arithmetic done here and checked by the lint). HICS is the number of hiccup sounds in the video.
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent
HICS = 8

# ----------------------------------------------------------------------------- the script
# scene, what the voice says, the captions ("two to four | *key* words"), seconds of silence after it (1.0 = a hiccup goes there)
S = [
 ("hook", "This video has the hiccups. Count how many you hear.",
  "This video | has the *hiccups.* | *Count* how many | you *hear.*", .12),
 ("tease", "Here is what each one does inside you, and the question science still can't answer.",
  "Here is what | each one does | *inside you,* | and the question | science *still* | *can't answer.*", 1.0),
 ("pull", "Your diaphragm, the big muscle under your lungs, suddenly yanks down, and air rushes in.",
  "Your *diaphragm,* | the big muscle | under your lungs, | suddenly | *yanks down,* | and *air rushes in.*", .12),
 ("slam", "About thirty-five milliseconds later, your vocal cords slam shut. That slam makes the sound.",
  "About *35* | *milliseconds* later, | your *vocal cords* | *slam shut.* | That slam | makes *the sound.*", 1.0),
 ("reflex", "You don't choose it. A reflex in your brain stem fires it for you.",
  "You *don't choose* it. | A *reflex* | in your *brain stem* | fires it for you.", .12),
 ("trigger", "Fizzy drinks, alcohol, or a very full stomach can set it off.",
  "*Fizzy drinks,* | *alcohol,* | or a *very full* | *stomach* | can set it off.", 1.0),
 ("record", "It usually stops within minutes. But one man hiccupped for sixty-eight years.",
  "It usually stops | within *minutes.* | But one man | hiccupped for | *68 years.*", 1.0),
 ("womb", "You likely hiccupped before you were born: from about week nine, before your first practice breaths.",
  "You likely | hiccupped | *before you were born:* | from about *week 9,* | before your first | *practice breaths.*", .18),
 ("what", "So what are hiccups for? Nobody knows.",
  "So *what* are | hiccups *for?* | *Nobody knows.*", 1.0),
 ("gills", "One idea: they're a leftover from gills. A tadpole closes the same valve to keep water out of its lungs.",
  "*One idea:* | they're a leftover | from *gills.* | A *tadpole* closes | the *same valve* | to keep water | *out of its lungs.*", .12),
 ("burp", "Another: they burp a baby, making room for more milk.",
  "*Another:* | they *burp* a baby, | making room | for *more milk.*", 1.0),
 ("brain", "A third: they train the brain. In newborns, hiccups set off waves of brain activity.",
  "*A third:* | they *train the brain.* | In *newborns,* | hiccups set off | waves of | *brain activity.*", .12),
 ("none", "None of them is proven yet.",
  "*None* of them | is *proven* yet.", .2),
 ("count", "How many did you count? Comment your number.",
  "*How many* | did you count? | *Comment* | your *number.*", 1.05),
 ("last", "Yes. The last one counts too.",
  "Yes. | The *last one* | *counts too.*", .2),
 ("card", "Follow BodyScope for more.",
  "Follow *BodyScope* | for more.", 0),
]
CAP_MAP = {"35": "thirty-five", "68": "sixty-eight", "9": "nine"}

# ----------------------------------------------------------------------------- the evidence
HOW = "Howes 2012, BioEssays 34(6):451-3, doi 10.1002/bies.201100194"
STR = "Straus et al. 2003, BioEssays 25(2):182-8, doi 10.1002/bies.10224"
WHI = "Whitehead et al. 2019, Clin Neurophysiol 130(12):2216-21, doi 10.1016/j.clinph.2019.09.008"
NAU = "Nausheen et al. 2016, SpringerPlus 5:1357, doi 10.1186/s40064-016-3034-3"
GWR = "Guinness World Records, Longest attack of hiccups"
F = [
 ("def", "what a hiccup is", "sudden contraction of the diaphragm and rib muscles", NAU,
  "Hiccups are the sudden involuntary contractions of the diaphragm and intercostal muscles."),
 ("air", "air rushes in, then the larynx closes", "hic", "Chang & Lu 2012, J Neurogastroenterol Motil 18:123, doi 10.5056/jnm.2012.18.2.123",
  "Hiccup is the sudden onset of erratic diaphragmatic and intercostal muscle contraction and immediately followed by laryngeal closure. The abrupt air rush into lungs elicits a \"hic\" sound."),
 ("ms35", "delay from the muscle jerk to the closing vocal cords", "about 35 milliseconds", HOW,
  "the sound made by the abrupt closure of the vocal cords approximately 35 milliseconds after the forceful contraction of the respiratory muscles."),
 ("ms35b", "the same delay, second source", "35 milliseconds", "Kahrilas & Shi 1997, Gut 41(5):712-3, doi 10.1136/gut.41.5.712",
  "Thirty five milliseconds after inspiratory activation, the recurrent laryngeal nerve effects glottic closure."),
 ("ms35c", "the same delay, third source", "about 35 ms", STR,
  "This occurs about 35 ms after the beginning of inspiratory flow and is responsible for the peculiar sound."),
 ("sound", "what makes the sound", "the glottis closing", "Seifi & Fox 2022, BMJ Open Gastroenterol 9:e000918, doi 10.1136/bmjgast-2022-000918",
  "the 'Hic' sound occurs due to rapid closure of the glottis"),
 ("left", "which half pulls", "often only the left half", HOW, "often unilateral, involving only the left hemi-diaphragm"),
 ("rate", "how often", "4 to 60 a minute, steady in one person", HOW,
  "hiccups usually occur at a rate of 4-60 per minute. The frequency remains fairly constant in the individual"),
 ("stem", "where the reflex is run", "the brain stem (medulla)", HOW, "The central component of the reflex lies in the medulla"),
 ("stem26", "where the reflex is run, newest review", "pons and medulla", "Aubignat 2026, Rev Med Interne 47(12):662-8, doi 10.1016/j.revmed.2026.06.010",
  "The pathophysiology involves a reflex arc comprising the phrenic and vagus nerves, integrated at the pontomedullary level."),
 ("stemmid", "where the reflex is run, another view", "midbrain", NAU, "(2) the central processing unit in the midbrain"),
 ("trig1", "what sets it off", "full stomach, eating fast, fizzy drinks", HOW,
  "can be triggered by gastric distention, rapid eating, or drinking carbonated beverages"),
 ("trig2", "what sets it off; how long it lasts", "large meal, alcohol; a few minutes", NAU,
  "common in healthy individuals after a large meal, intake of alcoholic beverages, or sudden excitement ... disappear in a few minutes"),
 ("record", "the longest attack of hiccups", "Charles Osborne (USA, 1894-1991), 1922 to February 1990, 68 years", GWR,
  "Charles Osborne (USA, 1894-1991) started hiccoughing in 1922 while attempting to weigh a hog before slaughtering it. He continued until a morning in February 1990."),
 ("week9", "how early hiccups start", "9 weeks of pregnancy", WHI, "hiccups are present from just nine weeks gestational age"),
 ("before", "hiccups come before breathing movements", "before", STR, "Hiccoughs appear before breathing movements"),
 ("before2", "the same, second source", "before", HOW, "before swallowing or respiratory reflexes appear"),
 ("wk26", "hiccups before week 26", "the main movement of the diaphragm", "Pillai & James 1990, Arch Dis Child 65:1072, doi 10.1136/adc.65.10_spec_no.1072",
  "hiccups were the predominant diaphragmatic movement before 26 weeks' gestational age"),
 ("unknown", "what they are for", "unknown", STR, "The exact origin and physiological significance of hiccoughs are unknown"),
 ("gills", "idea 1", "left over from gill breathing", STR,
  "leading to the hypothesis that hiccough is the expression of archaic motor patterns and particularly the motor pattern of gill ventilation in bimodal breathers such as most frogs."),
 ("tadpole", "what a tadpole does", "water over the gills, glottis closed", STR,
  "continually push water from the buccal cavity over the gills ... the glottis is closed to prevent flooding the lung"),
 ("burp", "idea 2", "clears swallowed air so a baby can drink more", HOW,
  "The hiccup may have evolved to remove swallowed air from the stomach, which may help suckling mammals to consume more milk."),
 ("noproof", "is idea 2 proven", "no", HOW, "There is, as yet, no proof for this hypothesis"),
 ("waves", "idea 3: what was measured", "13 infants, 1,316 contractions, three brain waves after each", WHI,
  "Each diaphragm contraction evoked two initial event-related potentials with negativity predominantly across the central region, and a third event-related potential with positivity maximal across the central region."),
 ("train", "idea 3", "may help the brain learn to sense the body from inside", WHI,
  "may provide the necessary information for the formation of interoceptive representations"),
]
CALC = [
 ("years", "1990-1922", 68, 68, "1922 to 1990 is 68 years, the number Guinness gives"),
 ("hics", f"{HICS}", 8, 8, "hiccup sounds in the video: one at the start, one after lines 1, 3, 5, 6, 8, 10 and 13"),
]
ALLOWED = [
 (1, "idea number; list number"), (2, "idea number; list number"), (3, "idea number; list number"), (4, "list number"),
 (0, "the start of the 35 ms bar"), (2.1, "licence version"), (2003, "year of a paper"), (2012, "year of a paper"), (2019, "year of a paper"),
]
SOURCES = [
 "Howes 2012, BioEssays. https://doi.org/10.1002/bies.201100194",
 "Straus et al. 2003, BioEssays. https://doi.org/10.1002/bies.10224",
 "Whitehead et al. 2019, Clin Neurophysiol. https://doi.org/10.1016/j.clinph.2019.09.008",
 "Kahrilas & Shi 1997, Gut. https://doi.org/10.1136/gut.41.5.712",
 "Nausheen et al. 2016, SpringerPlus. https://doi.org/10.1186/s40064-016-3034-3",
 "Chang & Lu 2012, J Neurogastroenterol Motil. https://doi.org/10.5056/jnm.2012.18.2.123",
 "Aubignat 2026, Rev Med Interne. https://doi.org/10.1016/j.revmed.2026.06.010",
 "Pillai & James 1990, Arch Dis Child. https://doi.org/10.1136/adc.65.10_spec_no.1072",
 "Seifi & Fox 2022, BMJ Open Gastroenterol. https://doi.org/10.1136/bmjgast-2022-000918",
 "Guinness World Records: GWRURL and GWRNEWS",
]
DESC = """This video has the hiccups on purpose. How many did you count? The answer is further down.

What happens inside you when you hiccup:
1. The diaphragm, the big muscle under your lungs (often only its left half), and the muscles between your ribs suddenly pull, and air rushes in.
2. About 35 milliseconds later, your vocal cords snap shut. That sudden stop makes the "hic".
3. You don't choose it. It's a reflex run by the brain stem, with nerves to and from the diaphragm. Reviews still differ on the exact spot.

What can set it off: fizzy drinks, alcohol, a very full stomach, eating fast. Most bouts stop by themselves within minutes. Each person tends to keep a steady rhythm, somewhere between 4 and 60 hiccups a minute.

The record: Charles Osborne (USA, 1894-1991) started hiccupping in 1922 and went on until February 1990. Guinness World Records lists it as the longest attack of hiccups: 68 years.

Before birth: hiccups are seen from about week 9 of pregnancy, before the first breathing movements. Until about week 26 they are the main movement the diaphragm makes.

So what are hiccups for? Nobody knows. Three ideas, none of them proven:
• A leftover from gills (Straus 2003). Tadpoles push water over their gills while the glottis, the gap between the vocal cords, stays shut to keep it out of the lungs. A hiccup also shuts the glottis in the middle of a breath in.
• A built-in burp (Howes 2012). A hiccup may help clear swallowed air from a nursing baby's stomach, which leaves more room for milk.
• Brain training (Whitehead 2019). In 13 newborns, each hiccup was followed by three waves of brain activity, which may help the brain learn to sense the body from the inside.

THE ANSWER: 8 hiccups you can hear, counting the one at the very start and the last one.

How many did you count? Comment your number 👇

#shorts #hiccups #hiccup #diaphragm #vocalcords #anatomy #humanbody #science #didyouknow #bodyscope

Sources:
""" + "\n".join(SOURCES) + """

3D anatomy: BodyParts3D, The Database Center for Life Science, CC BY-SA 2.1 Japan. The vocal cords, nerves, tadpole, unborn baby, bubbles and milk are drawn illustrations. The hiccup is shown in slow motion, and the hiccup sounds are computer-made. This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""
GWRURL = "https://www.guinnessworldrecords.com/world-records/67619-longest-attack-of-hiccups"
GWRNEWS = "https://www.guinnessworldrecords.com/news/2023/7/extreme-measures-person-with-68-year-attack-of-hiccups-took-to-try-and-stop-them-754877"
DESC = DESC.replace("GWRURL", GWRURL).replace("GWRNEWS", GWRNEWS)

spec = {
 "slug": EP.name,
 "topic": "What happens inside you when you hiccup, and why nobody knows what hiccups are for (Claude's pick)",
 "renderer": "web3d (three.js + Canvas 2D in headless Chromium; no Blender)",
 "format": {"kind": "short", "width": 1080, "height": 1920, "fps": 30, "min_s": 61, "max_s": 75},
 "lead": 1.05, "tail": 1.6,
 "using_vidiq": "keyword research only: 'hiccups' 211,643 searches a month (up 45.8%, competition 59), 'why do we get hiccups' 25,176 (56)",
 "voice": "Kokoro am_puck",
 "sentences": [{"scene": a, "kind": "normal", "say": b, **({"captions": c} if c else {}), "pause_after": p} for a, b, c, p in S],
 "cap_map": CAP_MAP,
 "facts": [{"id": a, "what": b, "value": c, "source": d, "quote": e} for a, b, c, d, e in F],
 "calc": [{"id": a, "expr": b, "between": [lo, hi], "why": w} for a, b, lo, hi, w in CALC],
 "allowed_numbers": [{"n": n, "why": w} for n, w in ALLOWED],
 "atlas": "BodyParts3D 3.0 STL (The Database Center for Life Science, CC BY-SA 2.1 Japan): skin, skeleton, lungs, heart, great vessels, diaphragm, stomach, esophagus, windpipe, bronchi, thyroid cartilage, hyoid, brain. Vocal cords, nerves, tadpole, unborn baby, bubbles and milk are drawn (pipeline/web3d/blobs.py and scene/main.js) and marked ILLUSTRATION.",
 "thumbnail": {"size": [1080, 1920], "text": ["WHY DO WE", "HICCUP?", "HIC!", "COUNT THEM"]},
 "metadata": {
  "title": "Why Do We Get Hiccups? Count the Ones in This Video 👀",
  "description": DESC,
  "tags": ["hiccups", "why do we get hiccups", "what are hiccups", "what causes hiccups", "hiccup", "diaphragm", "vocal cords",
           "longest hiccups", "charles osborne hiccups", "baby hiccups in womb", "how the body works", "human anatomy", "3d anatomy", "science shorts", "bodyscope"],
  "pinned_comment": "How many hiccups did you count? 👇",
 },
}
if __name__ == "__main__":
    (EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    (EP / "copy-exact.json").write_text(json.dumps({"text": DESC, "title": spec["metadata"]["title"], "tags": spec["metadata"]["tags"],
                                                    "pinned_comment": spec["metadata"]["pinned_comment"]}, indent=1, ensure_ascii=False))
    print("spec.json written:", len(S), "sentences,", sum(len(x[1].split()) for x in S), "words; description", len(DESC.encode()), "bytes")
