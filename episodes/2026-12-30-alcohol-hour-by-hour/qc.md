# Quality checks - What Alcohol Does to Your Body, Hour by Hour (Dec 30, 2026)

Long-form, 1920x1080, BodyScope. Every check below was run on the finished file, not on an
intermediate one. Numbers are filled in from the tool output.

## The script
- `lint.py`: 48 sentences, 916 words, 30 quoted facts, 6 values computed in code, description 4,894 bytes.
  Every number spoken or drawn is either in a quoted fact, computed in `make_spec.py`, or listed
  in `allowed_numbers` with the reason it is allowed.
- Health rules: no dosing, no "you should", no doctor persona, no cure claim. The description ends
  with the sources, the BodyParts3D credit and "Not medical advice."

## The voice
- Kokoro am_puck, one call per sentence, speed 1.0. Narration 324.29 s over 48 sentences; video 326.1 s (5:26).
- Pronunciation was read from `build/phonemes.txt`, not from the English text. Two rounds of fixes:
  round 1 rewrote "duodenum", "jejunum" and "carcinogen" out of the script; round 2 replaced
  "cardiologist" (said as kar-dee-OH-luh-jist) with "heart doctors"; round 3 replaced "estimates"
  (said as the noun, ESS-ti-mits) with "counts".
- `audio.py` checks, all ok: integrated loudness -16.0 LUFS, true peak -1.4 dBFS, no clipping,
  no clicks at the sentence joins, sentence-level spread 0.81 dB, length inside the 3-6 minute window.

## The pictures
- `render.js audit` + `textcheck.py`: 1,037 on-screen texts, 0 notes. Nothing is on screen for less
  than 3.5 s, nothing overlaps, nothing sits outside the frame, and nothing sits under the caption band
  (that last rule was added today, after the check missed two texts the caption covered).
- Charts were re-checked against the numbers they draw: the three blood-alcohol curves peak at
  77.4 / 61.7 / 50.3 mg/dL at 36 / 54 / 62 minutes, and the plotted points land on those axes;
  the recovery bars are in the ratio of their values; the 90 percent liver bar is 90 percent of its track.
- 3D anatomy: BodyParts3D 3.0 meshes (CC BY-SA 2.1 Japan), loaded without Blender.

## The file
- `qc.py` on video.mp4: all nine checks ok. h264 1920x1080 30 fps yuv420p, aac 48 kHz, 9,783 frames
  (every frame), 326.1 s, picture and sound end together, 65.8 MB, -16.0 LUFS, true peak -1.5, no black frames.
- Chapter times were re-derived from the final timeline and checked against the scene starts in code:
  every chapter lands between 0.00 s and 0.95 s before its scene.

## Independent fact-check
- A separate agent re-opened every paper itself (PubMed, publisher pages, IARC, NIAAA) and redid the
  arithmetic in Python. Round 1: FIX NEEDED, six items plus seven smaller ones.
  What it caught:
  1. "Ninety people drank beer then wine, and wine then beer" - only 62 of the 90 drank both orders;
     28 were controls who drank one drink per day (Kochling 2019).
  2. "acetaldehyde causes cancer in animals" - out of date: IARC classed acetaldehyde from alcohol
     as carcinogenic to humans (Group 1) in 2009.
  3. "scanned while they drank" - the scans were before and after drinking, not during (Biller 2009).
  4. The beer bar in the water chart was drawn at 12 percent of the wine bar under a label saying
     there was no difference; it now draws at zero.
  5. The video stated the sleep-onset finding as settled while citing a review that disagrees;
     the disagreement is now on screen.
  6. "cardiologist" was mispronounced.
  Smaller: the 8 percent of the world is 2009's population, the study drink was vodka and tonic,
  the chart legend covered two of the three peaks, the recovery bars had no dose anchors, the sleep
  chart drew dream sleep below deep sleep, the food line understated what food does, and the
  thumbnail text in the spec did not match the rendered cover. All were fixed.
- Round 2 on the rebuilt video: FIX NEEDED again, and it confirmed all seven changes above had landed.
  What it caught: the chapter times in the description were still those of the shorter first cut
  (10 of 12 were 3 to 8 s early); the NIAAA attribution in the myths scene and the second line of the
  end card were behind the caption band; and "estimates" was spoken as the noun. All four were fixed,
  the narration re-recorded and the video rendered again. I verified each fix myself on the final file:
  chapter times in code, the two cards in frames at 307 s and 323 s, the phoneme line for that sentence.

## What was not verified
- Which BodyParts3D file is the jejunum rather than the ileum could not be confirmed from an ontology
  service (the proxy refuses ebi.ac.uk); the labelled organs were checked visually instead.
- NIAAA says there is no way to sober up faster and that there are no quick cures, but does not name
  cold showers or walks; the crossed-out cards now carry that quote rather than a claim per item.
