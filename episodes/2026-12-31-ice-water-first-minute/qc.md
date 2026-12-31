# Quality checks - What Does an Ice-Cold Plunge Do to Your Brain in 30 Seconds? (Dec 31, 2026)

Vertical Short, 1080x1920, BodyScope. Every check below was run on the finished file, not on an
intermediate one.

## The script
- `lint.py`: 12 sentences, 186 words, 33 quoted facts, 11 values computed in code, 130 texts drawn on
  screen, description 4,584 bytes. Every number spoken, drawn or written is in a quoted fact, computed in
  `make_spec.py`, or listed in `allowed_numbers` with the reason it is allowed. New today: the check reads
  the texts the scene really draws (from the audit), not a hand-written list.
- Health rules: no advice, no "you should", no doctor persona, no benefit claimed. The description ends with
  the sources, the BodyParts3D credit and "Not medical advice."

## The voice
- Kokoro am_puck, one call per sentence, speed 1.0. Narration ends at 63.93 s, video 65.53 s.
- Pronunciation read from `build/phonemes.txt`. New today: `asr_align.py` measures when every word is really
  spoken, so the captions change on the word, and `asr_mix.py` lets two speech recognisers listen to the
  finished sound (voice, music and effects together): both understood every word.
- `audio.py`: -16.0 LUFS, true peak -2.0 dBFS, no clipping, no clicks, sentence spread 0.66 dB.
- Quiet synthesised effects (splash, breaths, heartbeat at 74 then 107 a minute) sit under the voice.

## The pictures
- `render.js audit` + `textcheck.py`: 73 texts, 0 notes; the shortest stays 1.6 s; no overlaps, nothing
  outside the frame or under the captions.
- Lungs and heart move at the measured rates (16 then 38 breaths, 74 then 107 beats a minute; 21 and 126 in
  the second study).
- The atlas files have no inferior frontal gyrus: it is rebuilt by lifting the atlas's own white matter surface
  under it by a cortex's thickness (`fill_cortex.py`; named in the description). The pulmonary trunk is cut from
  the atlas's pulmonary artery mesh (`pulm_trunk.py`). Brain arteries, nerve signals and water are drawn and marked.

## The file
- `qc.py` on video.mp4: all nine checks ok. h264 1080x1920 30 fps yuv420p, aac 48 kHz, 1,966 frames (every
  frame), 65.53 s, picture and sound end together, 45.0 MB, -16.0 LUFS, true peak -2.1, no black frames.
- I looked at frames of every scene and of every cut in the finished file.

## Independent fact-check
Two separate agents that had not seen the work, each told only where the files are.
- Round 1: FIX NEEDED. What it caught:
  1. "100%" and a slowly falling number beside a running stopwatch said the flow stays normal for 23 seconds
     (the study says the drop is instant). Now the brain pales as the water hits and the number appears only
     with the result.
  2. The description gave the usual cooling rate (2 to 4 C an hour) without the paper's own fast case
     (10.6 C an hour). Added.
  3. The description sounded as if few of the 11 studies in the benefits review were randomized; all were.
  Smaller, all changed: "taught" became "instructed" (the paper's word), a drawn ring that looked like a paced
  breathing exercise removed, two holes in the brain model and one in the heart model closed, "usually 30
  minutes or more" for hypothermia, "average" added to both results, a break in the time line, the title says
  "ice-cold", five more recent papers added.
- Round 2, a new agent on the rebuilt video: nothing in the video, cover, title, tags or pinned comment had to
  change; one description sentence did. It said a 15 C study saw brain oxygen go up. That study measured only
  the first and the last minute, the first minute was lower than in warm water, and a letter in the same
  journal disputes it. Removed. Also changed on its advice: the 2026 review's remark on blood pressure
  (it is about a body that has cooled for longer), how the two milder-water numbers were taken, "each breath
  still almost doubled" in the second group, what the first paper does not say about its 43 percent, "neither
  passed out", the newest review added as a source; and in the picture the two red figures sway and no longer
  fall over, the second group sits as deep in the water as the first, and the watch says "1 second".
- Last look by the same second agent at the corrected file: PASS, nothing left to change. It compared 262 frames
  with its earlier ones (only the three corrected places differ), scanned all 1,966 frames and found the sound
  identical. After that only names were added to the reviews in the description and one unclear "it" was replaced,
  both as it suggested.

## What was not verified
- The 2008 study could only be read as an abstract: the exact instruction, the water depth and how the
  7 percent was averaged are not known.
- The 2007 paper does not say whether 43 percent is an average over the dip or the lowest point (said in the
  description).
- The nine figures of the second group are drawn from the atlas's one male body; four of the nine were women.
