# Quality checks - Why Do We Get Hiccups? Count the Ones in This Video (Jan 1, 2027)

Vertical Short, 1080x1920, BodyScope. Every check below was run on the finished file, not on an
intermediate one.

## The script
- `lint.py`: 16 sentences, 184 words, 25 quoted facts, 2 values computed in code, 138 texts drawn on screen,
  description 3,214 bytes. Every number spoken, drawn or written is in a quoted fact, computed in `make_spec.py`,
  or listed in `allowed_numbers` with the reason. New today: a Short's sentence without captions is refused.
- Health rules: no remedy, no dose, no "when to see a doctor", no product. What hiccups are for is not known, so
  every idea carries NOT PROVEN from its first to its last frame and the recap says "None of them is proven yet".
  The description ends with the sources, the BodyParts3D credit and "Not medical advice."

## The voice and the hiccups
- Kokoro am_puck, one call per sentence, speed 1.0. Narration ends at 67.83 s, video 69.43 s.
- `audio.py`: -16.1 LUFS, true peak -1.5 dBFS, no clipping, no clicks, sentence spread 0.67 dB.
- `asr_mix.py`: two speech recognisers listened to the finished sound; every word was understood.
- The eight hiccup sounds are computer-made and were tuned with two sound taggers (AudioSet classes): both call
  every version used "Hiccup" first. They sit in gaps between sentences and the music stops for each one.
- Count: 8 sounds and 8 HIC! signs, at 0.3, 8.7, 20.8, 29.2, 34.6, 43.0, 53.9 and 63.8 s. The answer in the
  description is 8.

## The pictures
- `render.js audit` + `textcheck.py`: 74 texts, 0 notes; the shortest stays 1.5 s; no overlaps, nothing outside
  the frame or under the captions.
- The pull of the diaphragm is drawn larger than life so that it can be seen on a phone; lungs, heart and stomach
  move with it.
- Drawn and marked ILLUSTRATION: vocal cords from above, nerves, drink, milk and bubbles, unborn baby with cord
  and placenta, tadpole.

## The file
- `qc.py`: 69.43 s, 2,083 frames, H.264 1080x1920 at 30 fps, AAC 48 kHz, 46.6 MB, picture and sound end together,
  no black frame. Looked through at 2 frames a second, and closer at the cuts and the hiccups.
- Cover: 1080x1920, words readable at phone size, same model and light as the video.

## Independent fact-check
A separate agent that had not seen the work and was told only where the files are.
- Round 1: FIX NEEDED. It found no wrong fact: every claim held against the papers it opened itself. What had to
  change was in the pictures and the text around them:
  1. the last sentence, "Follow BodyScope for more.", had no captions;
  2. the umbilical cord had a gap at the belly and a loose end behind the neck. It now starts inside the belly,
     has one vein and two arteries, and ends on a drawn placenta;
  3. the bubble of swallowed air rose past the mouth to the forehead. It now leaves through the mouth;
  4. the DIAPHRAGM label in the reflex scene ended on the lung; the VOCAL CORDS and GILLS labels slid off what they
     name while the camera moved. All four end points were moved and looked at again;
  5. the swollen stomach tore away from the gullet and rose above the diaphragm. The joint now stays fixed and the
     stomach grows sideways and down;
  6. one source was listed with "et al." although it has a single author.
  Also changed on its remarks: dark splinters in the armpits of the glass body (holes in the mesh, closed), dark
  flecks in the drink, "dashed = hiccup in the study" in the strip of brain waves, and Guinness's own news page
  added as a source because it says "68 years" in words.
- Round 2, on the redrawn video: PASS, nothing that must be fixed. All eight items gone, its own count again 8 by
  sound and by picture, all links well formed, every sentence of the description checked against its source.
- After round 2 four of its optional remarks were taken over, and only the five pieces they touch were drawn again
  (25 to 35 s and 40 to 55 s; the sound did not change): the two flaps of the tadpole's valve close in front of its
  windpipe instead of around it; the year counter reaches 1990 before "68 YEARS" appears; two HIC! signs moved off the
  left edge; the description says "8 hiccups you can hear", because some movements on screen are silent. Checked by
  us on the final file, not by the agent again.

## What was not verified
- Pillai & James 1990 and Aubignat 2026 could only be read as abstracts.
- "Until about week 26 they are the main movement the diaphragm makes" (description) rests on one study, Pillai &
  James 1990. "Often only its left half" has a second source now (the checker found one: left side in 80% of cases).
- Nobody but software has listened to the hiccup sounds: two sound taggers and two speech recognisers.
