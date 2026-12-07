# QC report - 2026-12-07 flu-inside-you (BodyScope Short)

Checked 2026-12-07 13:08 UTC on the finished `video.mp4`.

> The table below describes the FIRST build (commit de8a333, 70.113 s). The video was rebuilt after the
> independent fact-check; the numbers for the file that is in the repo now are in
> "After the independent fact-check" at the end of this report.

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

## After the independent fact-check (rebuilt 2026-12-07 14:07 UTC)

`check_report.md` came back FIX NEEDED: four spoken lines were more absolute than their sources. All four
required fixes and recommended items 5 to 9 were applied to `spec.json` (and `pipeline/compose.py` for the
virus drawing), then the episode was rebuilt with the documented text-only run,
`SKIP_SHOTS=1 bash pipeline/run.sh episodes/2026-12-07-flu-inside-you` (no 3D plate was rendered again).
Item 10 (rewording "a tiny nerve cluster behind the nose") was left alone: optional, and it costs time.

| what | before | now (time in the rebuilt video) |
|---|---|---|
| line 3 (fix 4) | Each virus is a sphere about one hundred nanometres wide, covered in spikes. | Many flu viruses are spheres about one hundred nanometres wide, covered in spikes. (8.04-13.29 s) |
| line 5 (item 8) | Eight gene segments reach the nucleus in about an hour. | Eight gene segments can reach the nucleus in about an hour. (16.99-20.39 s) |
| line 7 (fix 2) | About six hours in, it starts producing them, for five hours more. | In one model, it starts producing them about six hours in, for about five hours more. (23.46-28.63 s) |
| line 8 (fix 2) | In one model, a single infected cell seeded about twenty-two more. | In that model, a single infected cell seeded about twenty-two more. (28.75-32.75 s) |
| line 10 (fix 3) | Shedding peaks on day two, and averages just under five days. | In volunteers, shedding peaked on day two, and averaged just under five days. (36.59-40.98 s) |
| line 15 (item 7) | ..., the leading explanation for the ache. | ..., a leading explanation for the ache. (54.39-59.81 s) |
| line 17 (fix 1) | ... is still unexplained. | ... is still not fully explained. (64.83-70.02 s) |
| label (fix 2) | ~6 H, THEN ~5 H | MODEL: ~6 H, THEN ~5 H (20.51-28.75 s) |
| label (fix 3) | SHEDDING PEAKS DAY 2 / AVERAGE ABOUT 4.8 DAYS | VOLUNTEER STUDIES: / SHEDDING PEAKED DAY 2 / AVERAGE ABOUT 4.8 DAYS (36.80-41.10 s) |
| label (item 6) | NASAL IL-6 + INTERFERON ALPHA / PEAKED ON DAY 2 | ONE STUDY, 19 VOLUNTEERS: / NASAL IL-6 + INTERFERON ALPHA / PEAKED ON DAY 2 (44.36-48.70 s) |
| virus drawing (item 5) | 7 separate gene strands under "8 GENE SEGMENTS INSIDE" | 8 separate strands, 1 in the middle and 7 around (8.04-13.41 s) |
| pointers (item 9) | "second spike" label pointed into the left lung, "shedding" label into the right lung | both pointers land on the windpipe (33.12-36.59 s and 36.80-41.10 s) |

Captions were changed with the narration, so every spoken word is still on screen. The description, title,
hashtags, tags, pinned comment and TikTok caption are unchanged (the checker found them accurate), and so is
the cover.

| check | value | pass |
|---|---|---|
| container / codecs | h264 (High) + aac, yuv420p, 48000 Hz stereo | PASS |
| resolution / frame rate | 1080x1920, 30/1, 2,204 frames | PASS |
| duration (61.0-75.0 s) | 73.473 s by ffprobe (video stream 73.467 s, audio 73.473 s) | PASS |
| file size | 22.77 MB (22,765,266 bytes), sha256 `1266e54ab484033af54dc20e38ebb82dff9b6ed2169d751babd0ef35dbb75126` | PASS |
| thumbnail | not changed: the rebuild wrote a byte-identical file, sha256 `4df59b01a5c94101e66c7f53fd282a0339465a1bafe85af731d6a54863b8fa79` | PASS |
| spoken words / rate | 215 words, 2.93 words per second over the whole video (2.99 over the 71.87 s of narration) | PASS |
| last word ends at | 71.873 s, 1.60 s before the video ends | PASS |
| narration not cut off | speech energy stops at 71.83 s; RMS of the last 120 ms of speech 0.00255 vs 0.05987 for the whole sentence; narration RMS after the last word 0.000492; last 100 ms of the file 0.000358 (music faded out) | PASS |
| every sentence is in the file | the narration track sits in the mp4 audio at +5 ms; correlation per sentence 0.943-0.964 for all 19; mp4 audio vs the build mix 0.9998 | PASS |
| sentence gaps | min 0.12 s, max 0.28 s, silent between sentences (RMS 0.00015 at most) | PASS |
| captions = narration | all 19 caption lines match their spoken line word for word (numerals against number words, checked in code) | PASS |
| verify.py | ok: 19 sentences, 215 words, 6 shots, 12 facts | PASS |
| audio QC (pipeline) | {"ok": true, "sample_peak_dbfs": -1.6, "true_peak_dbfs": -1.6}, LUFS -16.0, sentence level spread 0.54 dB, clicks [] | PASS |
| video QC (pipeline) | {"h264": true, "1080x1920": true, "30fps": true, "aac": true, "duration_61_75": true, "under_100mb": true} | PASS |
| virus drawing | 8 separate gene strands counted in code in 49 of 49 frames sampled from the mp4 between 8.49 and 13.31 s (the same count on the first build gives 7 in 43 of 43) | PASS |

**Overall after the fixes: PASS.** Still to come before posting: a fresh independent fact-check of this file.

### Looked at by eye (frames taken from the rebuilt mp4)
- Frame 0 and 1.0 s: "YOUR FEVER IS / YOUR OWN ALARM" with the first captions under it.
  Found here and fixed: effects are drawn in list order and a "pulse" dims everything drawn before it, so
  from 0.25 s on the hook title was shown at about 59% brightness (in the first build, and in the Dec 6
  video too). The pulse is now listed before the title in `spec.json`; the title measures full strength at
  0, 1.0, 3.0 and 5.0 s.
- Every changed label and caption: 9.0, 11.0, 12.6 s (virus drawing), 18.2 and 19.2 s ("CAN REACH" /
  "THE NUCLEUS"), 21.5-28.2 s ("MODEL: ~6 H, THEN ~5 H" on one line, clear of the illustration caption and
  of the right edge), 29.3 s ("IN THAT MODEL,"), 34.7 and 35.5 s (pointer on the windpipe), 37.0-40.7 s
  (three-line volunteer label, pointer on the windpipe), 45.0-47.2 s (three-line "ONE STUDY, 19
  VOLUNTEERS:" label; its top sits where the two-line label's top was), 57.9 s ("A LEADING"), 69.0-69.7 s
  ("NOT FULLY / EXPLAINED." under "WHY SEVERITY DIFFERS: STILL NOT SETTLED"), 72.6 s (end card with the
  model credit). Nothing cut off, nothing overlapping, no label over the caption line.
- `build/contact.jpg` (20 frames) from the rebuild.

### Pronunciation (rebuild)
- `build/phonemes.txt` read again for the seven changed lines (copied into `copy.md`): "viruses"
  vˈaɪɹəsᵻz, "spheres" sfˈɪɹz, "can reach" kæn ɹˈiːtʃ, "model" mˈɑːdəl, "volunteers" vˌɑːləntˈɪɹz,
  "peaked" pˈiːkt, "averaged" ˈævɹɪdʒd, "a leading" ɐ lˈiːdɪŋ, "not fully explained"
  nˌɑːt fˈʊli ɛksplˈeɪnd. Nothing needed respelling; "hypothalimus" stays as the only respelling.
- Each changed line is still one synthesis call with no digits. Voice: Kokoro am_puck, speed 1.0, model
  files from the kokoro-onnx GitHub release (the files `pipeline/setup.sh` fetched for the first build).
- Numbers on screen were opened again in PubMed for this step: Hayden 1998 ("19 volunteers", "peaked early
  (day 2)"), Carrat 2008 (volunteer challenge studies, "peaked on day 2", "4.80 days"), Baccam 2006
  (mathematical models; "approximately 6 h", "approximately 5 h", "approximately 22").
