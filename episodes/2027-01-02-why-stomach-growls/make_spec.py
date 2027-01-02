"""Builds spec.json for the Short "Why Does Your Stomach Growl? It's Running a Cleaning Cycle".

    python3 episodes/2027-01-02-why-stomach-growls/make_spec.py

Every number that is spoken, drawn or written comes from facts[] (quoted in research/quotes.md) or from calc[]
(arithmetic done here and checked by the lint).
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------- the script
# scene, what the voice says, the captions ("two to four | *key* words"), seconds of silence after it
S = [
 ("hook", "Hear that? Your stomach isn't just hungry. It's cleaning itself.",
  "*Hear that?* | Your *stomach* | isn't just hungry. | It's *cleaning itself.*", .15),
 ("timer", "It runs on a timer, and right now you're somewhere on it. Let's find out where.",
  "It runs on | a *timer,* | and *right now* | you're somewhere | *on it.* | Let's find out | *where.*", .25),
 ("bite", "Take a bite, and the cleaning stops. For the next few hours, your stomach grinds and empties.",
  "Take *a bite,* | and the cleaning | *stops.* | For the next | *few hours,* | your stomach | *grinds and empties.*", .12),
 ("motilin", "Around hour four, it's nearly empty, and a hormone called motilin calls in the cleaners.",
  "Around *hour 4,* | it's *nearly empty,* | and a hormone | called *motilin* | calls in | *the cleaners.*", .12),
 ("clench", "Your stomach clenches hard, about three times a minute, and shoves the leftovers out.",
  "Your stomach | *clenches hard,* | about *3 times* | a minute, | and shoves | the *leftovers out.*", .12),
 ("roll", "Then the squeeze rolls on, down through your small intestine.",
  "Then *the squeeze* | *rolls on,* | down through your | *small intestine.*", .2),
 ("noise", "So why the noise? Gas. Pushed through liquid, bubbles wobble, and ring like tiny bells.",
  "So *why* | the *noise?* | *Gas.* | Pushed through liquid, | *bubbles wobble,* | and *ring* | like tiny bells.", .15),
 ("pitch", "Small ones sing high. Big ones go low.",
  "*Small* ones | sing *high.* | *Big* ones | go *low.*", .9),
 ("loud", "Scientists put microphones on fasting bellies. During the wave, they made about twice as much sound.",
  "Scientists put | *microphones* | on *fasting bellies.* | During *the wave,* | they made about | *twice* as much | *sound.*", .15),
 ("hunger", "Now the strange part. That wave can make you hungry. In one study, hunger more than doubled.",
  "Now the | *strange part.* | That wave can | *make you hungry.* | In one study, | *hunger* more than | *doubled.*", .12),
 ("fade", "Then it passes, and hunger can ease until the next wave.",
  "Then *it passes,* | and hunger | can *ease* | until the | *next wave.*", .12),
 ("again", "Roughly two hours later, it starts again.",
  "Roughly *2 hours* | later, | it *starts again.*", .15),
 ("after", "A growl right after lunch? That's food on the move, not the cleaners.",
  "A growl right | *after lunch?* | That's *food* | *on the move,* | not the cleaners.", .2),
 ("ask", "So, are you under four hours, or over? Comment under, or over.",
  "So, are you | under *4 hours,* | or *over?* | Comment *under,* | or *over.*", .15),
 ("card", "Follow BodyScope for more.",
  "Follow *BodyScope* | for more.", 0),
]
PHON = {"motilin": ("mˈoʊɾɪlˌɪn", "moʊtˈɪlɪn")}      # said as in Merriam-Webster: mo-TIL-in
CAP_MAP = {"4": "four", "3": "three", "2": "two"}

# ----------------------------------------------------------------------------- the evidence
TAC = "Tack et al. 2021, United European Gastroenterol J 9(6):727-34, doi 10.1002/ueg2.12097"
GUT = "Tack et al. 2016, Gut 65(2):214-24, doi 10.1136/gutjnl-2014-308472"
TOM = "Tomomasa et al. 1999, Am J Gastroenterol 94(2):374-81, doi 10.1111/j.1572-0241.1999.00862.x"
DU = "Du et al. 2018, Sensors 18(12):4240, doi 10.3390/s18124240"
LIU = "Liu et al. 2010, Chin J Physiol 53(4):245-53, doi 10.4077/cjp.2010.amk055"
CAS = "Cassilly et al. 2008, Neurogastroenterol Motil 20(4):311-9, doi 10.1111/j.1365-2982.2007.01061.x"
TOU = "Tougas et al. 2000, Am J Gastroenterol 95(6):1456-62, doi 10.1111/j.1572-0241.2000.02076.x"
DEL = "Deloose et al. 2012, Nat Rev Gastroenterol Hepatol 9(5):271-85, doi 10.1038/nrgastro.2012.57"
POL = "Politzer et al. 1976, Gastroenterology 71(2):282-5, PubMed 939390"
F = [
 ("house", "what the wave does", "housekeeping", DU,
  "The MMC is a cyclic, recurring motility pattern that occurs in the stomach and small bowel during fasting. It has a housekeeping role, ensuring contents move forward through the gastrointestinal tract."),
 ("house2", "the same, and its link to hunger", "housekeeper of the gut", "Deloose & Tack 2016, Am J Physiol Gastrointest Liver Physiol 310(4):G228-33, doi 10.1152/ajpgi.00212.2015",
  "Historically this pattern was designated to be the housekeeper of the gut since disturbances in the pattern were associated with small intestinal bacterial overgrowth"),
 ("fed", "eating stops it", "interrupted by feeding", DEL,
  "a cyclic, recurring motility pattern that occurs in the stomach and small bowel during fasting; it is interrupted by feeding."),
 ("four", "when the first cleaning wave comes after a meal", "239 minutes (standard error 23), 15 healthy people", CAS,
  "SmartPill gastric residence time (261 +/- 22 min) correlated strongly with time to the first phase III MMC (239 +/- 23 min; r = 0.813; P < 0.01)"),
 ("empty", "what is left in the stomach after a low fat meal", "median 69% at 1 hour, 24% at 2 hours, 1.2% at 4 hours, 123 volunteers", TOU,
  "Median values (95th percentile) for percent gastric retention at 60, 120, and 240 min were 69% (90%), 24% (60%) and 1.2% (10%) respectively."),
 ("big", "bigger meals take longer", "digesting pattern 168 minutes after 220 kcal, 305 after 440, 398 after 1,100; eight healthy men", "von Schönfeld et al. 1997, Gut 40(5):614-8, doi 10.1136/gut.40.5.614",
  "Apart from two versus three portions (440 kcal v 660 kcal), postprandial motor activity was significantly prolonged by each 220 kcal increase in the caloric load of the lunch (168 (SEM 14), 305 (22), 298 (23), 368 (36), and 398 (38) min)"),
 ("solid", "what leaves with the wave", "things that don't digest", CAS,
  "The non-digestible SmartPill given with a meal primarily empties from the stomach with the return of phase III MMCs occurring after emptying the solid-phase meal."),
 ("motilin", "what calls the wave", "motilin", TAC,
  "The main hormone involved in the regulation of the MMC is motilin, a peptide hormone produced in the small intestine. Plasma motilin levels fluctuate in accordance with the phases of the MMC and reach a peak before the occurrence of a Phase III with gastric, but not with small intestinal onset."),
 ("three", "how the stomach squeezes", "three a minute for at least 3 minutes; then 11 a minute in the duodenum", TAC,
  "Gastric phase III is characterized by at least 3 min of high amplitude (>50 mm Hg) antral contractions at the maximum rate of three per minute, which is followed by Phase 1 motor quiescence and propagates to a duodenal Phase 3 (11 contractions per minute for at least 3 min)."),
 ("cycle", "how often it comes back", "about 130 minutes", TAC,
  "Phase I will start immediately after Phase III has stopped and this cycle will continue at intervals of approximately 130 min until the next meal is consumed."),
 ("cycle2", "the same, second source", "80 to 150 minutes", DU, "The MMC repeats every 80 to 150 min"),
 ("bubble", "what makes the sound", "oscillating gas bubbles, radius 1.5 to 7.2 mm, 258.3 to 1,078 Hz; 24 sounds", LIU,
  "Freely oscillating bubbles were demonstrated clearly in both groups. Bubble radii ranged from 1.5 to 7.2 mm and frequencies from 258.3 to 1,078 Hz. The bubble frequency correlated inversely with the radius (P < 0.01)."),
 ("sound", "how much sound in each phase", "upper belly 59.0, 95.5, 132.8; lower belly 98.1, 127.4, 188.5 mV a minute", TOM,
  "The sound indices in the upper and lower abdomen were 59.0+/-24.8 and 98.1+/-21.6 mV/min in phase 1, 95.5+/-27.9 and 127.4+/-34.9 mV/min in phase 2, and 132.8+/-12.4 and 188.5+/-73.4 mV/min in phase 3, respectively."),
 ("gas", "why the wave is louder", "perhaps because the stomach pushes gas on", TOM,
  "suggest that antral contractions increase gastrointestinal sounds, perhaps by supplying gas into the intestine."),
 ("site", "where the sounds come from", "stomach first, then colon, then small bowel; 11 volunteers", POL,
  "It is concluded that the stomach is the most active site of production of bowel sounds, followed by the colon and then the small bowel"),
 ("hunger", "hunger scores in the quiet phase and during the stomach's wave", "27.4 and 62.5", GUT,
  "mean hunger ratings during a gastric (62.5+/-7.5) but not a duodenal (40.4+/-5.4) phase III were higher (p<0.0005) than during phase I (27.4+/-4.7) and phase II (37+/-4.5)."),
 ("signal", "the wave as a hunger signal", "hunger signal", GUT, "Motilin-induced gastric phase III is a hunger signal from GIT in man."),
 ("peaks", "hunger comes in peaks", "peaks with the stomach's wave", TAC, "Peaks of hunger coincide with gastric Phase III of the migrating motor complex"),
 ("meal", "sounds after a meal", "the cleaning pattern disappears, the sounds don't; one volunteer, 7.12 to 45.88 sounds a minute on the lower belly", DU,
  "During these four hours, the clear pattern disappears as the MMC is interrupted by food consumption, as expected. In addition, the sound index was much larger than under the fasting state."),
 ("people", "how different people are", "about 300 to more than 5,000 sounds in two hours, ten volunteers", DU,
  "Some participants had more than 5000 BS for two hours, corresponding to 0.7 BS every second, while some only had 300 for two hours"),
]
CALC = [
 ("h4", "239/60", 3.9, 4.1, "239 minutes is about four hours"),
 ("m3", "168/60", 2.7, 3.0, "168 minutes is about 3 hours"),
 ("m6", "398/60", 6.5, 6.7, "398 minutes is more than 6 hours"),
 ("h2", "130/60", 2.0, 2.3, "130 minutes is roughly two hours"),
 ("upper", "132.8/59.0", 2.2, 2.3, "upper belly: about twice as much sound (2.25 times)"),
 ("lower", "188.5/98.1", 1.9, 2.0, "lower belly: about twice as much sound (1.92 times)"),
 ("hung", "62.5/27.4", 2.2, 2.4, "hunger more than doubled (2.28 times)"),
 ("next", "4+2", 6, 6, "the clock on screen: the next wave around hour six"),
 ("next2", "4+2+2", 8, 8, "the clock on screen: and around hour eight"),
]
ALLOWED = [
 (0, "the start of the clock, your last bite"), (1, "hour mark on the clock"), (2, "hour mark on the clock"), (3, "hour mark on the clock; list number"), (8, "men in von Schonfeld 1997"), (1997, "year of a paper"), (5, "hour mark on the clock"),
 (7, "hour mark on the clock"), (69, "percent of the meal left after 1 hour, Tougas 2000"), (2.1, "licence version"), (4, "list number"),
 (2021, "year of a paper"), (2016, "year of a paper"), (1999, "year of a paper"), (2018, "year of a paper"), (2010, "year of a paper"),
]
SOURCES = [
 "Cassilly et al. 2008, Neurogastroenterol Motil. https://doi.org/10.1111/j.1365-2982.2007.01061.x",
 "Tougas et al. 2000, Am J Gastroenterol. https://doi.org/10.1111/j.1572-0241.2000.02076.x",
 "von Schönfeld et al. 1997, Gut. https://doi.org/10.1136/gut.40.5.614",
 "Tack et al. 2021, United European Gastroenterol J. https://doi.org/10.1002/ueg2.12097",
 "Tack et al. 2016, Gut. https://doi.org/10.1136/gutjnl-2014-308472",
 "Tomomasa et al. 1999, Am J Gastroenterol. https://doi.org/10.1111/j.1572-0241.1999.00862.x",
 "Liu et al. 2010, Chin J Physiol. https://doi.org/10.4077/cjp.2010.amk055",
 "Du et al. 2018, Sensors. https://doi.org/10.3390/s18124240",
 "Deloose et al. 2012, Nat Rev Gastroenterol Hepatol. https://doi.org/10.1038/nrgastro.2012.57",
 "Politzer et al. 1976, Gastroenterology. https://pubmed.ncbi.nlm.nih.gov/939390/",
]
DESC = """Why does your stomach growl? Between meals, your gut runs a cleaning cycle, and you can hear it.

WHERE ARE YOU ON THE CLOCK?
• Hour 0, your last bite: eating switches the cleaning off. Your stomach grinds the food and empties it bit by bit.
• Around hour 4: in 15 healthy people, the first cleaning wave came on average 239 minutes after a meal. In another study, a typical stomach was almost empty 4 hours after a light meal (about 1% left). Bigger meals take longer: in 8 healthy men, a 220 calorie lunch kept the small bowel in its digesting pattern for about 3 hours, and 1,100 calories for more than 6.
• After that: the cycle repeats roughly every 2 hours (papers say about 130 minutes, or 80 to 150) until you eat again.

WHAT THE WAVE DOES
The stomach squeezes hard, up to 3 times a minute, for at least a few minutes, and pushes out what is left, even bigger things that don't digest. Then the squeezing moves on into the small intestine. Scientists call it the migrating motor complex. Motilin, a hormone from the small intestine, peaks just before a wave that starts in the stomach. Some waves start lower down, in the intestine.

WHY IT MAKES NOISE
Gas bubbles in liquid can wobble and ring. Scientists think that may be a main source of the sound. Filmed inside people, small bubbles rang high and big ones rang low. In fasting volunteers, the belly made about twice as much sound during the wave as in the quiet phase. The sounds come from the stomach and from the bowel. How noisy a belly is varies a lot: ten people who had skipped breakfast made from about 300 to more than 5,000 sounds in two hours.

WHY YOU FEEL HUNGRY
In fasting volunteers, hunger scores averaged 62.5 during a wave that started in the stomach and 27.4 in the quiet phase. Hunger can ease between waves, but that does not mean your body needs no food.

AFTER A MEAL
Your belly can make plenty of noise then too, but the cleaning pattern is switched off.

Under 4 hours since your last bite, or over? Comment UNDER or OVER 👇

#shorts #stomachgrowling #stomach #digestion #guthealth #hunger #anatomy #humanbody #science #bodyscope

Sources (found through PubMed):
""" + "\n".join(SOURCES) + """

3D anatomy: BodyParts3D, The Database Center for Life Science, CC BY-SA 2.1 Japan. The food, gas, bubbles, hormone dots and the see-through piece of bowel are drawn illustrations. The wave is sped up and its path is simplified. The belly sounds are computer-made. This video is shared under CC BY-SA 4.0.

Education only. Not medical advice."""

spec = {
 "slug": EP.name,
 "topic": "Why your stomach growls: the cleaning wave between meals, and where you are on its clock (Claude's pick)",
 "renderer": "web3d (three.js + Canvas 2D in headless Chromium; no Blender)",
 "format": {"kind": "short", "width": 1080, "height": 1920, "fps": 30, "min_s": 61, "max_s": 75},
 "lead": 1.25, "tail": 1.6,
 "using_vidiq": "keyword research only: 'stomach growling' 83,229 searches a month (US 43%, up 81%, competition 52), 'growling stomach' 80,657 (44), 'stomach noises' 13,686 (up 116.9%, 32)",
 "voice": "Kokoro am_puck",
 "sentences": [{"scene": a, "kind": "normal", "say": b, **({"captions": c} if c else {}), "pause_after": p, **({"phonemes": [list(PHON[a])]} if a in PHON else {})} for a, b, c, p in S],
 "cap_map": CAP_MAP,
 "facts": [{"id": a, "what": b, "value": c, "source": d, "quote": e} for a, b, c, d, e in F],
 "calc": [{"id": a, "expr": b, "between": [lo, hi], "why": w} for a, b, lo, hi, w in CALC],
 "allowed_numbers": [{"n": n, "why": w} for n, w in ALLOWED],
 "atlas": "BodyParts3D 3.0 STL (The Database Center for Life Science, CC BY-SA 2.1 Japan): skin, ribs, spine, lungs, heart, great vessels, diaphragm, liver, esophagus, stomach, small and large intestine, brain. Food, gas, bubbles, hormone dots and the see-through bowel are drawn (scene/main.js) and marked ILLUSTRATION.",
 "thumbnail": {"size": [1080, 1920], "text": ["WHY DOES YOUR", "STOMACH", "GROWL?", "IT'S CLEANING"]},
 "metadata": {
  "title": "Why Does Your Stomach Growl? It's Running a Cleaning Cycle 🧹",
  "description": DESC,
  "tags": ["stomach growling", "why does my stomach growl", "growling stomach", "stomach noises", "stomach rumbling", "what causes stomach growling", "hunger",
           "migrating motor complex", "motilin", "digestion", "how the body works", "human anatomy", "3d anatomy", "science shorts", "bodyscope"],
  "pinned_comment": "Right now, are you UNDER or OVER 4 hours since your last bite? One word 👇",
 },
}
if __name__ == "__main__":
    (EP / "spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    (EP / "copy-exact.json").write_text(json.dumps({"text": DESC, "title": spec["metadata"]["title"], "tags": spec["metadata"]["tags"],
                                                    "pinned_comment": spec["metadata"]["pinned_comment"]}, indent=1, ensure_ascii=False))
    by = {}
    for a, b, c, d, e in F:
        by.setdefault(d, []).append((b, c, e))
    (EP / "research" / "quotes.md").write_text("# Quotes (papers opened through the PubMed connector on January 2, 2027)\n\nThe exact words behind every claim. `facts[]` in spec.json uses the same lines.\n\n"
        + "\n\n".join(f"**{d}**\n" + "\n".join(f"- {b} ({c}): \"{e}\"" for b, c, e in v) for d, v in by.items()) + "\n")
    print("spec.json written:", len(S), "sentences,", sum(len(x[1].split()) for x in S), "words; description", len(DESC.encode()), "bytes")
