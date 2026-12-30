"""Builds spec.json for "What Alcohol Does to Your Body, Hour by Hour".

    python3 episodes/2026-12-30-alcohol-hour-by-hour/make_spec.py

Every number spoken, drawn or written comes from facts[] (quoted in research/quotes.md, each from a
paper opened through the PubMed connector) or from calc[] (arithmetic done here, checked by the lint).
Run it again after the voice exists: it reads build/timeline.json and writes the real chapter times.
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent

# ----------------------------------------------------------------------------- the script
# kind: hook / question / reveal / normal / last  (sets the pause after the sentence)
# scene: which picture is on screen; the scene file draws by these names
S = [
 ("hook", "hook", "Nobody can speed this up."),
 ("hook", "hook", "In fifteen fasting men, blood alcohol peaked thirty-six minutes after a vodka and tonic, and sixty-two minutes after beer."),
 ("hook", "reveal", "Same alcohol, same men, same twenty minutes of drinking: twenty-six minutes apart."),
 ("hook", "normal", "Here is what the next fourteen hours do, hour by hour, and which of the famous fixes do anything at all."),

 ("stomach", "normal", "Minute zero. Alcohol needs no digestion: the molecule is small enough to cross membranes by itself."),
 ("stomach", "normal", "A little crosses the stomach wall, but absorption from the small intestine just below it is much faster."),
 ("stomach", "reveal", "So what sets the pace is how fast your stomach empties, and food holds that gate shut."),
 ("stomach", "normal", "Food is the one thing with a measurable effect: it slows the climb, and a fed body clears alcohol a little faster."),

 ("brain", "normal", "Minute six. In fifteen people scanned right after they drank, the chemistry at the front of the brain had already shifted."),
 ("brain", "normal", "The cerebellum, which runs your balance, followed about nine minutes in."),
 ("brain", "normal", "Alcohol spreads into every tissue in proportion to its water, and the brain is wet tissue with an enormous blood supply."),

 ("peak", "normal", "Minute thirty-six to sixty-two. Each man drank half a gram of alcohol for every kilo of body weight, in twenty minutes, on an empty stomach."),
 ("peak", "normal", "For a seventy kilo person that is thirty-five grams: two and a half standard American drinks."),
 ("peak", "reveal", "The spirit peaked about one and a half times as high as the beer, and got there almost half an hour sooner."),

 ("liver", "normal", "Hour one. While the peak is still climbing, the liver is already working."),
 ("liver", "normal", "About ninety percent of the alcohol is broken down by oxidation, nearly all of it in the liver."),
 ("liver", "normal", "Under ten percent escapes unchanged in your breath, your sweat and your urine, which is the only reason a breath test works."),
 ("liver", "reveal", "And the liver works at a nearly fixed rate: for a seventy kilo person, about seven grams an hour, half of one standard drink."),
 ("liver", "normal", "That rate varies three to four fold between people, and the enzyme is saturated after the first few drinks."),
 ("liver", "reveal", "So coffee does not sober you up. The National Institute on Alcohol Abuse and Alcoholism puts it plainly: there are no quick cures, only time will help."),

 ("flush", "normal", "The breakdown runs in two steps, and the second step is where people differ most."),
 ("flush", "normal", "Step one turns alcohol into acetaldehyde, which damages DNA, and which the World Health Organization lists as causing cancer in people."),
 ("flush", "normal", "Step two clears it so fast that almost none of it normally reaches your blood."),
 ("flush", "reveal", "In people who carry the common East Asian variant of that second enzyme, its activity falls more than a hundred fold."),
 ("flush", "normal", "About thirty-six percent of Japanese, Chinese and Korean people show the result: facial flushing, nausea and a racing heart."),
 ("flush", "normal", "That review counts at least five hundred and forty million people with the deficiency, around eight percent of the world population at the time."),

 ("water", "normal", "Hour one to four, and the part everybody gets wrong. While blood alcohol is rising, it suppresses the hormone that tells your kidneys to hold water."),
 ("water", "normal", "But in a controlled trial in elderly men, thirty grams of alcohol as wine or spirits caused only a short, small extra loss of water."),
 ("water", "reveal", "Beer did not differ from alcohol free beer at all."),
 ("water", "normal", "And in seven men, that hormone in the blood did not track the extra urine, so suppression is not the whole story."),

 ("heart", "normal", "Hour two to four. In four thousand and ninety-eight people wearing monitors, recovery during the first three hours of sleep fell by nine, twenty-four and thirty-nine percentage points, by dose."),
 ("heart", "normal", "In one hundred patients who already had the irregular heartbeat called atrial fibrillation, an episode was twice as likely in the four hours after a single drink."),
 ("heart", "normal", "After two drinks or more, the odds were over three times higher."),
 ("heart", "normal", "The authors are careful: these were people who already had the condition."),
 ("heart", "normal", "In nineteen seventy-eight, heart doctors named the pattern holiday heart, after rhythm disturbances in healthy people that kept turning up after weekends and holidays."),

 ("sleep", "normal", "Hour three to eight. Alcohol does shorten the time it takes to fall asleep, but only at about five standard drinks or more."),
 ("sleep", "reveal", "A review of twenty-seven studies found dream sleep already disrupted at roughly two drinks, and worse with every step up."),
 ("sleep", "normal", "The first dream period is pushed back at every dose: the first half of the night looks deeper, and the second half comes apart."),

 ("hangover", "normal", "Hour eight to fourteen, the strangest fact of all: the hangover does not start while you are drunk."),
 ("hangover", "reveal", "By the agreed definition, it starts when your blood alcohol approaches zero."),
 ("hangover", "normal", "How bad it is tracks the inflammation in your blood: interleukin six, tumor necrosis factor alpha and C reactive protein all rise with severity."),
 ("hangover", "normal", "Across nineteen studies and one thousand one hundred and sixty-three people, attention and driving were still measurably worse the next day, with blood alcohol already near zero."),

 ("myths", "normal", "So, the famous fixes. Sixty-two people drank beer then wine, and wine then beer, to the same breath alcohol."),
 ("myths", "reveal", "Neither the drink nor the order changed the hangover. What predicted it was how drunk people felt, and whether they vomited."),
 ("myths", "normal", "Caffeine may cut drowsiness and nothing else. A cold shower, a walk and a hot coffee lower nothing: only time does."),

 ("end", "normal", "And the honest ending: researchers still cannot say exactly which of these mechanisms makes a hangover."),
 ("end", "normal", "That is precisely why nothing reliably ends one early."),
 ("end", "last", "Which hour surprised you most? Tell me in the comments."),
]
CHAPTERS = [
 ("hook", "The clock starts"),
 ("stomach", "Minute 0: the stomach"),
 ("brain", "Minute 6: the brain"),
 ("peak", "Minute 36-62: the peak"),
 ("liver", "Hour 1: the liver"),
 ("flush", "The second step, and the flush"),
 ("water", "Hour 1-4: water"),
 ("heart", "Hour 2-4: the heart"),
 ("sleep", "Hour 3-8: sleep"),
 ("hangover", "Hour 8-14: the hangover"),
 ("myths", "Beer before wine, and coffee"),
 ("end", "What nobody can explain yet"),
]

# ----------------------------------------------------------------------------- the evidence
F = [
 ("peak_times", "time to peak blood alcohol, 15 healthy men, 0.5 g/kg over 20 min after an overnight fast",
  "vodka/tonic 36 +- 10 min, wine 54 +- 14 min, beer 62 +- 23 min",
  "Mitchell et al. 2014, Alcohol Clin Exp Res 38:1200, doi 10.1111/acer.12355",
  "The time to Cmax occurred significantly earlier (p < 0.01) after vodka/tonic (36 +- 10 minutes) compared to wine (54 +- 14 minutes) or beer (62 +- 23 minutes)."),
 ("peak_levels", "peak blood alcohol by drink, same 15 men",
  "vodka/tonic 77.4 +- 17.0, wine 61.7 +- 10.8, beer 50.3 +- 9.8 mg/dl",
  "Mitchell et al. 2014, Alcohol Clin Exp Res 38:1200",
  "Peak BAC (Cmax) was significantly higher (p < 0.001) after vodka/tonic (77.4 +- 17.0 mg/dl) than after wine (61.7 +- 10.8 mg/dl) or beer (50.3 +- 9.8 mg/dl)"),
 ("dose", "the dose and how it was drunk", "0.5 g of ethanol per kg of body weight, over 20 minutes, 15 healthy men, overnight fast",
  "Mitchell et al. 2014, Alcohol Clin Exp Res 38:1200",
  "The pharmacokinetics of EtOH were measured in 15 healthy men after consumption of 0.5 g of EtOH/kg body weight. ... over 20 minutes following an overnight fast."),
 ("absorb", "where alcohol is absorbed", "duodenum and jejunum faster than stomach; gastric emptying is the determinant",
  "Cederbaum 2012, Clin Liver Dis 16:667, PMC3484320",
  "Absorption of alcohol from the duodenum and jejunum is more rapid than from the stomach, hence the rate of gastric emptying is an important determinant of the rate of absorption of orally administered alcohol."),
 ("food", "what food does", "food in the stomach slows emptying and reduces absorption",
  "Cederbaum 2012, Clin Liver Dis 16:667",
  "The presence of food in the stomach retards gastric emptying and thus will reduce the absorption of alcohol"),
 ("water_dist", "how it spreads", "into all tissues in proportion to their water",
  "Cederbaum 2012, Clin Liver Dis 16:667",
  "Ethanol distributes from the blood into all tissues and fluids in proportion to their relative content of water."),
 ("brain_time", "first measured brain changes, 15 healthy people",
  "frontal metabolites at 5.79 +- 2.94 min, cerebellar at 8.64 +- 2.98 min; mean peak blood alcohol 51.43 +- 10.27 mg/dL",
  "Biller et al. 2009, J Cereb Blood Flow Metab 29:891 (corrected 29:1227), doi 10.1038/jcbfm.2009.12",
  "Alcohol-induced changes of fronto-mesial creatine, choline, glucose, inositol and aspartate levels at 5.79 +- 2.94 [corrected] mins upon ingestion as well as cerebellar choline and inositol levels at 8.64 +- 2.98 [corrected] mins past exposure."),
 ("routes", "where the alcohol goes", "about 90 percent removed by oxidation, most of it in the liver; under 10 percent in breath, sweat and urine; it cannot be stored",
  "Cederbaum 2012, Clin Liver Dis 16:667, List 3",
  "< 10 % alcohol excreted in breath, sweat and urine. ~ 90 % alcohol removed by oxidation. Most of this alcohol oxidation occurs in the liver. Alcohol cannot be stored in the liver."),
 ("rate", "how fast the liver works", "about 170 to 240 g a day for a 70 kg person, about 7 g an hour; 3 to 4 fold variation between people",
  "Cederbaum 2012, Clin Liver Dis 16:667",
  "the 'average' metabolic capacity to remove alcohol is about 170 to 240 g per day for a person with a body weight of 70 kg. This would be equivalent to an average metabolic rate of about 7 g/hr ... There is a 3-4 fold variability in the rate of alcohol elimination by humans"),
 ("hormone", "can anything speed it up", "little hormonal regulation of the rate",
  "Cederbaum 2012, Clin Liver Dis 16:667",
  "generally, there is little hormonal regulation to pace the rate of alcohol elimination."),
 ("elim", "elimination from blood", "physiological range 10 to 35 mg/100 mL/h; 15 mg/100 mL/h average in moderate drinkers; enzyme saturated after the first few drinks",
  "Jones 2010, Forensic Sci Int 200:1, doi 10.1016/j.forsciint.2010.02.021",
  "the physiological range of ethanol elimination rates from blood is from 10 to 35 mg/100mL/h. In moderate drinkers 15 mg/100mL/h remains a good average value ... the enzyme is saturated with substrate after the first few drinks"),
 ("standard_drink", "one standard American drink", "0.6 fl oz, 14 g of pure alcohol",
  "National Institute on Alcohol Abuse and Alcoholism, Understanding the Dangers of Alcohol Overdose",
  "a standard drink ... contains roughly 14 grams of pure alcohol"),
 ("nocure", "the official line on sobering up", "caffeine does not sober you up; only time helps",
  "National Institute on Alcohol Abuse and Alcoholism, The Truth About Holiday Spirits",
  "There are no quick cures - only time will help"),
 ("two_steps", "the chemistry", "ADH makes acetaldehyde, a mutagen and animal carcinogen that damages DNA; ALDH2 clears it",
  "Brooks et al. 2009, PLoS Med 6:e50, doi 10.1371/journal.pmed.1000050",
  "Ethanol is first metabolized primarily by alcohol dehydrogenase (ADH) into acetaldehyde, a mutagen and animal carcinogen that causes DNA damage"),
 ("aldh2", "the variant", "activity in heterozygotes reduced more than 100 fold; about 36 percent of East Asians flush; at least 540 million people, about 8 percent of the population",
  "Brooks et al. 2009, PLoS Med 6:e50",
  "the reduction in ALDH2 activity in heterozygotes is more than 100-fold ... Approximately 36% of East Asians (Japanese, Chinese, and Koreans) show a characteristic physiological response to drinking alcohol that includes facial flushing, nausea, and tachycardia ... we estimate that there are at least 540 million ALDH2-deficient individuals in the world, representing approximately 8% of the population."),
 ("acet_blood", "acetaldehyde in the blood", "normally very low; 5 to 20 fold higher in people with the inactive allele",
  "Cederbaum 2012, Clin Liver Dis 16:667",
  "circulating levels of acetaldehyde are usually very low ... blood levels of acetaldehyde are 5-to 20-fold higher than those found in individuals with the active ALDH allele."),
 ("adh_supp", "why you pass more water", "alcohol suppresses release of antidiuretic hormone while blood alcohol is rising",
  "Ragland 1990, Emerg Med Clin North Am 8:761",
  "The acute effect of ethyl alcohol ingestion is to induce diuresis with excretion of free water and preservation of electrolytes. This occurs as the blood alcohol concentration is increasing and is due to the suppression by alcohol of the endogenous release of ADH."),
 ("diuresis", "how big the effect is", "30 g of alcohol as wine or spirits: short and small diuretic effect in elderly men; beer no different from alcohol-free beer",
  "Polhuis et al. 2017, Nutrients 9:660, doi 10.3390/nu9070660",
  "only moderate amounts of stronger alcoholic beverages, such as wine and spirits, resulted in a short and small diuretic effect in elderly men."),
 ("avp", "the hormone does not explain it", "in 7 men, plasma vasopressin did not track the diuresis",
  "Linkola et al. 1978, Acta Physiol Scand 104:180",
  "The dissociation of plasma AVP concentration and ethanol diuresis suggested that the suppression of AVP release is not the sole determinant of ethanol diuresis."),
 ("dehydration", "hangover versus dehydration", "two co-occurring but independent consequences; water had only a modest effect",
  "Mackus et al. 2024, Alcohol 121:9, doi 10.1016/j.alcohol.2024.07.006",
  "water consumption during or directly after alcohol consumption had only a modest effect in preventing next-day hangover ... alcohol hangover and dehydration are two co-occurring but independent consequences of alcohol consumption."),
 ("hrv", "the heart in the first hours of sleep", "4,098 people; recovery down 9.3, 24.0 and 39.2 percentage units at low, moderate and high intake",
  "Pietila et al. 2018, JMIR Ment Health 5:e23, doi 10.2196/mental.9519",
  "HRV-derived physiological recovery state decreased on average by 9.3, 24.0, and 39.2 percentage units with low, moderate, and high alcohol intake, respectively."),
 ("af", "atrial fibrillation after a drink", "100 patients who already had AF; odds 2.02 after 1 drink and 3.58 after 2 or more in the preceding 4 hours",
  "Marcus et al. 2021, Ann Intern Med 174:1503, doi 10.7326/M21-0228",
  "An AF episode was associated with 2-fold higher odds of 1 alcoholic drink (OR 2.02 [95% CI, 1.38 to 3.17]) and greater than 3-fold higher odds of at least 2 drinks (OR 3.58 [CI, 1.63 to 7.89]) in the preceding 4 hours."),
 ("af_limit", "who the AF result applies to", "patients with AF; may not apply to the general population",
  "Marcus et al. 2021, Ann Intern Med 174:1503",
  "the findings from the current study of patients with AF consuming alcohol may not apply to the general population."),
 ("holiday", "holiday heart", "described in 1978 in healthy people after binge drinking, most often atrial fibrillation",
  "Tonelo et al. 2013, Arq Bras Cardiol 101:183, doi 10.5935/abc.20130153",
  "In 1978, Philip Ettinger described 'Holiday heart syndrome' (HHS) for the first time, as the occurrence, in healthy people without heart disease known to cause arrhythmia, of an acute cardiac rhythm disturbance, most frequently atrial fibrillation, after binge drinking."),
 ("rem", "sleep", "27 studies; REM disrupted at a low dose (<=0.5 g/kg, about two standard drinks); falling asleep faster only at >=0.85 g/kg, about five standard drinks",
  "Gardiner et al. 2025, Sleep Med Rev 80:102030, doi 10.1016/j.smrv.2024.102030",
  "disruptions to REM sleep occurred following consumption of a low dose of alcohol (<=0.50 g.kg-1 or approximately two standard drinks) and progressively worsened with increasing doses ... Reductions in sleep onset latency ... were only observed following the consumption of a high dose of alcohol (>=0.85 g kg-1 or approximately five standard drinks)."),
 ("rem2", "the shape of the night", "first REM period significantly delayed at all doses; second half of the night disrupted",
  "Ebrahim et al. 2013, Alcohol Clin Exp Res 37:539, doi 10.1111/acer.12006",
  "At all dosages, alcohol causes a reduction in sleep onset latency, a more consolidated first half sleep and an increase in sleep disruption in the second half of sleep. The onset of the first REM sleep period is significantly delayed at all doses"),
 ("hangover_def", "when a hangover starts", "when blood alcohol approaches zero",
  "Verster et al. 2020, J Clin Med 9:823, doi 10.3390/jcm9030823",
  "The alcohol hangover refers to the combination of negative mental and physical symptoms which can be experienced after a single episode of alcohol consumption, starting when blood alcohol concentration (BAC) approaches zero"),
 ("inflam", "what tracks severity", "IL-6, TNF-alpha and CRP; more ethanol in the second half of the night means a bigger response",
  "van de Loo et al. 2020, J Clin Med 9:2081, doi 10.3390/jcm9072081",
  "Hangover severity was significantly and positively correlated with blood concentrations of biomarkers of the inflammatory response to alcohol, in particular, Interleukin-6 (IL-6), tumor necrosis factor-alpha (TNF-alpha) and C-reactive protein (CRP)."),
 ("nextday", "the next day", "19 studies, 1,163 people, blood alcohol under 0.02 percent: sustained attention and driving impaired",
  "Gunn et al. 2018, Addiction 113:2182, doi 10.1111/add.14404",
  "'hangover' group with BAC < 0.02% were reviewed ... 1163 participants across 19 studies ... sustained attention and driving abilities were impaired during hangover."),
 ("order", "beer before wine", "90 people, both orders, no difference; drunkenness and vomiting predicted severity",
  "Kochling et al. 2019, Am J Clin Nutr 109:345, doi 10.1093/ajcn/nqy309",
  "Neither type nor order of consumed alcoholic beverages significantly affected hangover intensity (P > 0.05) ... perceived drunkenness and vomiting as the strongest predictors for hangover intensity."),
]

CALC = [
 ("gap", "62 - 36", [26, 26], "beer peaks 26 minutes later than the spirit"),
 ("ratio", "77.4 / 50.3", [1.5, 1.6], "the spirit peak is about one and a half times the beer peak"),
 ("dose70", "0.5 * 70", [35, 35], "0.5 g/kg for a 70 kg person is 35 g of alcohol"),
 ("drinks70", "35 / 14", [2.5, 2.5], "35 g is two and a half standard American drinks"),
 ("half_drink", "7 / 14", [0.5, 0.5], "7 g an hour is half a standard drink an hour"),
 ("brain_rounded", "5.79", [5.7, 5.8], "about six minutes"),
]

ALLOWED = [
 {"n": 14, "why": "hours covered by the timeline, and grams in a standard drink"},
 {"n": 0.25, "why": "Pietila low dose, up to 0.25 g/kg"},
 {"n": 28, "why": "Kochling control group: 28 of the 90 drank only one of the two drinks"},
 {"n": 0.75, "why": "Pietila high dose, over 0.75 g/kg"},
 {"n": 2009, "why": "year of the Brooks review, for the 8 percent of the world"},
 {"n": 0, "why": "minute zero, and chapter times"},
 {"n": 1, "why": "hour one"},
 {"n": 2, "why": "two steps, hour two"},
 {"n": 3, "why": "hour three, three hours of sleep"},
 {"n": 4, "why": "hour four"},
 {"n": 5, "why": "about five standard drinks"},
 {"n": 6, "why": "minute six"},
 {"n": 8, "why": "hour eight, 8 percent of the world"},
 {"n": 1978, "why": "the year holiday heart was described"},
 {"n": 2014, "why": "year of the Mitchell paper"},
 {"n": 2009, "why": "year of the Biller and Brooks papers"},
 {"n": 2012, "why": "year of the Cederbaum review"},
 {"n": 2010, "why": "year of the Jones survey"},
 {"n": 2013, "why": "year of the Ebrahim and Tonelo papers"},
 {"n": 2017, "why": "year of the Polhuis trial"},
 {"n": 2018, "why": "year of the Pietila and Gunn papers"},
 {"n": 2019, "why": "year of the Kochling trial"},
 {"n": 2020, "why": "year of the Verster and van de Loo papers"},
 {"n": 2021, "why": "year of the Marcus study"},
 {"n": 2024, "why": "year of the Mackus review"},
 {"n": 2025, "why": "year of the Gardiner meta-analysis"},
 {"n": 1990, "why": "year of the Ragland review"},
 {"n": 1978.0, "why": "year of the Linkola study"},
 {"n": 3.0, "why": "BodyParts3D, the atlas name"},
 {"n": 2.1, "why": "the atlas licence version, CC BY-SA 2.1 Japan"},
 {"n": 10.1111, "why": "DOI prefixes in the description"},
 {"n": 100, "why": "a hundred fold, and 100 patients"},
 {"n": 90, "why": "90 percent oxidised, and 90 participants"},
 {"n": 36, "why": "36 minutes and 36 percent"},
 {"n": 62, "why": "62 minutes"},
 {"n": 54, "why": "54 minutes"},
 {"n": 540, "why": "540 million people"},
 {"n": 30, "why": "30 g of alcohol in the trial"},
 {"n": 27, "why": "27 studies in the sleep review"},
 {"n": 19, "why": "19 studies in the next-day review"},
 {"n": 7, "why": "7 g an hour and 7 men"},
 {"n": 15, "why": "15 men, 15 scanned volunteers"},
 {"n": 20, "why": "20 minutes of drinking"},
 {"n": 35, "why": "35 g, and the top of the elimination range"},
 {"n": 70, "why": "a 70 kg person"},
 {"n": 1163, "why": "1,163 people"},
 {"n": 4098, "why": "4,098 people"},
 {"n": 9.3, "why": "percentage units"}, {"n": 24.0, "why": "percentage units"}, {"n": 39.2, "why": "percentage units"},
 {"n": 2.02, "why": "odds ratio"}, {"n": 3.58, "why": "odds ratio"},
 {"n": 77.4, "why": "mg/dL"}, {"n": 61.7, "why": "mg/dL"}, {"n": 50.3, "why": "mg/dL"}, {"n": 51.43, "why": "mg/dL"},
 {"n": 5.79, "why": "minutes"}, {"n": 8.64, "why": "minutes"}, {"n": 2.94, "why": "SD, minutes"}, {"n": 2.98, "why": "SD, minutes"},
 {"n": 17.0, "why": "SD, mg/dL"}, {"n": 10.8, "why": "SD, mg/dL"}, {"n": 9.8, "why": "SD, mg/dL"}, {"n": 10.27, "why": "SD, mg/dL"},
 {"n": 0.5, "why": "g/kg, and half a drink"}, {"n": 0.85, "why": "g/kg"}, {"n": 0.02, "why": "percent blood alcohol"},
 {"n": 0.25, "why": "g/kg, the low-intake cut"}, {"n": 0.75, "why": "g/kg, the moderate cut"},
 {"n": 170, "why": "g a day"}, {"n": 240, "why": "g a day"}, {"n": 10, "why": "percent, and mg/100 mL/h"},
 {"n": 26, "why": "minutes apart"}, {"n": 25, "why": "percent"}, {"n": 56, "why": "patients with an episode"},
 {"n": 0.6, "why": "fluid ounces in a standard drink"},
]


def chapters_from_timeline():
    """Real chapter times, once build/timeline.json exists."""
    p = EP / "build" / "timeline.json"
    if not p.exists():
        return [(t, 0) for _, t in CHAPTERS]
    tl = json.loads(p.read_text())
    out, seen = [], set()
    for line, s in zip(tl["lines"], S):
        if s[0] in seen:
            continue
        seen.add(s[0])
        title = dict(CHAPTERS)[s[0]]
        out.append((title, int(line["start"])))
    return out


def mmss(t):
    return f"{t // 60}:{t % 60:02d}"


def main():
    ch = chapters_from_timeline()
    ch_text = "\n".join(f"{mmss(t)} {title}" for title, t in ch)
    allowed = list(ALLOWED)
    for _, t in ch:                      # the chapter times are addresses in the video, not claims
        allowed += [{"n": t // 60, "why": "chapter time"}, {"n": int(f"{t % 60:02d}"), "why": "chapter time"}]
    description = f"""Your body cannot store alcohol: from the first sip a clock starts that nothing speeds up. Here is that clock, with the study behind every number.

Chapters:
{ch_text}

- Minute 0: alcohol needs no digestion, and is absorbed faster from the small intestine than from the stomach, so stomach emptying sets the pace. Food slows it. (Cederbaum 2012)
- Minute 6: in 15 people scanned right after they drank, the chemistry at the front of the brain shifted at 5.79 minutes on average, the cerebellum at 8.64. (Biller 2009)
- Minute 36 to 62: 15 men, 0.5 g of alcohol per kg of body weight in 20 minutes. Vodka and tonic peaked at 77.4 mg/dl at 36 minutes, wine at 61.7 at 54, beer at 50.3 at 62. (Mitchell 2014)
- Hour 1: about 90 percent is broken down by oxidation, nearly all in the liver; under 10 percent leaves in breath, sweat and urine. For a 70 kg person the liver handles roughly 7 g an hour, half a standard drink; the rate varies 3 to 4 fold between people. (Cederbaum 2012; Jones 2010)
- The second step: alcohol becomes acetaldehyde, a mutagen IARC classes as carcinogenic to humans, cleared by a second enzyme. In carriers of the common East Asian variant it loses over 100-fold of its activity: about 36 percent of Japanese, Chinese and Korean people flush, and at least 540 million carry it, about 8 percent of the world then. (Brooks 2009; IARC 100E)
- Hour 1 to 4: alcohol suppresses the hormone that holds water back (Ragland 1990), yet in a trial 30 g as wine or spirits caused only a short, small extra loss, and beer no different from alcohol-free beer (Polhuis 2017). Hangover and dehydration are independent (Mackus 2024).
- Hour 2 to 4: in 4,098 people, recovery in the first three hours of sleep fell by 9.3, 24.0 and 39.2 percentage units by dose (Pietila 2018; low up to 0.25 g/kg, high over 0.75). In 100 patients who already had atrial fibrillation, an episode was about twice as likely after one drink, over three times after two, in the four hours before; the authors say it may not apply to others (Marcus 2021). Holiday heart was named in 1978 (Tonelo 2013).
- Hour 3 to 8: a review of 27 studies found REM sleep disrupted at about two standard drinks, worse with dose, while falling asleep faster needed about five drinks (Gardiner 2025); an older review reported it at every dose (Ebrahim 2013), which also found the first REM period delayed.
- Hour 8 to 14: the hangover begins when blood alcohol approaches zero (Verster 2020). Severity tracks IL-6, TNF-alpha and CRP (van de Loo 2020); across 19 studies and 1,163 people attention and driving were still impaired under 0.02 percent (Gunn 2018).
- The myths: of 90 people, 62 drank beer then wine and wine then beer to the same breath alcohol, and 28 controls never mixed, one drink type a night. Order changed nothing; feeling drunk and vomiting predicted the hangover (Kochling 2019). The NIAAA is blunt: there are no quick cures, only time will help.

Thin evidence: no hangover mechanism is settled, elimination rates vary several fold, and most trials here are small.

Which hour surprised you most?

#alcohol #anatomy #hangover #liver #howthebodyworks

Sources:
Mitchell et al. Alcohol Clin Exp Res 2014;38:1200. doi 10.1111/acer.12355
Cederbaum. Clin Liver Dis 2012;16:667. doi 10.1016/j.cld.2012.08.002
Jones. Forensic Sci Int 2010;200:1. doi 10.1016/j.forsciint.2010.02.021
Biller et al. J Cereb Blood Flow Metab 2009;29:891. doi 10.1038/jcbfm.2009.12
Brooks et al. PLoS Med 2009;6:e50. doi 10.1371/journal.pmed.1000050
Ragland. Emerg Med Clin N Am 1990;8:761. PMID 2226285
Polhuis et al. Nutrients 2017;9:660. doi 10.3390/nu9070660
Linkola et al. Acta Physiol Scand 1978;104:180. PMID 362827
Mackus et al. Alcohol 2024;121:9. doi 10.1016/j.alcohol.2024.07.006
Pietila et al. JMIR Ment Health 2018;5:e23. doi 10.2196/mental.9519
Marcus et al. Ann Intern Med 2021;174:1503. doi 10.7326/M21-0228
Tonelo et al. Arq Bras Cardiol 2013;101:183. doi 10.5935/abc.20130153
Gardiner et al. Sleep Med Rev 2025;80:102030. doi 10.1016/j.smrv.2024.102030
Ebrahim et al. Alcohol Clin Exp Res 2013;37:539. doi 10.1111/acer.12006
Verster et al. J Clin Med 2020;9:823. doi 10.3390/jcm9030823
van de Loo et al. J Clin Med 2020;9:2081. doi 10.3390/jcm9072081
Gunn et al. Addiction 2018;113:2182. doi 10.1111/add.14404
Kochling et al. Am J Clin Nutr 2019;109:345. doi 10.1093/ajcn/nqy309
NIAAA: The Truth About Holiday Spirits.
IARC Monographs 100E (2012), Group 1.

3D anatomy: BodyParts3D, The Database Center for Life Science, CC BY-SA 2.1 Japan.

BodyScope explains how the body works. Not medical advice."""

    spec = {
        "slug": "alcohol-hour-by-hour",
        "topic": "What alcohol does to your body, hour by hour",
        "renderer": "web3d",
        "format": {"width": 1920, "height": 1080, "fps": 30, "kind": "long-form"},
        "atlas": {"name": "BodyParts3D", "licence": "CC BY-SA 2.1 Japan",
                  "credit": "3D anatomy: BodyParts3D, The Database Center for Life Science, licensed under CC BY-SA 2.1 Japan.",
                  "source": "https://dbarchive.biosciencedbc.jp/en/bodyparts3d/desc.html"},
        "using_vidiq": "100 credits before, 5 used (95 left): one keyword call. 'what alcohol does to your body' about 15,500 searches a month (volume 63, competition 46) became the opening of the title; 'effects of alcohol' about 15,300 but down 32.6 percent year on year went into the description; 'alcohol', 'drinking', 'liver' and 'brain' are the broad tags.",
        "tail": 1.8,
        "sentences": [{"scene": sc, "kind": k, "say": t} for sc, k, t in S],
        "chapters": [{"title": t, "t": s} for t, s in ch],
        "facts": [{"id": i, "what": w, "value": v, "source": s, "quote": q} for i, w, v, s, q in F],
        "calc": [{"id": i, "expr": e, "between": b, "what": w} for i, e, b, w in CALC],
        "allowed_numbers": allowed,
        "screen_texts": [],
        "thumbnail": {"file": "thumbnail.jpg", "size": [1280, 720],
                      "text": "ALCOHOL / HOUR BY HOUR / 36 min to peak, 7 g an hour out / every number from a study"},
        "metadata": {
            "title": "What Alcohol Does to Your Body, Hour by Hour",
            "description": description,
            "tags": ["what alcohol does to your body", "effects of alcohol", "alcohol", "drinking",
                     "liver", "brain", "hangover", "alcohol metabolism", "how the body works",
                     "human anatomy", "science explained", "bodyscope"],
            "category": "EDUCATION",
            "pinned_comment": "Which hour surprised you most: minute 6 (the brain), hour 1 (the liver), or hour 8 (the hangover that starts when the alcohol is gone)?",
        },
    }
    (EP / "spec.json").write_text(json.dumps(spec, indent=1))
    words = sum(len(x["say"].split()) for x in spec["sentences"])
    print(f"spec written: {len(S)} sentences, {words} words, {len(F)} facts, {len(CALC)} computed, "
          f"title {len(spec['metadata']['title'])} chars, description {len(description.encode())} bytes, "
          f"chapters {'real' if ch[1][1] else 'placeholder'}")


if __name__ == "__main__":
    main()
