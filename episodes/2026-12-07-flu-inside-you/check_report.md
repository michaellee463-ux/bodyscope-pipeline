# Independent fact-check (step B) - BodyScope Short 2026-12-07, "flu-inside-you"

Checked 2026-12-07 by an independent checker that did not see how the episode was made.
The verdict was formed from `video.mp4`, `thumbnail.jpg`, `copy.md` and my own source checks
(`build/timings.json` and `build/narration.wav` were used only for timing). `research.md`, `spec.json`
and `qc-report.md` were opened afterwards, only to compare (section 7). Nothing in the repo was edited
or committed; this file is the only thing written. Nothing was posted.

## 1. VERDICT: FIX NEEDED

A text-only rebuild is enough (narration, captions, labels):
`SKIP_SHOTS=1 bash pipeline/run.sh episodes/2026-12-07-flu-inside-you`. No 3D plate has to be rendered again.

This is not a DO NOT POST. The hook, the mechanism story, the anatomy, the credits, the format and the
"explain, never advise" rule all hold. The problem is that four spoken/on-screen statements are more
absolute than their own sources (and than the episode's own description), and one of them is wrong as said.

### Required fixes (must change before posting)

1. **Line 17, narration + caption, 61.97-66.66 s - "is still unexplained" is wrong as an absolute.**
   - Wrong: "Why the same flu flattens one person and spares another is still unexplained."
     Part of it is explained (age, immune history, overall health, genetics). What is open is the rest.
     The narration also contradicts the label on screen at the same moment ("STILL NOT SETTLED") and the
     description ("still not fully explained").
   - Correct wording: "Why the same flu flattens one person and spares another is still not fully explained."
     Caption: `Why the same flu | *flattens* one person | and *spares* another | is still | *not fully explained.*`
   - Sources: Uyeki 2022, Lancet, https://doi.org/10.1016/S0140-6736(22)00982-5 ("Host factors (eg, age,
     genetics, overall health, immune history with influenza virus, and immunological function) influence
     severity of influenza virus infections."); Van Goethem 2021, BMC Genomics,
     https://doi.org/10.1186/s12864-021-08240-7 (severity "can partly be explained by host genetic factors");
     Setar & Coates 2026, Viruses, https://doi.org/10.3390/v18070780 ("remain incompletely understood").
   - Needs: re-render of narration and captions (SKIP_SHOTS=1).

2. **Line 7 narration + caption (22.66-26.57 s) and the label "~6 H, THEN ~5 H" (on screen about 19.7-26.6 s) -
   one model's estimate is stated as plain fact.**
   - Wrong: "About six hours in, it starts producing them, for five hours more." The "In one model" only
     arrives in the next sentence and the label has no model tag. Both numbers come from one mathematical
     model fitted to nasal-wash data from six volunteers (Baccam 2006). The 5 hours in particular is not a
     settled value: in the paper it is 4.6 h with a 95% interval of 2.8 to 7.5 h, the authors say their
     estimates "were sensitive to choice of initial parameter guesses", and a later review lists model
     estimates of infected-cell lifespan from 1.8 h to 48 h, direct experimental estimates of 12-48 h, and
     says Baccam's values "should be used with caution due to the problem of overparametrization".
   - Correct wording: line 7 "In one model, it starts producing them about six hours in, for about five
     hours more." Line 8 "In that model, a single infected cell seeded about twenty-two more."
     Captions: `In one *model,* | it starts | *producing them* | about *6 hours* in, | for about | *5 hours* more.`
     and `In that *model,* | a single | infected cell | seeded about | *22 more.*`
     Label: `MODEL: ~*6 H*, THEN ~*5 H*` (the next label already says "MODEL ESTIMATE").
   - Sources: Baccam 2006, J Virol, https://doi.org/10.1128/JVI.01623-05 ("after a delay of approximately
     6 h, infected cells begin producing influenza virus and continue to do so for approximately 5 h";
     "a single infected cell could produce approximately 22 new productive infections");
     Beauchemin & Handel 2011, BMC Public Health, https://doi.org/10.1186/1471-2458-11-S1-S7 (Table 1 and
     the caution quoted above).
   - Needs: re-render of narration, captions and one label (SKIP_SHOTS=1).

3. **Line 10 narration + caption (34.54-38.10 s) and the label "SHEDDING PEAKS DAY 2 / AVERAGE ABOUT 4.8 DAYS"
   (about 34.7-38.1 s) - a number without the condition it depends on.**
   - Wrong: "Shedding peaks on day two, and averages just under five days." is said in the present tense
     as if true of everyone. Both numbers are pooled results from healthy adult volunteers who were infected
     on purpose, and "day two" is counted from that inoculation. The authors say no such data exist for
     children or older people; young infants can shed for more than a week.
     (PRODUCTION_STANDARDS: "State the condition a number depends on".)
   - Correct wording: "In volunteers, shedding peaked on day two, and averaged just under five days."
     Caption: `In volunteers, | shedding peaked | on *day 2,* | and averaged | just under *5 days.*`
     Label: `VOLUNTEER STUDIES:\nSHEDDING PEAKED *DAY 2*\nAVERAGE ABOUT *4.8 DAYS*`
   - Sources: Carrat 2008, Am J Epidemiol, https://doi.org/10.1093/aje/kwm375 ("consistently peaked on
     day 2"; "4.80 days (95% confidence interval: 4.31, 5.29)" over 375 participants; "No such data exist
     for children or elderly subjects"); Uyeki 2022, https://doi.org/10.1016/S0140-6736(22)00982-5 ("Young
     infants can shed influenza virus for more than 1 week").
   - Needs: re-render of narration, captions and one label (SKIP_SHOTS=1).

4. **Line 3, narration + caption, 8.04-12.80 s - "Each virus is a sphere" is not true of each virus.**
   - Wrong: "Each virus is a sphere about one hundred nanometres wide, covered in spikes." Flu particles are
     spheres or long filaments; viruses taken straight from patients are a mix, and the pure-sphere picture
     comes largely from lab-grown strains. The description already says so ("some strains form long filaments").
   - Correct wording: "Many flu viruses are spheres about one hundred nanometres wide, covered in spikes."
     Caption: `Many flu viruses | are spheres | about *100* | *nanometres* wide, | covered in *spikes.*`
   - Sources: Dou 2018, Front Immunol, https://doi.org/10.3389/fimmu.2018.01581 ("IAVs can either form
     spheres with a diameter of ~100 nm or filaments that can reach up to 20 µm in length... upon passaging
     in eggs, or MDCK cells, the filamentous form is generally lost"); Dadonaite 2016, J Gen Virol,
     https://doi.org/10.1099/jgv.0.000535 ("Clinical isolates of influenza virus produce pleomorphic virus
     particles, including extremely long filamentous virions").
   - Needs: re-render of narration and captions (SKIP_SHOTS=1).

### Recommended in the same rebuild (none of these would block posting on its own)

5. **Virus illustration, 8.0-12.8 s - the label says "8 GENE SEGMENTS INSIDE" but only 7 separate strands can
   be counted.** Two of the eight strands touch and read as one double-length strand in every frame I sampled
   (8.3, 9.0, 9.7, 10.5, 11.2, 12.0, 12.6 s: 7 separate yellow blobs each time, one about twice the size of
   the others). Fix in `pipeline/compose.py`, `draw_virion()` (the `for k in range(8)` loop): shorten or
   re-space the ring strands so eight separate ones are visible. Compositing only, no 3D render.
   (Standards: "Words and picture must match".)
6. **Label "NASAL IL-6 + INTERFERON ALPHA / PEAKED ON DAY 2", about 41.5-45.7 s - say it is one study.**
   The finding is from one study of 19 volunteers (Hayden 1998, https://doi.org/10.1172/JCI1355). Another
   volunteer study with a different strain found nasal IL-6 peaking on day 5 and tracking nasal rather than
   systemic symptoms (Gentile 1998, https://doi.org/10.1128/cdli.5.5.604-608.1998). Suggested label:
   `ONE STUDY, 19 VOLUNTEERS:\nNASAL IL-6 + INTERFERON ALPHA\nPEAKED ON *DAY 2*` (label only, no extra
   narration time). Alternative: narration "In one volunteer study, two of those signals..." (+0.7 s).
7. **Line 15, 51.51-56.96 s, optional - "the leading explanation" -> "a leading explanation".** The current
   wording is a fair hedge and is supported: the source says "there is much evidence" that fever and myalgia
   "are caused by the production of prostaglandin E2 in response to circulating cytokines" and that this
   "may explain the myalgia" (Eccles 2005, https://doi.org/10.1016/S1473-3099(05)70270-X). A second route
   has since been shown in mice (interferon acting directly on pain nerves; that paper calls viral aches
   not "well understood": Barragan-Iglesias 2020, J Neurosci,
   https://doi.org/10.1523/JNEUROSCI.3055-19.2020), so "a leading explanation" is slightly more exact and
   costs no time. No change is needed if you prefer the current line.
8. **Line 5, 16.50-19.58 s - "reach the nucleus in about an hour" -> "can reach the nucleus in about an hour".**
   The one-hour figure is from single-virus tracking in cultured cells and the source itself says "can
   deliver" (Dou 2018). The description already says "in cell studies". (+0.3 s)
9. **Pointers at 30.8-38.1 s.** The "SHEDDING..." pointer lands deep in the right lung and the "SECOND SPIKE
   CUTS MUCUS SUGARS" pointer in the left lung. Shedding was measured in nose and throat washes, and the
   video's own story is set in the nose and throat. Anchoring both on the windpipe (or dropping the pointer)
   would match the words better. Neither label names an organ, so this is not a rule breach.
10. **Line 16, optional.** "a tiny nerve cluster behind the nose": the nerve cells sit in a ganglion at the
    skull base and their endings reach the area behind the nose. Fine as a simplification (the paper says
    "a small cluster"); if you touch the line, "a tiny cluster of throat nerves reaching behind the nose".

### After the rebuild, re-check

- Duration. I synthesized the old and new wordings with the same voice to measure the change: the four
  required fixes add about 2.9 s, so the video lands near 73.0 s. Adding items 7 and 8 gives about 73.3 s.
  The narration variant of item 6 would bring it to about 74.0 s. The limit is 75.0 s, so do not add
  anything else without trimming.
- My suggested sentences were run through the pipeline's tokenizer: each is one synth call, no digits, and
  the phonemes look normal (for example "not fully explained" -> nˌɑːt fˈʊli ɛksplˈeɪnd).
- Label layout around the cell inset (the "~6 H" label gains a word) and the three-line shedding label.
- `copy.md`: duration line, narration script, captions and phoneme listing must be regenerated. The
  description, title, hashtags, pinned comment and TikTok caption need no change.

## 2. How I checked

- Frames: contact sheets every 0.5 s plus full-resolution stills at every label; every caption seen matches
  the script word for word (caption shows "hypothalamus", the voice text is the respelling "hypothalimus").
- Sources: opened myself through the PubMed connector and the web. Full text read for Dou 2018, Bin 2023,
  Uyeki 2022, Eccles 2005, Beauchemin & Handel 2011; abstract for the rest (plus the PMC pages for Baccam
  and Gentile through a web fetch).
- Anatomy: rendered the atlas objects myself in headless Blender (Hypothalamus, Thalamus.l/.r, pituitary,
  optic chiasm, skull) and compared with the video's brain plate.
- Audio: ffprobe; cross-correlation of the build narration against the mp4 audio; and an independent
  re-synthesis of the `copy.md` script with the same voice, correlated sentence by sentence against the mp4.

## 3. Claim by claim

| # | time (s) | spoken / on screen | finding | source |
|---|---|---|---|---|
| 0 | 0.0-3.1 | "Your fever and body aches are not the virus hurting you." + "YOUR FEVER IS YOUR OWN ALARM" | OK, see section 4 | Couch (NBK8611); Eccles 2005 |
| 2 | 5.7-7.9 | "It starts in the lining of your nose and throat." + "NOSE + THROAT LINING" | OK | Dou 2018; Uyeki 2022 |
| 3 | 8.0-12.8 | "Each virus is a sphere about 100 nanometres wide, covered in spikes." | "about 100 nm" and spikes OK; "Each... is a sphere" too absolute -> fix 4 | Dou 2018; Dadonaite 2016 |
| 3 | 8.0-12.8 | "FLU VIRUS: 8 GENE SEGMENTS INSIDE · ILLUSTRATION", "SPIKE THAT GRABS", "SPIKE THAT CUTS" | 8 segments OK (influenza A and B); drawing shows 7 separate strands -> item 5; marked as illustration | Dou 2018 ("1 + 7" arrangement) |
| 4 | 12.9-16.4 | "One spike grabs a sugar on your cell, and the cell pulls it in." + "SUGARS ON THE CELL" | OK (haemagglutinin binds sialic acid, binding triggers endocytosis) | Dou 2018 |
| 5 | 16.5-19.6 | "Eight gene segments reach the nucleus in about an hour." + "NUCLEUS" | OK; cell-culture timing, condition only in the description -> item 8 | Dou 2018 ("approximately 1 h") |
| 6 | 19.7-22.5 | "Your own cell then builds the parts for new copies." + "PARTS FOR NEW COPIES" | OK | Dou 2018 |
| 7 | 22.7-26.6 | "About six hours in, it starts producing them, for five hours more." + "~6 H, THEN ~5 H" | numbers match the paper, but they are one model's estimate and are not said as such -> fix 2 | Baccam 2006; Beauchemin & Handel 2011 |
| 8 | 26.7-30.7 | "In one model, a single infected cell seeded about twenty-two more." + "MODEL ESTIMATE: ONE CELL, ABOUT 22 MORE" | OK, and said as a model (R0 22, 95% CI 10-46 in the delay model) | Baccam 2006 |
| 9 | 30.8-34.4 | "A second spike cuts the sugars in your mucus, so copies spread." + "SECOND SPIKE CUTS MUCUS SUGARS" | OK (neuraminidase) | Dou 2018 |
| 10 | 34.5-38.1 | "Shedding peaks on day two, and averages just under five days." + "SHEDDING PEAKS DAY 2 / AVERAGE ABOUT 4.8 DAYS" | numbers match (day 2; 4.80 days); condition missing -> fix 3 | Carrat 2008; Uyeki 2022 |
| 11 | 38.2-40.9 | "Meanwhile, your infected cells are screaming for help." | OK as a simplification: infected airway cells do release IL-6, IL-8 and others; immune cells add more | Matsukura 1996; Adachi 1997; Eccles 2005 |
| 12 | 41.2-45.7 | "In volunteers, two of those signals peaked on day two, alongside the fever." + "NASAL IL-6 + INTERFERON ALPHA PEAKED ON DAY 2" | OK for the study cited (19 volunteers; both signals correlated with temperature); it is one study -> item 6. In 16 patients with natural flu, IL-6 again tracked fever and symptoms, interferon alpha did not reach significance | Hayden 1998; Gentile 1998; Kaiser 2001 |
| 13 | 45.8-48.2 | "They reset the thermostat in your hypothalamus." + "HYPOTHALAMUS: THERMOSTAT RESET" | OK and current: cytokines -> prostaglandin E2 -> preoptic hypothalamus is the accepted fever pathway | Eccles 2005; Blomqvist & Engblom 2018; Blomqvist 2024 |
| 14 | 48.3-51.4 | "So you shiver and feel freezing while your temperature climbs." + "SHIVER, SKIN VESSELS NARROW: TEMPERATURE CLIMBS" | OK | Eccles 2005 |
| 15 | 51.5-57.0 | "The same alarm drives prostaglandins in your muscles, the leading explanation for the ache." + "PROSTAGLANDINS IN MUSCLE" | OK: stated as an explanation, not as fact, and the source supports it ("much evidence", "may explain"); optional tweak in item 7 | Eccles 2005; Barragan-Iglesias 2020 |
| 16 | 57.1-61.9 | "In mice, a tiny nerve cluster behind the nose carries that signal to the brain." + "MICE, 2023: THROAT NERVES SIGNAL THE BRAIN" | OK; species said in voice, caption, label and description; year right | Bin 2023 |
| 17 | 62.0-66.7 | "Why the same flu flattens one person and spares another is still unexplained." + "WHY SEVERITY DIFFERS: STILL NOT SETTLED" | label OK; narration overstates -> fix 1 | Uyeki 2022; Van Goethem 2021; Setar & Coates 2026 |
| 18 | 66.9-68.5 | "Follow BodyScope for more." + end card credit | OK | - |

Description: every sentence checked against the same sources and found accurate and properly hedged
("mostly your own alarm system", "in cell studies", "Modelling of experimentally infected adults found",
"In volunteer challenge studies", "In 19 experimentally infected volunteers", "is the leading explanation",
"that work is in mice, not people", "Flu does damage the airway lining too"). All eight source DOIs resolve
to the papers named. The description is more careful than the narration in exactly the four places listed
as required fixes.

## 4. Is the hook honest?

Yes, within what it says. "Your fever and body aches are not the virus hurting you" is limited to fever and
aches, and that is the standard account: "Viremia is rare, so these systemic symptoms are not caused directly
by the virus" (Couch, Medical Microbiology, https://www.ncbi.nlm.nih.gov/books/NBK8611/); "the immune response
to infection may be the main factor in generating the symptoms, rather than damage to the airway" (Eccles 2005).
The video does not claim the virus is harmless: it shows the virus taking over airway cells, and the
description states "Flu does damage the airway lining too, so this is not only the immune response."
The narration itself never mentions the direct damage to the airway lining; that is a choice of scope, not a
false statement, so no change is required. Title and thumbnail ("WHY THE FLU FEELS AWFUL") make no claim
beyond the video.

Muscle aches: stated with the right certainty. The line calls the prostaglandin route "the leading
explanation", not a fact, which is the channel's own formula for unsettled science and matches the source
("much evidence", "may explain"). Item 7 is an optional tweak only.

Up to date: the fever pathway matches a 2018 review and a 2024 editorial; the mouse finding is from 2023 and
is presented as a mouse finding; the closing line cites a 2022 seminar and a 2026 review. Nothing outdated is
presented as current. The 1998 and 2006 numbers are the ones that need their conditions said (fixes 2, 3, item 6).

## 5. Format and rule checks

| check | result |
|---|---|
| ffprobe | 1080x1920, 30 fps, h264 + aac 48 kHz stereo; container 70.113 s, video stream 70.100 s. Inside 61.0-75.0 s. PASS |
| narration not cut off | build narration found in the mp4 audio at 0.005 s offset, per-sentence correlation 0.984-0.988 for all 19; last word ends 68.5 s, audio ends 70.1 s on a fading music tail. PASS |
| spoken words = script | my own re-synthesis of each `copy.md` sentence correlates 0.950-0.969 with the mp4 audio at the expected time (controls against other sentences 0.18 or lower). PASS |
| captions | match the script in every frame seen. PASS |
| medical advice / doctor persona | none in narration, captions, labels, description, pinned comment or TikTok caption; neutral narrator. PASS |
| illustrations labelled | "ILLUSTRATION" on both drawn insets (8.0-26.6 s) and a note in the description. PASS |
| Z-Anatomy credit | end card "3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0" (66.9-70.1 s); description credit line matches the required wording. PASS |
| description ending | sources, then the Z-Anatomy credit, then "Education only. Not medical advice." PASS |
| hashtags | exactly 10, first #shorts, last #bodyscope. PASS |
| title | 72 characters, matches the video, not clickbait. PASS |
| anatomy | nose/throat plate, lungs (three lobes on the viewer's left, cardiac notch on the viewer's right), hypothalamus on the midline below and between the thalami (confirmed with my own render of the atlas objects), trapezius / thigh / calf muscles for the ache. Labels with a named organ land on it. PASS |
| thumbnail | 1080x1920, "WHY THE FLU / FEELS AWFUL", no factual claim. PASS |

## 6. Pronunciation (from the phoneme listing; see limits)

- hypothalamus: spoken from the respelling, hˌaɪpoʊθˈælɪməs. Correct.
- nucleus nˈuːklɪəs, mucus mjˈuːkəs, volunteers vˌɑːləntˈɪɹz: correct.
- nanometres nˌænoʊmˈiːɾɚz and prostaglandins pɹˈɑːstɐɡlˌændɪnz: the main stress sits on a different syllable
  than the dictionary form (NAN-o-metre; pros-ta-GLAN-din). Both stay clearly recognisable. The American
  spelling "nanometers" gives the same phonemes, so respelling does not help. Not a blocker.
- "influenza" and "interferon" are never spoken (interferon appears only in a label), so there is nothing to check.

## 7. Comparison with the producer's files (opened after the verdict)

- `research.md` plans the closing line as "...is still not fully explained", and `spec.json` facts[10] says
  the same. The recorded line says "still unexplained". Fix 1 restores the researched wording.
- `research.md` says the 6 h / 5 h line is "a model, said as a model" and "on screen labelled MODEL ESTIMATE".
  In the final video only the 22 carries that tag. Fix 2.
- `research.md` says the script reads "in about an hour, in cells". The recorded line dropped "in cells". Item 8.
- `research.md` notes Carrat's limit ("No such data exist for children or elderly subjects") and says the
  script does not generalise; the present-tense line 10 does. Fix 3.
- `qc-report.md` numbers agree with mine (70.113 s, 206 words, last word 68.513 s). Its note that
  "interferon" and "influenza" phonemise correctly is moot, since neither word is spoken.
- `spec.json` records a stray hypothalamus vertex at z = 1.148; I found the same vertex independently. It does
  not affect the picture.
- The producer read Baccam, Carrat and Hayden as abstracts only. The Gentile 1998 volunteer study (item 6)
  is not in `research.md`.

## 8. Limits of this check

- Nobody on my side listened to the audio or ran speech recognition. An attempt to run a local
  speech-recognition model was stopped by this session's permission system and I did not work around it.
  The spoken words are instead tied to the script by the two correlation checks in section 5, and
  pronunciation was judged from the phoneme listing only.
- Hayden 1998 and Carrat 2008 were read as abstracts (full text not available to me). Baccam 2006 and
  Gentile 1998 details beyond the abstract came from the PMC pages through a web fetch that summarises,
  so quotes from those two pages are as extracted by that tool.
- Frames were sampled every 0.5 s plus stills at each label, not every one of the 2,103 frames.
- Scratch work is under `/tmp/fc-flu/` (outside the repo).

## 9. Sources

Journal articles were retrieved through PubMed; according to PubMed, they are:

- Dou D et al., Influenza A Virus Cell Entry, Replication, Virion Assembly and Movement, Front Immunol 2018. [DOI](https://doi.org/10.3389/fimmu.2018.01581)
- Baccam P et al., Kinetics of influenza A virus infection in humans, J Virol 2006. [DOI](https://doi.org/10.1128/JVI.01623-05)
- Beauchemin CAA, Handel A, A review of mathematical models of influenza A infections within a host or cell culture, BMC Public Health 2011. [DOI](https://doi.org/10.1186/1471-2458-11-S1-S7)
- Carrat F et al., Time lines of infection and disease in human influenza, Am J Epidemiol 2008. [DOI](https://doi.org/10.1093/aje/kwm375)
- Hayden FG et al., Local and systemic cytokine responses during experimental human influenza A virus infection, J Clin Invest 1998. [DOI](https://doi.org/10.1172/JCI1355)
- Gentile D et al., Increased interleukin-6 levels in nasal lavage samples following experimental influenza A virus infection, Clin Diagn Lab Immunol 1998. [DOI](https://doi.org/10.1128/cdli.5.5.604-608.1998)
- Fritz RS et al., Nasal cytokine and chemokine responses in experimental influenza A virus infection, J Infect Dis 1999. [DOI](https://doi.org/10.1086/314938)
- Skoner DP et al., Evidence for cytokine mediation of disease expression in adults experimentally infected with influenza A virus, J Infect Dis 1999. [DOI](https://doi.org/10.1086/314823)
- Kaiser L et al., Symptom pathogenesis during acute influenza: interleukin-6 and other cytokine responses, J Med Virol 2001. [DOI](https://doi.org/10.1002/jmv.1045)
- Eccles R, Understanding the symptoms of the common cold and influenza, Lancet Infect Dis 2005. [DOI](https://doi.org/10.1016/S1473-3099(05)70270-X)
- Blomqvist A, Engblom D, Neural Mechanisms of Inflammation-Induced Fever, Neuroscientist 2018. [DOI](https://doi.org/10.1177/1073858418760481)
- Blomqvist A, Inflammation-induced fever depends on prostaglandin E2 production by brain endothelial cells and EP3 receptors in the median preoptic nucleus of the hypothalamus (editorial), Acta Physiol (Oxf) 2024. [DOI](https://doi.org/10.1111/apha.14238)
- Barragan-Iglesias P et al., Type I interferons act directly on nociceptors to produce pain sensitization, J Neurosci 2020. [DOI](https://doi.org/10.1523/JNEUROSCI.3055-19.2020)
- Bin NR et al., An airway-to-brain sensory pathway mediates influenza-induced sickness, Nature 2023. [DOI](https://doi.org/10.1038/s41586-023-05796-0)
- Uyeki TM et al., Influenza, Lancet 2022. [DOI](https://doi.org/10.1016/S0140-6736(22)00982-5)
- Van Goethem N et al., A systematic review and meta-analysis of host genetic factors associated with influenza severity, BMC Genomics 2021. [DOI](https://doi.org/10.1186/s12864-021-08240-7)
- Setar L, Coates B, Age-Dependent Differences in the Antiviral Response of the Respiratory Epithelium, Viruses 2026. [DOI](https://doi.org/10.3390/v18070780)
- Dadonaite B et al., Filamentous influenza viruses, J Gen Virol 2016. [DOI](https://doi.org/10.1099/jgv.0.000535)
- Matsukura S et al., Expression of IL-6, IL-8, and RANTES on human bronchial epithelial cells, NCI-H292, induced by influenza virus A, J Allergy Clin Immunol 1996. [DOI](https://doi.org/10.1016/s0091-6749(96)80195-3)
- Adachi M et al., Expression of cytokines on human bronchial epithelial cells induced by influenza virus A, Int Arch Allergy Immunol 1997. [DOI](https://doi.org/10.1159/000237584)

Other: Couch RB, Orthomyxoviruses, in Medical Microbiology, 4th ed., chapter 58, https://www.ncbi.nlm.nih.gov/books/NBK8611/
