"""Builds spec.json for the Short "What Does an Ice-Cold Plunge Do to Your Brain in 30 Seconds?".

    python3 episodes/2026-12-31-ice-water-first-minute/make_spec.py

Every number that is spoken, drawn or written comes from facts[] (quoted in research/quotes.md; each paper was
opened through the PubMed connector) or from calc[] (arithmetic done here and checked by the lint).
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------- the script
# scene, kind (sets the pause after the sentence), what the voice says, the captions ("two to four | *key* words")
S = [
 ("hook", "hook", "Thirty seconds in ice water cut the blood flow to thirteen men's brains by forty-three percent.",
  "*30 seconds* | in *ice water* | cut the blood flow | to *13 men's* brains | by *43%.*"),
 ("why", "reveal", "And not because they were freezing. The cause is something you're doing right now.",
  "And not because | they were *freezing.* | The cause is something | you're doing | *right now.*"),
 ("skin", "normal", "First, sudden cold on the skin sets off a reflex called cold shock, and you gasp.",
  "First, *sudden cold* | on the skin | sets off a reflex | called *cold shock,* | and you *gasp.*"),
 ("breath", "normal", "Breathing jumped from sixteen to thirty-eight breaths a minute, and each breath was more than twice as deep.",
  "Breathing jumped | from *16* to *38* | breaths a minute, | and each breath was | more than *twice as deep.*"),
 ("co2", "normal", "That much breathing flushes out carbon dioxide, and low carbon dioxide makes the brain's arteries tighten.",
  "That much breathing | flushes out | *carbon dioxide,* | and low carbon dioxide | makes the brain's | *arteries tighten.*"),
 ("heart", "normal", "So less blood gets through, right when the heart is racing: seventy-four beats a minute became a hundred and seven.",
  "So *less blood* | gets through, | right when the heart | is *racing:* | *74* beats a minute | became *107.*"),
 ("faint", "reveal", "Two of the thirteen showed signs they were about to faint.",
  "*Two* of the thirteen | showed signs | they were about | to *faint.*"),
 ("minute", "normal", "In open water, the first minute is the most dangerous: cold shock can kill long before hypothermia sets in.",
  "In *open water,* | the *first minute* | is the most dangerous: | *cold shock* can kill | long before | *hypothermia* sets in."),
 ("coach", "normal", "Then the same team tried again, with nine volunteers coached to control their breathing.",
  "Then the same team | *tried again,* | with nine volunteers | *coached* to control | their breathing."),
 ("compare", "reveal", "In water just as cold, for twice as long, their hearts still raced, but brain blood flow fell only seven percent.",
  "In water | *just as cold,* | for *twice as long,* | their hearts | *still raced,* | but brain blood flow | fell only *7%.*"),
 ("end", "reveal", "So on a polar plunge, the first fight isn't with the cold. It's with your own breath.",
  "So on a | *polar plunge,* | the first fight | isn't with | the *cold.* | It's with your | *own breath.*"),
 ("card", "last", "Follow BodyScope for more.", None),
]
CAP_MAP = {"30": "thirty", "13": "thirteen", "43%": "forty-three percent", "16": "sixteen", "38": "thirty-eight",
           "74": "seventy-four", "107": "a hundred and seven", "7%": "seven percent"}

# ----------------------------------------------------------------------------- the evidence
M07 = "Mantoni et al. 2007, Aviat Space Environ Med 78(4):374-6, PMID 17484338"
M08 = "Mantoni et al. 2008, Aviat Space Environ Med 79(8):765-8, doi 10.3357/asem.2216.2008"
F = [
 ("who1", "the first study", "13 men, 0 degrees C, 30 seconds", M07,
  "There were 13 male volunteers who were lowered into a 0 degrees C immersion tank for 30 s."),
 ("flow1", "brain blood flow, first study", "middle cerebral artery mean flow velocity down 43 +/- 8 percent", M07,
  "The end-tidal carbon dioxide tension decreased from 38 +/- 4 to 26 +/- 5 mmHg and MCA Vmean dropped by 43 +/- 8%."),
 ("cause", "why it dropped", "hyperventilation", M07,
  "Following ice-water immersion, hyperventilation induced a marked reduction in MCA Vmean to a level which has been associated with disorientation and loss of consciousness."),
 ("breath1", "breathing, first study", "16 to 38 breaths a minute; 883 to 2292 ml a breath", M07,
  "respiratory rate (from 16 +/- 3 to 38 +/- 14 breaths x min(-1)) and tidal volume (883 +/- 360 to 2292 +/- 689 ml)."),
 ("heart1", "heart rate, first study", "74 to 107 beats a minute", M07,
  "Within seconds after immersion in ice water, heart rate increased from 74 +/- 16 to 107 +/- 18 bpm"),
 ("faint", "two men nearly fainted", "2 of 13", M07,
  "Signs of imminent syncope (drowsiness, blurred vision, loss of responsiveness) were shown by two subjects (MCA Vmean dropped 62% and 68%, respectively)."),
 ("gasp", "what cold shock is", "gasp, fast breathing, high blood pressure, from a fall in skin temperature",
  "Datta & Tipton 2006, J Appl Physiol 100:2057, doi 10.1152/japplphysiol.01201.2005",
  "A fall in skin temperature elicits a powerful cardiorespiratory response, termed \"cold shock,\" comprising an initial gasp, hypertension, and hyperventilation despite a profound hypocapnia."),
 ("override", "the other view on conscious control", "the response overrides conscious control",
  "Datta & Tipton 2006, J Appl Physiol 100:2057, doi 10.1152/japplphysiol.01201.2005",
  "The respiratory responses to skin cooling override both conscious and other autonomic respiratory controls and may act as a precursor to drowning."),
 ("brainstem", "where breathing is driven", "the brainstem",
  "Munoz-Ortiz et al. 2019, Neurologia 34:461, doi 10.1016/j.nrl.2016.05.011",
  "the preBotzinger complex (preBotC) is a bilateral and symmetrical neural network located in the brainstem which is essential for the generation and modulation of respiratory rhythm"),
 ("co2", "low carbon dioxide and brain arteries", "vasoconstriction, less flow",
  "Ainslie & Duffin 2009, Am J Physiol Regul Integr Comp Physiol 296:R1473, doi 10.1152/ajpregu.91008.2008",
  "hypocapnia causes cerebral vasoconstriction, which reduces CBF"),
 ("minute", "the most dangerous minute", "the first",
  "Barwood et al. 2018, Front Psychol 9:510, doi 10.3389/fpsyg.2018.00510",
  "first minute of immersion is the most life-threatening as it is when the CSR peaks (Tipton, 1989)"),
 ("before", "cold shock kills before hypothermia", "long before general hypothermia",
  "Tipton 1989, Clin Sci 77:581, doi 10.1042/cs0770581",
  "It is concluded that the cold-shock response can result in the death or serious incapacitation of an individual long before general hypothermia develops. As such, this response is probably responsible for the majority of annual open-water immersion deaths."),
 ("core", "how slowly the deep body cools", "2 to 4 degrees C an hour in water of 0 to 5 degrees C",
  "Hawley et al. 2024, Wilderness Environ Med 35:450, doi 10.1177/10806032241272127",
  "cold water (eg, 0-5\u00b0C) immersion is expected to drop core temperature by 2 to 4\u00b0C/h"),
 ("who2", "the second study", "9 volunteers, four women, 0 degrees C, 60 seconds, coached", M08,
  "nine volunteers (four women) who were lowered into a 0 degrees C immersion tank for 60 s."),
 ("coach", "what the second study tested", "instruction to hold back the breathing response", M08,
  "This study examines whether thorough instruction enables non-habituated persons to attenuate the ventilatory component of cold-shock response."),
 ("heart2", "heart rate, second study", "95 to 126 beats a minute", M08,
  "heart rate increased significantly from 95 +/- 8 to 126 +/- 7 bpm (mean +/- SEM)"),
 ("flow2", "brain blood flow, second study", "down 7 +/- 4 percent, not significant; brief low of 21 percent", M08,
  "CBFV was insignificantly reduced by 7 +/- 4% during immersion with a brief nadir of 21 +/- 4%."),
 ("breath2", "breathing, second study", "12 to 21 breaths a minute", M08,
  "respiratory rate (from 12 +/- 3 to 21 +/- 5"),
 ("mild10", "milder water, 10 degrees C", "about 20 percent, 32 swimmers",
  "Button et al. 2015, Physiol Behav 138:254, doi 10.1016/j.physbeh.2014.10.024",
  "MCAv down ~20 +/- 11%, respiratory frequency increased to 58 +/- 18"),
 ("mild12", "milder water, 12 degrees C", "about 6 percent in the first minute, 17 people",
  "Barwood et al. 2016, Physiol Behav 154:83, doi 10.1016/j.physbeh.2015.11.017",
  "MCAv was significantly reduced in CWI-Rest (-6 (9)%; 1st minute of immersion) but was offset by leg only exercise immediately on cold water entry"),
 ("habit", "practice", "six 3-minute dips; breathing in the first 30 s fell from 47 to 24 breaths a minute, still lower after seven months; 8 men",
  "Tipton et al. 2000, Eur J Appl Physiol 83:17, doi 10.1007/s004210000255",
  "respiratory frequency (47 to 24 breaths x min(-1)) ... during the first 30 s ... Seven months later these responses were still significantly reduced compared to day 1."),
 ("habit2", "practice, all studies pooled", "8 breaths a minute fewer on average (12 groups)",
  "Barwood et al. 2024, J Therm Biol 119:103775, doi 10.1016/j.jtherbio.2023.103775",
  "\u0394f_R_ -8 (7) br. min^-1^ (d: -0.78)"),
 ("early", "the two men who nearly fainted", "taken out of the water before the end; neither passed out", M07 + " (full text, author copy)",
  "were removed from the water before the experiment's end; loss of consciousness did not occur"),
 ("instant", "how fast the flow drops", "at once", M07 + " (full text)",
  "The instant drop in MCA Vmean on immersion also argues against a pronounced BP rise."),
 ("hypo30", "when hypothermia becomes possible", "not for at least 30 minutes in adults",
  "Tipton et al. 2017, Exp Physiol 102(11):1335, doi 10.1113/EP086283",
  "Even in ice-cold water, the possibility of hypothermia does not arise for at least 30 minutes in adults."),
 ("kayak", "a person who cooled much faster", "10.6 degrees C an hour in 3 degrees C water",
  "Hawley et al. 2024, Wilderness Environ Med 35:450, doi 10.1177/10806032241272127",
  "a rectal temperature of 22.9\u00b0C following a 50-min immersion in 3\u00b0C water with an estimated core temperature cooling rate of 10.6\u00b0C/h"),
 ("rhythm", "the other danger", "heart rhythm problems",
  "Tipton et al. 2017, Exp Physiol 102(11):1335, doi 10.1113/EP086283",
  "a larger number of deaths than once thought may be due to arrhythmias initiated on immersion"),
 ("before26", "cold shock and hypothermia", "cold shock can kill before the deep body starts to cool (2026 review)",
  "Leuci et al. 2026, J Appl Physiol 141(3):760, doi 10.1152/japplphysiol.00578.2026",
  "The cold shock response, triggered within seconds of immersion, can cause death through aspiration, hypocapnia-induced cerebral hypoperfusion, and cardiac arrhythmia before core temperature begins to fall"),
 ("vol2", "size of each breath, second study", "1022 to 1992 ml, almost doubled", M08, "tidal volume (1022 +/- 142 to 1992 +/- 253 ml)"),
 ("hold", "could they control it", "yes, in this study", M08,
  "subjects were able to suppress reflex hyperventilation following ice-water immersion"),
 ("chain26", "is the chain still current", "yes (2026 review)",
  "Vrdoljak et al. 2026, Exp Physiol 111(11):5010, doi 10.1113/EP093359",
  "In contrast to hypoxia, heat- or cold-induced hyperventilation and related hypocapnic-induced vasoconstriction, marked reductions in CBF and CD_O_2__ can occur. In the cold, however, the reductions in CBF seem to be partly compensated by elevations in blood pressure and haemoconcentration."),
 ("benefit", "do plunges make you healthier", "not settled; 11 randomized trials, 3,177 people, 3,018 of them in one trial",
  "Cain et al. 2025, PLoS One 20:e0317615, doi 10.1371/journal.pone.0317615",
  "Eleven studies were included, comprising 3177 total participants; the current evidence base is constrained by few RCTs, small sample sizes, and a lack of diversity in study populations"),
 ("mood", "mood and stress", "13 studies, evidence limited",
  "Ngandeu Schepanski et al. 2026, Front Physiol 17:1926423, doi 10.3389/fphys.2026.1926423",
  "The evidence remains limited, heterogeneous, and at substantial risk of bias"),
]
CALC = [
 ("deep", "2292/883", 2.5, 2.7, "each breath 2.6 times as big: 'more than twice as deep'"),
 ("rate", "38/16", 2.3, 2.4, "breaths a minute, 2.4 times as many"),
 ("liters0", "883/1000", 0.85, 0.95, "0.9 liters a breath, rounded"),
 ("liters1", "2292/1000", 2.25, 2.35, "2.3 liters a breath, rounded"),
 ("twice", "60/30", 2, 2, "60 seconds is twice as long as 30"),
 ("deep2", "1992/1022", 1.9, 2, "second study: each breath still almost doubled"),
 ("cool", "4/3600*30", 0.03, 0.04, "deep body cooling in 30 seconds at the fast end of 2 to 4 C an hour: barely changes"),
 ("small", "(3177-3018)/10", 15.8, 16, "people per trial in the other ten trials of the 2025 review: 'most of them small'"),
 ("cool2", "10.6/3600*30", 0.08, 0.09, "even the fastest cooling moves the deep body by less than a tenth of a degree in 30 seconds"),
 ("fahr", "0*9/5+32", 32, 32, "0 C is 32 F"),
 ("fahr37", "37*9/5+32", 98.6, 98.6001, "37 C is 98.6 F"),
]
ALLOWED = [
 (100, "the starting level, before the water"), (37, "normal deep body temperature in degrees C"),
 (1, "step number"), (2, "step number; the 2 in CO2; two studies"), (3, "step number"), (4, "step number"),
 (2025, "year of the review"), (2.1, "licence version"), (0.9, "883 ml rounded to 0.9 liters"), (2.3, "2292 ml rounded to 2.3 liters"),
]

SOURCES = [
 "Mantoni et al. 2007, Aviat Space Environ Med 78:374. https://pubmed.ncbi.nlm.nih.gov/17484338/",
 "Mantoni et al. 2008, Aviat Space Environ Med 79:765. https://doi.org/10.3357/asem.2216.2008",
 "Vrdoljak et al. 2026, Exp Physiol. https://doi.org/10.1113/EP093359",
 "Datta & Tipton 2006, J Appl Physiol. https://doi.org/10.1152/japplphysiol.01201.2005",
 "Ainslie & Duffin 2009, Am J Physiol. https://doi.org/10.1152/ajpregu.91008.2008",
 "Tipton 1989, Clin Sci. https://doi.org/10.1042/cs0770581",
 "Barwood et al. 2018, Front Psychol. https://doi.org/10.3389/fpsyg.2018.00510",
 "Leuci et al. 2026, J Appl Physiol. https://doi.org/10.1152/japplphysiol.00578.2026",
 "Hawley et al. 2024, Wilderness Environ Med. https://doi.org/10.1177/10806032241272127",
 "Button et al. 2015, Physiol Behav. https://doi.org/10.1016/j.physbeh.2014.10.024",
 "Barwood et al. 2016, Physiol Behav. https://doi.org/10.1016/j.physbeh.2015.11.017",
 "Tipton et al. 2000, Eur J Appl Physiol. https://doi.org/10.1007/s004210000255",
 "Barwood et al. 2024, J Therm Biol. https://doi.org/10.1016/j.jtherbio.2023.103775",
 "Tipton et al. 2017, Exp Physiol. https://doi.org/10.1113/EP086283",
 "Cain et al. 2025, PLoS One. https://doi.org/10.1371/journal.pone.0317615",
 "Ngandeu Schepanski et al. 2026, Front Physiol. https://doi.org/10.3389/fphys.2026.1926423",
]
DESC = """Researchers in Copenhagen lowered 13 men into ice water for 30 seconds and measured the blood on its way to their brains. On average, the flow fell by 43%. Two of the men showed signs they were about to faint and were taken out of the water early (neither passed out). The cause wasn't freezing. It was their own breathing.

The chain, step by step:
1. Sudden cold on the skin sets off a reflex called cold shock: a gasp, fast breathing and a racing heart.
2. Breathing went from 16 to 38 breaths a minute, and each breath from about 0.9 to 2.3 liters.
3. That flushes out carbon dioxide.
4. Low carbon dioxide makes the brain's arteries tighten, so less blood gets through, right when the heart goes from 74 to 107 beats a minute.

Then the same team coached 9 volunteers to control their breathing. In water just as cold, for 60 seconds, their breathing still sped up (12 to 21 breaths a minute), each breath still almost doubled, and their hearts still raced (95 to 126 beats a minute), but brain blood flow fell by only 7% on average, too small to be statistically significant, with a brief dip of 21%.

New Year's Day ice plunge: are you IN or OUT? 👇

What to know about the evidence:
• "Blood flow" here is the speed of blood in one main brain artery, the usual stand-in.
• These are two small, separate lab studies, not one head-to-head test. The first paper doesn't say whether its 43% is an average over the dip or the lowest point.
• A 2026 review (Vrdoljak) still describes the same chain.
• Smaller drops were measured in milder water: about 20% right after entering 10 °C water (while treading water), about 6% over the first minute at 12 °C (while staying still).
• How much people can control their breathing is debated: a 2006 review (Datta & Tipton) says the breathing response to sudden cold overrides conscious control, while the second study here reports that instructed volunteers could hold it back, at least in part.
• The body can adapt: after six 3-minute dips, 8 men's breathing in the first 30 seconds of cold water fell from 47 to 24 breaths a minute, and it was still lower seven months later. A 2024 pooled analysis (Barwood) found a smaller average drop: 8 breaths a minute.
• Cold shock comes long before hypothermia: a 2026 review (Leuci) says it can kill before the deep body even starts to cool. In 0-5 °C water the deep body is expected to cool by 2 to 4 °C an hour, but one kayaker in 3 °C water cooled by an estimated 10.6 °C an hour.
• Breathing isn't the only danger: a 2017 review (Tipton) says heart rhythm problems set off by the plunge may explain more deaths than once thought.
• Whether cold plunges make you healthier isn't settled: a 2025 review (Cain) found only 11 randomized trials, most of them small, and a 2026 review of 13 studies on mood and stress (Ngandeu Schepanski) called the evidence "limited".

#shorts #coldplunge #polarplunge #icebath #coldwater #brain #newyear #science #anatomy #bodyscope

Sources:
""" + "\n".join(SOURCES) + """

3D anatomy: BodyParts3D, The Database Center for Life Science, CC BY-SA 2.1 Japan. The arteries over the brain, the nerve signals and the water are drawn illustrations, and one fold of the frontal lobe that the atlas lacks was filled in. This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""

spec = {
 "slug": "2026-12-31-ice-water-first-minute",
 "topic": "What a cold plunge does to your brain and body in the first 30 seconds (Claude's pick)",
 "renderer": "web3d (three.js + Canvas 2D in headless Chromium; no Blender)",
 "format": {"kind": "short", "width": 1080, "height": 1920, "fps": 30, "min_s": 61, "max_s": 75},
 "tail": 1.6,
 "using_vidiq": "keyword research only: 'cold plunge' 112,180 searches a month (47,247 in the US), competition 58; 'cold plunge benefits' 8,264",
 "voice": "Kokoro am_puck",
 "sentences": [{"scene": a, "kind": b, "say": c, **({"captions": d} if d else {})} for a, b, c, d in S],
 "cap_map": CAP_MAP,
 "facts": [{"id": a, "what": b, "value": c, "source": d, "quote": e} for a, b, c, d, e in F],
 "calc": [{"id": a, "expr": b, "between": [lo, hi], "why": w} for a, b, lo, hi, w in CALC],
 "allowed_numbers": [{"n": n, "why": w} for n, w in ALLOWED],
 "atlas": "BodyParts3D 3.0 STL (The Database Center for Life Science, CC BY-SA 2.1 Japan): skin, skeleton, lungs, heart, great vessels, brain. Brain arteries, nerve signals, CO2 and water are drawn and marked ILLUSTRATION. The inferior frontal gyrus is missing from the atlas and is rebuilt from its white matter (fill_cortex.py).",
 "thumbnail": {"size": [1080, 1920], "text": ["WHAT ICE WATER", "DOES TO", "YOUR BRAIN", "IN 30 SECONDS"]},
 "metadata": {
  "title": "What Does an Ice-Cold Plunge Do to Your Brain in 30 Seconds? 🧊🧠",
  "description": DESC,
  "tags": ["cold plunge", "ice bath", "polar plunge", "new year's day plunge", "cold shock response", "ice water",
           "brain blood flow", "cold water immersion", "hyperventilation", "what happens to your body", "how the body works",
           "human anatomy", "3d anatomy", "science shorts", "bodyscope"],
  "pinned_comment": "New Year's Day ice plunge: are you IN or OUT? 👇",
 },
}
(EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
(EP / "copy-exact.json").write_text(json.dumps({"text": DESC, "title": spec["metadata"]["title"], "tags": spec["metadata"]["tags"],
                                                "pinned_comment": spec["metadata"]["pinned_comment"]}, indent=1, ensure_ascii=False))
print("spec.json written:", len(S), "sentences,", sum(len(x[2].split()) for x in S), "words; description", len(DESC.encode()), "bytes")
