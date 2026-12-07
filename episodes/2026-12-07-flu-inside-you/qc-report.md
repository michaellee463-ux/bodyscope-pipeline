# QC report - 2026-12-07 flu-inside-you (BodyScope Short)

Checked 2026-12-07 13:08 UTC on the finished `video.mp4`.

| check | value | pass |
|---|---|---|
| container / codecs | h264 + aac, yuv420p, 48000 Hz | PASS |
| resolution | 1080x1920 | PASS |
| frame rate | 30/1 | PASS |
| duration (61.0-75.0 s) | 70.113 s | PASS |
| file size | 22.09 MB | PASS |
| thumbnail | 1080x1920 JPEG, 339 kB | PASS |
| spoken words / rate | 206 words, 2.94 words per second | PASS |
| last word ends at | 68.513 s, 1.60 s before the video ends | PASS |
| narration not cut off | RMS of the last 120 ms of speech 0.00255 vs 0.05987 for the whole sentence; RMS after the last word 0.000492 | PASS |
| sentence gaps | min 0.12 s, max 0.28 s (tight pauses, per the standards) | PASS |
| audio QC (pipeline) | {"ok": true, "sample_peak_dbfs": -1.5, "true_peak_dbfs": -1.5}, LUFS -15.99, clicks [] | PASS |
| video QC (pipeline) | {"h264": true, "1080x1920": true, "30fps": true, "aac": true, "duration_61_75": true, "under_100mb": true} | PASS |

**Overall: PASS** (pipeline verify.py, audio_qc.json and video_qc.json all passed in the build run.)

## Looked at by eye
- `build/contact.jpg` (20 frames) checked twice; fixes applied after the first pass:
  the diagram inset and its labels were colliding with the illustration caption, two labels wrapped
  with an orphan last word, the brain plate was framed far too wide, and the closing camera cut the
  head off.
- Frame 0 and frame at 1.0 s: the hook text "YOUR FEVER IS / YOUR OWN ALARM" is at full strength in
  frame 1, with the first caption under it.
- Cover (`thumbnail.jpg`) is 1080x1920 with three huge words.

## Pronunciation
- `build/phonemes.txt` read line by line. Only one word came out wrong: am_puck says "hypothalamus"
  as hˌaɪpoʊθˈælæməs ("thal-AM-us"). Respelled in `say` as "hypothalimus" (hˌaɪpoʊθˈælɪməs); the
  caption on screen still reads "hypothalamus". Logged in learnings.md and in spec.json "voice_lex".
- "prostaglandins", "nanometres", "interferon", "influenza", "nucleus" all phonemise correctly.

## Anatomy / illustration separation
- 3D anatomy (Z-Anatomy atlas, CC BY-SA 4.0): nasal cavity mucosa, nasopharynx, oropharynx,
  laryngopharynx, epiglottis, trachea, main bronchi, all five lung lobes, hypothalamus, thalamus,
  midbrain, pons, medulla, trapezius, deltoid, rectus femoris, gastrocnemius, soleus, ghost skeleton.
- Drawn illustrations, labelled "ILLUSTRATION" on screen and called out in the description: the flu
  virus particle and the infected airway cell. Not to scale.
- No kidney and no inner-ear model anywhere (pipeline/verify.py and shots.py both block them).
