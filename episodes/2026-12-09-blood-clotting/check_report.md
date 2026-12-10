# Independent fact-check (step B): How Your Blood Clots After a Cut

- Episode: `episodes/2026-12-09-blood-clotting/` (BodyScope long-form). Posts Thu 2026-12-10 16:00 ET.
- Checked Wed 2026-12-09, around 19:10 ET, about 21 hours before posting.
- Checked: video.mp4, thumbnail.jpg and copy.md. I also used spec.json, make_spec.py and build/ (timings, phonemes, shots.log) to find where things are.
- I did my own research first and read research.md only afterwards.
- I edited nothing in the episode, committed nothing and did not touch the topic queue.

## VERDICT: FAIL (fix, then re-check)

Two spoken claims are wrong as worded, and one of them is also on screen. Each fix changes only one to three words. They do need a narration re-synthesis and a `SKIP_SHOTS=1` rebuild. Everything else checked out:

- every other number
- the cascade vs cell-based framing
- the stated uncertainties
- the explain-not-advise rule
- the description ending
- licensing
- format, chapters and audio

---

## Required fixes

### R1. Fibrinogen is 2–4 g per liter of PLASMA, not per liter of blood

**Where**
- Narration sentence 33, 2:37.92–2:44.44. This appears in:
  - video.mp4
  - copy.md: the narration script line "2:37.92", caption line 33 and phoneme block [33]
  - make_spec.py lines 123–124, `say("fgn", …)`, which becomes spec.json `sentences[33]`
- On-screen panel title, same time span: make_spec.py line 293, `panel("fgn", …)`, which becomes the spec.json fx panel with span [33, 33].

**Spoken**
- Wrong: "Thrombin's main target is fibrinogen, which your blood carries at about two to four grams in every liter."
- Correct: "Thrombin's main target is fibrinogen, which your blood plasma carries at about two to four grams in every liter."
- Caption: `Thrombin's main target | is *fibrinogen*, | which your blood plasma carries | at about *2 to 4 grams* | in every liter.`

**On screen**
- Wrong: "FIBRINOGEN: 2–4 G PER LITER"
- Correct: "FIBRINOGEN: 2–4 G/L OF PLASMA"
- Fit check: I measured this with the pipeline font (ArchivoBlack, 34 px, centred on the panel at x 1340). The title box spans x 1000–1680, which clears the BODYSCOPE watermark (x ≥ 1697). Do not use "…2–4 G PER LITER OF PLASMA": it runs to x 1768 and hits the watermark.

**Source**
- Weisel JW & Litvinov RI, *Fibrin Formation, Structure and Properties*, Subcell Biochem 2017. This is already in the description. PMC5536120, doi:10.1007/978-3-319-49674-0_13.
- It says fibrinogen is "normally present in human blood plasma at a concentration of about 1.5–4 g/L". The 2–4 g/L reference range is measured in plasma.

**Math** (Python, `/tmp/fc_bc/calc/checks.py`)
- Plasma is (1 − hematocrit) of blood volume.
- At Hct 0.40, a liter of whole blood holds 1.20–2.40 g of fibrinogen. At Hct 0.45 it holds 1.10–2.20 g.
- So "two to four grams in every liter" of blood overstates the amount by about 1.7–1.8 times.

**Why the producer had it**
- spec facts and research.md quote Chapin & Hajjar 2015: "circulates in whole blood at concentrations of 2–4 mg/mL". That wording is loose, because the number is the plasma value.
- Please also replace that fact entry in make_spec.py with the Weisel & Litvinov plasma quote.

### R2. Only one of the "two enzyme machines" makes thrombin

**Where**
- Narration sentence 28, 2:10.44–2:17.94. This appears in:
  - video.mp4
  - copy.md: the narration line "2:10.44", caption line 28 and phoneme block [28]
  - make_spec.py lines 108–109, `say("burst", …)`, which becomes spec.json `sentences[28]`
- The big caption "TWO ENZYME MACHINES" (around 2:13–2:15) comes from this caption.

**Text**
- Wrong: "Then, on the surface of the switched-on platelets, those helpers build two enzyme machines that make thrombin on a massive scale."
- Correct: "Then, on the surface of the switched-on platelets, those helpers build two linked enzyme machines that, together, make thrombin on a massive scale."
- Caption: `Then, on the surface | of the switched-on platelets, | those helpers build | *two linked enzyme machines* | that, together, make thrombin | on a *massive scale.*`

**Sources** (both are already in the description)
- Mann KG, Brummel K & Butenas S, *What is all that thrombin for?*, J Thromb Haemost 2003, doi:10.1046/j.1538-7836.2003.00298.x. The abstract says the activated cofactors "form the intrinsic FX activator (FVIIIa-FIXa) and prothrombinase (FVa-FXa) which generate the bulk of FXa and thrombin".
  - So the VIIIa + IXa machine makes factor Xa, and the Va + Xa machine makes thrombin.
- Dahlbäck B & Villoutreix BO, FEBS Lett 2005, doi:10.1016/j.febslet.2005.03.001: "VIIIa and Va, cofactors in the activation of factor X and prothrombin, respectively".

**Why it matters**
- The next sentence (29) says that in hemophilia "one of those machines can't be built, so the big wave never comes".
- Hemophilia A or B removes the VIIIa + IXa machine. That machine does not make thrombin itself. It feeds Xa to the machine that does.
- With the current wording, a viewer would expect the other machine to keep making thrombin. "Linked … together" closes that gap.
- The panel art (IXa + VIIIa, Xa + Va) is already correct.

### Steps after the fixes
1. Edit make_spec.py: lines 108–109 and 123–124, line 293, and the fibrinogen fact entry. Then regenerate spec.json.
2. Re-synthesize the narration (Kokoro am_puck, same voice_lex).
   - "plasma" and "linked" should need no respelling.
   - Check build/phonemes.txt: "plasma" should read plˈæzmə.
3. Rebuild with `SKIP_SHOTS=1`. The 3D plates do not change.
4. Recompute every chapter time from the new build/timings.json.
   - Sentences 28 and 33 get about 1 s longer in total, so the chapters from 2:37 onward will probably move by about a second (likely 2:38, 3:17, 3:49, 4:18, 4:42).
   - Use the computed values, not these guesses.
   - Then update the description chapters and regenerate the copy.md script, captions and phonemes.
5. Send the new build back for a step-B re-check.

The description prose itself needs no change for R1 or R2: it never says "two machines" and never gives the fibrinogen number.

---

## Must-do at step C (posting, not a video fix)
- `config/publish.json` sets `"youtube": {"type": "short"}`.
- This episode is long-form, so it must be posted as YouTube type **"video"** (copy.md's header says so too). Posting with the config default would be wrong.

---

## Optional suggestions (not blocking)

**S1.** Sentence 25 (1:57.19): change "together they make the first trace of thrombin" to "together they **set off** the first trace of thrombin".
- Tissue factor + VIIa makes factors Xa and IXa, and Xa makes the first thrombin.
- Mann 2003: "During an initiation phase, small amounts of factor (F)Xa, FIXa and thrombin are generated."
- Worth doing only because the narration is being re-synthesized anyway.

**S2.** Label the tPA "500 times" as a lab figure. It is a test-tube kinetics number.
- Chapin & Hajjar 2015, doi:10.1016/j.blre.2014.09.003: "approximately 500-fold increase in catalytic efficiency of plasminogen activation compared to tPA in the fluid phase".
- Every other lab-only number in the video is labeled, but this one is not. Options:
  - Sentence 50 (4:09.00): "In lab tests, bound to fibrin, T P A works about five hundred times more efficiently, …"
  - Tag the panel "ON FIBRIN: ~500 TIMES MORE EFFICIENT" as "ILLUSTRATION · LAB".
  - In the description, add "the tPA boost" to "Some numbers come from lab studies (…)".

**S3.** On-screen "FROM ~12 H: EDGE CELLS CRAWL IN" (4:23.43–4:29.67, make_spec.py line 325): change to "~12 H: EDGE CELLS SWITCH ON".
- The source dates activation to 12 h, not crawling. Wilkinson & Hardman 2020, doi:10.1098/rsob.200223: "As early as 12 h post-injury, keratinocytes are activated".
- The narration already says this correctly.
- Fit check: the new title spans x 1016–1664. The current one ends at x 1709, touching the watermark.

**S4.** Layout polish. Nothing is hidden or unreadable.
- a. 1:33–1:45, "THE CLASSIC CASCADE (A LAB MAP)" panel: the FIBRIN chip sits on the ILLUSTRATION tag, and the "TISSUE FACTOR + VII" chip runs into the panel's right border.
- b. About 2:27–2:37, thrombin chart: the "CLOT FORMS: UNDER 5% MADE" label crosses the dashed clot-time line.
- c. 3:36.8–3:43.6, "PROTEIN C DISABLES V + VIII" panel: the "THROMBIN, NOW A BRAKE" and "PROTEIN C" chips overlap.
- d. Two title boxes end flush against the BODYSCOPE watermark: "LACKING XII: NO EXCESS BLEEDING" (about 1:41–1:45) and "FROM ~12 H: EDGE CELLS CRAWL IN" (4:23–4:30).

**S5.** Sentence 40 (3:19.63), "Built-in brakes switch clotting off once a sufficient clot has formed."
- This closely follows Wilkinson & Hardman 2020, so it is not wrong.
- But the brakes named next (antithrombin, prostacyclin, thrombomodulin and protein C on healthy lining) work all the time. Mainly they keep clotting local, which is the title's question. The description already says "keep it local".
- Suggested wording: "Built-in brakes keep clotting local, and switch it off once a sufficient clot has formed."

**S6.** Sentence 29 (2:18.06), "so the big wave never comes", and the panel "HEMOPHILIA A OR B: NO BIG WAVE".
- This is true for severe hemophilia. Mann 2003: hemophilia A or B blood "has no ability to generate the intrinsic FXase".
- Many people with hemophilia have some factor left. The ISTH severity grades are severe <1%, moderate 1–5% and mild >5–<40% of normal (Blanchette 2014, doi:10.1111/jth.12672).
- Optional wording: "so the big wave is weak or never comes".

**S7.** The open-questions ending relies on the 2017 review plus Wilkinson & Hardman 2020. That is fine.
- If you want something newer: Yong & Toh argue that the cascade and cell-based models do not fully explain clotting during inflammation. They propose adding innate-immune signals on top (Blood 2023, doi:10.1182/blood.2023021166; J Thromb Haemost 2024, doi:10.1016/j.jtha.2024.05.014).
- That is one group's proposal. Use it as "scientists are still adding to the picture", not as a replacement model.

**S8.** US spelling in the description, to match the rest of the copy:
- "labelled illustrations" → "labeled illustrations"
- "Platelets, proteins, fibres and cells" → "Platelets, proteins, fibers and cells"
- Leave the journal names "(J) Thromb Haemost" as they are.

**S9.** Atlas: build/shots.log lists the middle-ear bones (Malleus.r, Incus.r, Stapes.r) among the objects in all four renders (hand, finger, marrow, body).
- They are not the banned inner-ear model. They carry the same custom properties as Femur and Hip bone (the BodyParts3D skeleton set), which the Cochlea, Vestibule and Tympanic membrane objects do not. They are also far too small to see.
- To remove any doubt in future, add `malleus|incus|stapes|tympanic` to the exclusion regex in pipeline/shots.py and verify.py.

**S10.** Teaching aid that goes with R2: in the "3 · THE THROMBIN BURST" panel, show what each machine makes: "IXa + VIIIa → Xa" and "Xa + Va → THROMBIN".

---

## Claims checked and found correct

Sources marked "in desc." are already in the video description. I opened every source listed. The math was done in Python (`/tmp/fc_bc/calc/checks.py`, output in checks_output.txt).

| Time | Claim (spoken and on screen) | Verdict and source |
|---|---|---|
| 0:11, 2:26, 2:32 | "In lab measurements" the clot forms when less than 5% of thrombin is made, and more than 95% comes after. On screen: "CLOT FORMS AT < 5%… / LAB MEASUREMENTS", the chart is titled "(LAB)", and "MORE THAN 95% COMES AFTER THE CLOT". | OK. Mann 2003 (in desc.), abstract: fibrin forms "when only 5-10 nM thrombin has been produced… the vast majority (greater than 95%) of thrombin is produced after clotting". Brummel 2002 (PMID 12070020) whole-blood data: 5–26 nM out of about 851 nM total = 0.6–3.1%. The framing as a lab finding is honest, and the curve is marked as an illustration. |
| 0:33 | Platelets are fragments of bone-marrow megakaryocytes, with no nucleus. | OK. Yun 2016 (in desc.), doi:10.1155/2016/9060143. |
| 0:41 | "about a hundred billion… every day, over a million every second". On screen: "~100 BILLION A DAY / OVER 1 MILLION EVERY SECOND". | OK. Yun 2016: "10^11 platelets daily". Machlus & Italiano 2013, doi:10.1083/jcb.201304054. Math: 1e11 / 86,400 s = 1,157,407 per second. On "Your marrow makes": a 2017 mouse study put about half of platelet release in the lungs (Lefrançais, Nature, doi:10.1038/nature21706). A 2024 study found the marrow is the main site and the lung contributes only marginally at steady state (Asquith et al., Blood, doi:10.1182/blood.2023020895). OK as is. |
| 0:46 | 150,000–400,000 platelets per cubic millimeter. | OK. Yun 2016: 150–400 × 10^9/L. Math: 150e9 / 1e6 µL = 150,000 per µL (1 µL = 1 mm³). |
| 0:25 | Vessels contract immediately and a clot starts. | OK. Wilkinson & Hardman 2020 (in desc.): "Immediately after injury, damaged blood vessels rapid[ly] contract and a blood clot forms". |
| 1:01–1:13 | In fast-flowing blood, vWF makes the first catch. "In lab flow experiments" it stretches from a ball into a strand above a flow threshold. Tagged LAB FLOW EXPERIMENTS. | OK. Schneider 2007 PNAS (in desc.), doi:10.1073/pnas.0608422104: unfolding above a critical shear rate, in microfluidic experiments. Yun 2016: vWF bridging under high shear. |
| 1:13–1:27 | Platelets touch collagen, change shape and release ADP and thromboxane; a receptor grabs fibrinogen to link platelets. | OK. Yun 2016: GP IIb/IIIa binds fibrinogen and cross-links platelets. |
| 1:33–1:45 | The cascade is "a lab map". Factor XII is crucial in a test tube, but people lacking it don't bleed excessively. | OK. Renné 2012 Blood (in desc.), doi:10.1182/blood-2012-07-292094. |
| 0:17, 1:45–2:24 | Framing: the classroom cascade "isn't quite what happens in a real cut". Then the cell-based sequence: TF + VII → a trace of thrombin → platelets plus V and VIII → a burst on the platelet surface; hemophilia. | OK, apart from the R2 wording. Hoffman & Monroe 2001 (in desc.) and Mann 2003. This is still the reference framework: 2023–2026 reviews build on it (Yong & Toh, BJH 2026, doi:10.1111/bjh.70258: "spans all phases of the cell-based model of coagulation"). |
| 1:47–1:57 | Tissue factor sits in the outer vessel wall, a "hemostatic envelope". | OK. Drake 1989 (in desc., PMID 2719077): TF in vascular adventitia, "a hemostatic 'envelope'". |
| 2:37 | Fibrinogen at 2–4 g per liter of "blood". | **Wrong, see R1.** |
| 2:32 | More thrombin makes a more stable clot. | OK. Chapin & Hajjar 2015 (in desc.): "higher thrombin concentrations generate more stable clots". |
| 2:44–3:02 | Thrombin snips fibrinogen, fibrin builds branching fibers into a 3D net, cells get trapped, and factor XIII cross-links it. | OK. Weisel & Litvinov 2017; Chapin & Hajjar 2015. |
| 3:02–3:15 | Core and shell, filmed in living mice. Tagged "ILLUSTRATION · MICE". | OK. Stalker 2013 Blood (in desc.), doi:10.1182/blood-2012-09-457739: "Thrombin activity and fibrin formation were found primarily in the innermost core." |
| 3:19–3:29 | Antithrombin shuts down thrombin; prostacyclin keeps platelets from clumping. | OK. Wilkinson & Hardman 2020. See S5 for the "switch off" wording. |
| 3:31–3:47 | Thrombin binds thrombomodulin, switches sides, activates protein C, and protein C disables V and VIII. | OK. Dahlbäck & Villoutreix 2005 (in desc.). |
| 3:48–3:58 | The clot contracts; "in lab studies" red cells are squeezed into many-sided shapes that seal. Tagged LAB STUDIES. | OK. Cines 2014 Blood (in desc.), doi:10.1182/blood-2013-08-523860. |
| 4:00–4:16 | The vessel lining releases tPA, which makes plasmin; bound to fibrin it works about 500 times better. | OK. Chapin & Hajjar 2015. See S2 on labeling it a lab figure. |
| 4:17–4:41 | The clot is a scaffold; platelet growth factors act; skin cells switch on from 12 h; fibroblasts follow; remodeling takes years; a scar reaches up to 80% strength. | OK. Wilkinson & Hardman 2020. See S3 on the on-screen 12 h title. |
| 4:41–4:56 | Open questions: a 2017 review says some basic aspects remain unknown, and what stops migration is "undetermined". | OK. Weisel & Litvinov 2017: "remains unknown, including some basic aspects of clotting, fibrinolysis". Wilkinson & Hardman 2020: "via an undetermined mechanism". |

**Title and hook:** honest. The video covers both halves of the title: the steps, and the reasons it stays local (sequestered TF, high-shear vWF, the brakes). The hook's "less than five percent" pays off at 2:26 with the lab qualifier.

**Thumbnail** (1280x720): it shows the Z-Anatomy left hand with a glowing fingertip cut and a magnified fibrin-net circle tagged ILLUSTRATION, with the text "LIQUID TO SOLID". It is honest and matches the content.

## Technical checks
- ffprobe video.mp4:
  - h264 1920x1080 at 30 fps; AAC 48 kHz stereo.
  - Duration 311.83 s (5:11.83), within 3–6 min. Size 47.4 MB.
- thumbnail.jpg: 1280x720.
- Chapters: all 8 match the sentence starts in build/timings.json (0:00, 0:25, 1:33, 2:37, 3:16, 3:48, 4:17, 4:41). Every chapter is at least 10 s; the shortest is 24.4 s.
- Frames:
  - I extracted one frame every 5 s from 0 to 311.5 s, plus every chapter time, 22 sentence midpoints and zooms on small text.
  - No wrong numbers or typos.
  - Every drawing is in a bordered panel tagged ILLUSTRATION, with LAB, MICE or LAB FLOW EXPERIMENTS where that applies.
  - Only minor overlaps (S4).
  - The big captions match the spoken words.
- Audio:
  - About 10 ms audio-video offset.
  - No clipped sentence ends: the worst tail is −41 dB relative to the sentence peak. The last word ends around 309.8–310.2 s.
- Anatomy: Z-Anatomy objects only. No kidney or inner-ear models (see S9 on the ossicles). The renal vessels in the body shot are vascular curve objects, not the kidney model.

## Copy and rules
- Explain, not advise: no advice wording and no doctor persona. The close asks for a comment and a subscribe.
- The description ends with the 12 sources, then the Z-Anatomy credit line word for word (checked as a string match), then "Education only. Not medical advice." This matches the rule.
- No angle brackets. The description is 3,690 characters; the title is 74 characters, under the 100 limit; tags total 184 characters. There are 6 hashtags, and no #shorts.
- All 12 source DOIs and PMIDs resolve to the right papers.
- Where the cited evidence is lab-only or mouse-only, both the video and the description say so, apart from tPA (S2).

## Pronunciation
I read the copy.md and build/phonemes.txt phonemes for every term on the list:

| Term | Phonemes | Sounds like |
|---|---|---|
| thrombin | θɹˈɑːmbɪn | |
| fibrinogen | fˈaɪbɹˈɪnədʒən | fy-BRIN-uh-jen |
| von Willebrand | vˈɑːn wˈɪlɪbɹˌænd | |
| megakaryocytes | mˌɛɡəkˈæɹɪəsˌaɪts | |
| thrombomodulin | θɹˈɑːmboʊmˈɑːdʒuːlˌɪn | |
| plasmin | plˈæzmɪn | |
| plasminogen | plˈæzmˈɪnoʊdʒən | |
| tPA | tˌiːpˌiːˈeɪ | T-P-A |
| antithrombin | ˌæntɪθɹˈɑːmbɪn | |
| prostacyclin | pɹˈɑːstɐsˌaɪklɪn | |
| fibrin | fˈaɪbɹˈɪn | |

All are fine. After the fix, re-check that "plasma" reads plˈæzmə.

## Compared with research.md (read after my check)
- The producer's sources are the right ones, and they are quoted accurately.
- R1 comes from taking Chapin & Hajjar's loose "whole blood" wording at face value.
- For R2, research.md already noted that the two complexes make FXa and thrombin respectively ("together they make the thrombin"), but the script lost the "together".
- I found nothing else that contradicts research.md.

## Process notes
- The daily prompt's model rule names Fable 5.2 (max) for every step. This check ran on Opus 5.5. I'm flagging it so the router or Michael can decide whether that matters.
- Tools used: PubMed connector, web fetch on PMC pages, ffmpeg/ffprobe, Python (PIL, numpy, soundfile, librosa), and headless Blender for atlas object provenance.
- Direct NCBI E-utilities calls were blocked by the proxy (403), so I went through the PubMed connector instead.
- My working files are in /tmp/fc_bc/ (frames, contact sheets, checks.py). None are in the repo.
