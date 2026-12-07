# Independent fact-check, round 2 (step B) - BodyScope Short 2026-12-07, "flu-inside-you"

Checked 2026-12-07 by an independent checker that did not see how the episode was made or revised.
File checked: `video.mp4`, sha256 `1266e54ab484033af54dc20e38ebb82dff9b6ed2169d751babd0ef35dbb75126`
(73.47 s), with `thumbnail.jpg` and `copy.md`.

Order of work: I formed my own verdict from the video, the thumbnail, `copy.md` and my own source checks
first. Only then did I open `check_report.md` (round 1), and after that `research.md`, `spec.json` and
`qc-report.md` to compare. Nothing in the repo was edited or committed; this file is the only thing written.
Nothing was posted.

## 1. VERDICT: PASS

The current video can be posted as it is. Every spoken and on-screen claim matches a primary source I opened
myself, each is stated with the right certainty, and all four required fixes from round 1 are in the video
exactly as specified (narration, captions and labels). Nothing new was broken by the rebuild.

### One optional copy edit (copy-only, no re-render, does not block posting)

- **Description, "the leading explanation" -> "a leading explanation".** The narration and caption now say
  "a leading explanation for the ache"; the description still says "the leading explanation".
  - Is it wrong? No. The source supports a hedged statement either way ("there is much evidence", "may
    explain": Eccles 2005), and "the leading explanation" is the channel's own formula for unsettled science.
  - Why change it anyway: the narration was softened on purpose in round 1 because a second route has been
    shown in mice (interferon acting directly on pain nerves; that paper says viral aches are not "well
    understood": Barragán-Iglesias 2020). The description should not sound more certain than the narration.
  - Exact edit, in the "YouTube description" of `copy.md` and in `spec.json` -> `metadata.description`
    (the two hold the same text, so change both):
    - from: `cytokine-driven prostaglandin E2 in skeletal muscle is the leading explanation for the deep ache`
    - to: `cytokine-driven prostaglandin E2 in skeletal muscle is a leading explanation for the deep ache`
  - The new wording is the one already verified in the narration, so this edit needs no further check.
    If it is skipped, the description is still accurate.

## 2. Round 1 fixes, checked in the current video

Spoken words were confirmed by speech recognition on the mp4's own audio (section 5), captions and labels
by eye on frames from the mp4.

| round 1 item | what the current video has | time (s) | result |
|---|---|---|---|
| Fix 1, line 17 | Spoken: "Why the same flu flattens one person and spares another is still not fully explained." Captions "IS STILL" / "NOT FULLY EXPLAINED." Label "WHY SEVERITY DIFFERS: STILL NOT SETTLED" | 64.8-70.0 | applied correctly |
| Fix 2, line 7 | Spoken: "In one model, it starts producing them about six hours in, for about five hours more." Captions "IN ONE MODEL," / "IT STARTS" / "PRODUCING THEM" / "ABOUT 6 HOURS IN," / "FOR ABOUT" / "5 HOURS MORE." | 23.5-28.6 | applied correctly |
| Fix 2, line 8 | Spoken: "In that model, a single infected cell seeded about twenty-two more." Captions "IN THAT MODEL," ... "22 MORE." Label "MODEL ESTIMATE: ONE CELL, ABOUT 22 MORE" | 28.8-32.8 | applied correctly |
| Fix 2, label | "MODEL: ~6 H, THEN ~5 H", one line, readable, clear of the illustration caption | 20.5-28.5 | applied correctly |
| Fix 3, line 10 | Spoken: "In volunteers, shedding peaked on day two, and averaged just under five days." Captions match. Label "VOLUNTEER STUDIES: / SHEDDING PEAKED DAY 2 / AVERAGE ABOUT 4.8 DAYS" | 36.6-41.0 | applied correctly |
| Fix 4, line 3 | Spoken: "Many flu viruses are spheres about one hundred nanometres wide, covered in spikes." Captions "MANY FLU VIRUSES" / "ARE SPHERES" / "ABOUT 100" / "NANOMETRES WIDE," / "COVERED IN SPIKES." | 8.0-13.3 | applied correctly |
| Item 5, virus drawing | 8 separate gene strands of similar size (1 in the middle, 7 around), counted in code in 8 frames between 8.3 and 13.1 s; label still "FLU VIRUS: 8 GENE SEGMENTS INSIDE · ILLUSTRATION" | 8.0-13.4 | applied |
| Item 6, label | "ONE STUDY, 19 VOLUNTEERS: / NASAL IL-6 + INTERFERON ALPHA / PEAKED ON DAY 2" | 44.4-48.6 | applied |
| Item 7, line 15 | Spoken: "... a leading explanation for the ache." Captions "A LEADING" / "EXPLANATION" / "FOR THE ACHE." | 54.4-59.8 | applied in the video; description not changed (see section 1) |
| Item 8, line 5 | Spoken: "Eight gene segments can reach the nucleus in about an hour." Caption "CAN REACH" | 17.0-20.4 | applied |
| Item 9, pointers | "SECOND SPIKE CUTS MUCUS SUGARS" and "VOLUNTEER STUDIES..." pointers both land on the windpipe | 33.1-41.0 | applied |
| Item 10, line 16 | unchanged ("a tiny nerve cluster behind the nose") | 59.9-64.7 | optional, left alone; acceptable (section 3) |

Nothing new broken: duration 73.47 s (limit 75.0), all 19 lines present and in order, the last line is
complete, every caption chunk matches its spoken line, labels do not overlap each other or the captions,
no black or frozen frames, and `copy.md` (duration line, script, captions, phoneme listing) matches the
rebuilt video. The phoneme listing in `copy.md` is identical to `build/phonemes.txt`.

## 3. Claim by claim (current video)

Journal articles were retrieved through PubMed; full citations with DOI links are in section 7.

| # | time (s) | spoken / on screen | finding | source |
|---|---|---|---|---|
| 0 | 0.0-3.1 | "Your fever and body aches are not the virus hurting you." + "YOUR FEVER IS YOUR OWN ALARM" | Honest. Limited to fever and aches, which the literature attributes to the host's cytokine response; the ache mechanism is hedged later in the video | Eccles 2005 ("the immune response to infection may be the main factor in generating the symptoms, rather than damage to the airway"; systemic symptoms "are related to the effects of cytokines") |
| 2 | 5.7-7.9 | "It starts in the lining of your nose and throat." + "NOSE + THROAT LINING" | OK; pointer lands on the throat lining | Uyeki 2022; Dou 2018 |
| 3 | 8.0-13.3 | "Many flu viruses are spheres about one hundred nanometres wide, covered in spikes." + virus illustration, "SPIKE THAT GRABS", "SPIKE THAT CUTS", "8 GENE SEGMENTS INSIDE" | OK. Drawing shows 8 strands and is marked ILLUSTRATION | Dou 2018 ("spheres with a diameter of ~100 nm or filaments that can reach up to 20 µm"; "the eight vRNAs") |
| 4 | 13.4-16.9 | "One spike grabs a sugar on your cell, and the cell pulls it in." + "SUGARS ON THE CELL" | OK | Dou 2018 ("sialylated glycoconjugates ... Binding to the 'receptor' triggers endocytosis") |
| 5 | 17.0-20.4 | "Eight gene segments can reach the nucleus in about an hour." + "NUCLEUS" | OK, "can" keeps it conditional | Dou 2018 ("can deliver their vRNPs from the cell surface to the nucleus in approximately 1 h") |
| 6 | 20.5-23.3 | "Your own cell then builds the parts for new copies." + "PARTS FOR NEW COPIES" | OK | Dou 2018 |
| 7 | 23.5-28.6 | "In one model, it starts producing them about six hours in, for about five hours more." + "MODEL: ~6 H, THEN ~5 H" | OK, said and labelled as a model | Baccam 2006 ("after a delay of approximately 6 h, infected cells begin producing influenza virus and continue to do so for approximately 5 h") |
| 8 | 28.8-32.8 | "In that model, a single infected cell seeded about twenty-two more." + "MODEL ESTIMATE: ONE CELL, ABOUT 22 MORE" | OK, said and labelled as a model | Baccam 2006 ("a single infected cell could produce approximately 22 new productive infections") |
| 9 | 32.9-36.5 | "A second spike cuts the sugars in your mucus, so copies spread." + "SECOND SPIKE CUTS MUCUS SUGARS" | OK | Dou 2018 ("NA can cleave off the SAs from the glycoproteins within the mucus to facilitate movement of the virus to neighboring cells") |
| 10 | 36.6-41.0 | "In volunteers, shedding peaked on day two, and averaged just under five days." + "VOLUNTEER STUDIES: SHEDDING PEAKED DAY 2 / AVERAGE ABOUT 4.8 DAYS" | OK, said and labelled as volunteer data | Carrat 2008 ("consistently peaked on day 2"; "4.80 days (95% confidence interval: 4.31, 5.29)") |
| 11 | 41.1-43.8 | "Meanwhile, your infected cells are screaming for help." | OK as a plain-words simplification: infected airway cells do release IL-6 and other signals; immune cells add more | Matsukura 1996; Eccles 2005 |
| 12 | 44.1-48.6 | "In volunteers, two of those signals peaked on day two, alongside the fever." + "ONE STUDY, 19 VOLUNTEERS: NASAL IL-6 + INTERFERON ALPHA PEAKED ON DAY 2" | OK, labelled as one study | Hayden 1998 ("19 volunteers"; "peaked early (day 2) and correlated directly with viral titers, temperature, mucus production, and symptom scores"); Carrat 2008 ("Systemic symptoms peaked on day 2"); Kaiser 2001 |
| 13 | 48.7-51.1 | "They reset the thermostat in your hypothalamus." + "HYPOTHALAMUS: THERMOSTAT RESET" | OK and current; pointer lands on the hypothalamus, on the midline below and between the thalami | Eccles 2005 ("signal the temperature control centre of the hypothalamus to increase the thermal set point"); Nakamura 2024; Blomqvist 2024 |
| 14 | 51.2-54.3 | "So you shiver and feel freezing while your temperature climbs." + "SHIVER, SKIN VESSELS NARROW: TEMPERATURE CLIMBS" | OK | Eccles 2005 ("The hypothalamus then initiates shivering, constriction of skin blood vessels, and a sensation of chilliness"; "body temperature was actually rising") |
| 15 | 54.4-59.8 | "The same alarm drives prostaglandins in your muscles, a leading explanation for the ache." + "PROSTAGLANDINS IN MUSCLE" | OK, stated as an explanation, not as fact | Eccles 2005 ("may explain the myalgia"); Barragán-Iglesias 2020 |
| 16 | 59.9-64.7 | "In mice, a tiny nerve cluster behind the nose carries that signal to the brain." + "MICE, 2023: THROAT NERVES SIGNAL THE BRAIN" | OK. Species said in voice, caption and label; year right. Simplified: the nerve cells' endings, not their cell bodies, are behind the nose | Bin 2023 ("a small population of PGE2-detecting glossopharyngeal sensory neurons ... essential for influenza-induced sickness behaviour in mice"; "project to mucosal regions of the nasopharynx") |
| 17 | 64.8-70.0 | "Why the same flu flattens one person and spares another is still not fully explained." + "WHY SEVERITY DIFFERS: STILL NOT SETTLED" | OK; says plainly what is not known | Setar & Coates 2026 ("remain incompletely understood"); Uyeki 2022 ("Host factors (eg, age, genetics, overall health, immune history ...) influence severity") |
| 18 | 70.3-71.9 | "Follow BodyScope for more." + end card "3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0" | OK | - |

Description: every sentence checked against the same sources and found accurate and hedged ("mostly your
own alarm system", "in cell studies", "Modelling of experimentally infected adults found", "In volunteer
challenge studies", "In 19 experimentally infected volunteers", "that work is in mice, not people", "Flu
does damage the airway lining too"). Eccles 2005 supports the last one ("influenza may cause substantial
cellular damage to the respiratory epithelium"). All eight source DOIs resolve to the papers named,
including the 2026 one (Viruses 18(7):780, PMID 42515632). The only difference from the narration is the
one word in section 1.

Up to date: the fever pathway matches 2024 reviews; the mouse finding is from 2023 and is presented as a
mouse finding; the closing line rests on a 2022 seminar and a 2026 review. The 1998, 2006 and 2008 numbers
now carry their conditions (one study, one model, volunteers). I found nothing newer that contradicts a
line in the video.

## 4. Format and rule checks

| check | result |
|---|---|
| ffprobe | 1080x1920, 30 fps, h264 (High) + aac 48 kHz stereo; container 73.473 s, video stream 73.467 s (2,204 frames), audio 73.473 s. Inside 61.0-75.0 s. PASS |
| narration not cut off | the last word ends at about 71.8 s (narration track below -50 dBFS from 71.80 s); the file ends at 73.47 s on a fading music tail; speech recognition returns the full last sentence. PASS |
| audio | mp4 audio matches the build mix (correlation 0.9998 at zero lag); -16.0 LUFS, true peak -1.6 dBFS, no clipped samples; music bed about 16 dB under the voice (measured in the gaps between sentences). PASS |
| video | no black or frozen stretches, no decode errors. PASS |
| hook on frame 0 | "YOUR FEVER IS / YOUR OWN ALARM" at full strength on frame 0 and at 1.0 s. PASS |
| captions | every caption chunk seen matches the spoken line; "HYPOTHALAMUS" is spelled correctly on screen. PASS |
| certainty labels | model: spoken twice and on two labels; volunteers: spoken twice and on two labels; mice: spoken, caption and label. PASS |
| medical advice / doctor persona | none in narration, captions, labels, description, pinned comment or TikTok caption; neutral narrator; no remedies, doses or when-to-see-a-doctor wording. PASS |
| illustrations labelled | "ILLUSTRATION" on both drawn insets (virus 8.0-13.4 s, cell 13.4-28.5 s); the description says they are drawn and not to scale. PASS |
| Z-Anatomy credit | end card "3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0" (70.3-73.5 s); description credit line matches the required wording word for word. PASS |
| atlas models | only Z-Anatomy objects (nasal mucosa, pharynx, epiglottis, trachea, bronchi, lung lobes, hypothalamus, thalamus, brainstem, trapezius, deltoid, rectus femoris, gastrocnemius, soleus); no kidney or inner-ear model. PASS |
| description ending | "Sources:" with 8 entries, then the credit line, then "Education only. Not medical advice." PASS |
| hashtags | exactly 10, first #shorts, last #bodyscope. PASS |
| title | 72 characters, matches the video, not clickbait. PASS |
| thumbnail | 1080x1920 JPEG, "WHY THE FLU / FEELS AWFUL", no factual claim. PASS |

## 5. Pronunciation and spoken words

- I ran speech recognition (Whisper small.en, run locally) on the audio taken from the mp4. The transcript
  matches all 19 script lines word for word, including "aches", "nanometers", "hypothalamus",
  "prostaglandins", "a leading explanation for the ache" and "not fully explained".
- Phonemes (from `copy.md`, identical to `build/phonemes.txt`): hypothalamus is spoken from the respelling
  (hˌaɪpoʊθˈælɪməs), correct. nucleus, mucus, volunteers, model, averaged: correct.
- "nanometres" (nˌænoʊmˈiːɾɚz) and "prostaglandins" (pɹˈɑːstɐɡlˌændɪnz) carry the main stress on a different
  syllable than the dictionary form. Both were recognised correctly by the speech model and stay clear.
  Not a blocker.

## 6. Notes that need no action for this video

- "alongside the fever" (line 12): supported by the Hayden abstract (the two signals "correlated directly
  with ... temperature") and by Carrat 2008 ("Systemic symptoms peaked on day 2"). I could not open the
  Hayden full text to read the day the temperature itself peaked (see limits).
- The cell illustration's moving dots are schematic and are not a count of eight; no label on that inset
  gives a number, and it is marked ILLUSTRATION.
- "SPIKE THAT GRABS" and "SPIKE THAT CUTS" have no pointer or colour key, so the picture does not say which
  drawn spike is which. Nothing on screen is wrong; it is only less clear than it could be.
- Layout only: four labels begin inside the top 230 px that PRODUCTION_STANDARDS asks labels to stay out of
  ("MODEL ESTIMATE...", "ONE STUDY, 19 VOLUNTEERS..." late in its run, "MICE, 2023...", "WHY SEVERITY
  DIFFERS..."; their first text line starts at about 185-215 px). All are readable in the frames. Worth a
  look for the next episode.
- The "WHY SEVERITY DIFFERS" label has a short pointer that ends on the upper arm. The label names no organ,
  so this is not a rule breach.

## 7. How I checked, and limits

- Frames: contact sheets every 0.5 s for the whole video (147 frames), full-resolution stills at every
  label, and code counts for the virus strands.
- Sources opened myself through the PubMed connector. Full text: Eccles 2005 (whole text), Dou 2018 and
  Uyeki 2022 (the passages behind each claim). Abstracts: Baccam 2006, Carrat 2008, Hayden 1998, Bin 2023,
  Setar & Coates 2026, Kaiser 2001, Fritz 1999, Skoner 1999, Gentile 1998, Barragán-Iglesias 2020,
  Matsukura 1996, Nakamura 2024, Blomqvist 2024.
- Limits: Hayden 1998, Baccam 2006 and Carrat 2008 were read as abstracts only (PubMed Central returned no
  full text, and the journal PDF for Hayden could not be fetched from this workspace). Every number in the
  video that comes from those three papers is in their abstracts. Frames were sampled, not all 2,204 viewed.
  The hypothalamus plate was judged from the frames and the object list in `spec.json`; I did not re-render
  the atlas.
- Scratch work is under `/tmp/fc2/` (outside the repo).

## 8. Sources

According to PubMed:

- Dou D et al., Influenza A Virus Cell Entry, Replication, Virion Assembly and Movement, Front Immunol 2018. [DOI](https://doi.org/10.3389/fimmu.2018.01581)
- Baccam P et al., Kinetics of influenza A virus infection in humans, J Virol 2006. [DOI](https://doi.org/10.1128/JVI.01623-05)
- Carrat F et al., Time lines of infection and disease in human influenza: a review of volunteer challenge studies, Am J Epidemiol 2008. [DOI](https://doi.org/10.1093/aje/kwm375)
- Hayden FG et al., Local and systemic cytokine responses during experimental human influenza A virus infection, J Clin Invest 1998. [DOI](https://doi.org/10.1172/JCI1355)
- Gentile D et al., Increased interleukin-6 levels in nasal lavage samples following experimental influenza A virus infection, Clin Diagn Lab Immunol 1998. [DOI](https://doi.org/10.1128/cdli.5.5.604-608.1998)
- Fritz RS et al., Nasal cytokine and chemokine responses in experimental influenza A virus infection, J Infect Dis 1999. [DOI](https://doi.org/10.1086/314938)
- Skoner DP et al., Evidence for cytokine mediation of disease expression in adults experimentally infected with influenza A virus, J Infect Dis 1999. [DOI](https://doi.org/10.1086/314823)
- Kaiser L et al., Symptom pathogenesis during acute influenza: interleukin-6 and other cytokine responses, J Med Virol 2001. [DOI](https://doi.org/10.1002/jmv.1045)
- Matsukura S et al., Expression of IL-6, IL-8, and RANTES on human bronchial epithelial cells, NCI-H292, induced by influenza virus A, J Allergy Clin Immunol 1996. [DOI](https://doi.org/10.1016/s0091-6749(96)80195-3)
- Eccles R, Understanding the symptoms of the common cold and influenza, Lancet Infect Dis 2005. [DOI](https://doi.org/10.1016/S1473-3099(05)70270-X)
- Barragán-Iglesias P et al., Type I Interferons Act Directly on Nociceptors to Produce Pain Sensitization, J Neurosci 2020. [DOI](https://doi.org/10.1523/JNEUROSCI.3055-19.2020)
- Nakamura K, Central Mechanisms of Thermoregulation and Fever in Mammals, Adv Exp Med Biol 2024. [DOI](https://doi.org/10.1007/978-981-97-4584-5_10)
- Blomqvist A, Prostaglandin E2 production in the brainstem parabrachial nucleus facilitates the febrile response, Temperature 2024. [DOI](https://doi.org/10.1080/23328940.2024.2401674)
- Bin NR et al., An airway-to-brain sensory pathway mediates influenza-induced sickness, Nature 2023. [DOI](https://doi.org/10.1038/s41586-023-05796-0)
- Uyeki TM et al., Influenza, Lancet 2022. [DOI](https://doi.org/10.1016/S0140-6736(22)00982-5)
- Setar L, Coates B, Age-Dependent Differences in the Antiviral Response of the Respiratory Epithelium, Viruses 2026. [DOI](https://doi.org/10.3390/v18070780)
