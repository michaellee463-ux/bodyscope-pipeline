# Quality checks - Why Does Your Stomach Growl? It's Running a Cleaning Cycle (Jan 2, 2027)

Vertical Short, 1080x1920, BodyScope. Every check below was run on the finished file.

## The script
- `lint.py`: 15 sentences, 185 words, 20 quoted facts, 9 values computed in code, 149 texts drawn on screen, description
  3,306 bytes. Every number is in a quoted fact, computed in `make_spec.py`, or listed in `allowed_numbers`.
- Health rules: nothing about when to eat, fasting, or which sounds need a doctor. The question is "under or over
  4 hours", so that nobody is invited to post a long fast. The description ends with the sources, the BodyParts3D
  credit and "Not medical advice."

## The voice and the sounds
- Kokoro am_puck, one call per sentence, speed 1.0. Narration ends at 62.82 s, video 64.43 s. "Motilin" is corrected to
  mo-TIL-in with the new `phonemes` field.
- The growls and bubbles are computer-made. In the finished mix a sound tagger (AudioSet classes) calls both open growls
  (start and end) "Stomach rumble" first.
- `audio.py`: -16.0 LUFS, true peak -1.4 dBFS. `asr_mix.py`: two speech recognisers understood every word except the "-ed"
  of "pushed"; "motilin" is heard correctly now.

## The pictures
- `render.js audit` + `textcheck.py`: no overlaps, nothing outside the safe area. Four short headlines stay under 3 s;
  each repeats what the voice says at that moment.
- Squeeze, food, gas, hormone dots, microphones and the sound bars are drawn and marked; speed marked SPED UP.

## The file
- `qc.py`: 64.43 s, 1,933 frames, H.264 1080x1920 at 30 fps, AAC 48 kHz, 44.4 MB, picture and sound end together, no black
  frame. Looked through at 2 frames a second, and closer at the squeezes and cuts.

## Independent fact-check
A separate agent that had not seen the work and was told only where the files are.
- Round 1: FIX NEEDED. Every quote was real and the sums were right. What it caught, all fixed:
  1. the description put sound counts of ten fasting people under "after a meal";
  2. the clock stood in the digesting zone while the screen said "quiet phase" (now between two waves);
  3. the headline "It makes you hungry" had lost the "can" of the voice;
  4. "over 4 = cleaning waves" only fits a light meal: now "After a light meal. Big meals take longer", with
     von Schönfeld 1997 as a new source;
  5. the gullet came loose from the stomach;
  6. food pieces outside the stomach;
  7. the first part of the bowel ended in an open stump in the lunch scene;
  8. "hunger can fade, even if you eat nothing" next to "how many hours since you last ate?" could be read as praise
     for not eating: now "hunger can ease until the next wave" and "under or over 4 hours?".
  Also taken over: the pronunciation of motilin, "papers say" instead of "reviews say", "even bigger things", label lines.
- Round 2, on the redrawn video: all eight fixed, no fact wrong, but one new picture fault: the leftover food floated in the
  middle of the empty stomach. It now lies on the floor. Also taken over from its remarks: the stomach and the bowel stay
  joined while they squeeze, the food level follows the measured percentages, the food slides down inside the gullet, the
  final note is larger, "may be a main source of the sound".
- Last look at the final file: PASS. Left as they are (optional): the gullet ends in a flat cut in the neck at 43.6 to 51.3 s,
  the lumps and puddle at "1%" are nearer 4% of the first filling (marked as drawn), a notch in the waistband.

## What was not verified
- Cassilly 2008, Tougas 2000, Tack 2016, Tomomasa 1999, Liu 2010, Deloose 2012, von Schönfeld 1997 and Politzer 1976 were
  read as abstracts, so the size of the sound and hunger studies is not given anywhere.
- Nobody but software has listened to the sounds.
