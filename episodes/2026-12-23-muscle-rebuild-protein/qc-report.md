# QC report - 2026-12-23 muscle-rebuild-protein (BodyScope long-form)

Step A build (build only: nothing was posted). All values below are read from the finished files by
`make_docs.py`; the checks themselves are `pipeline/verify.py`, `pipeline/audio.py`, `pipeline/finalize.py`,
`pipeline/narration_qc.py`, the layout and dwell checks in `make_spec.py --layout`, and the strict dwell table below.

| check | value | pass |
|---|---|---|
| container / codecs | h264 (High) + aac (LC), yuv420p, 48000 Hz, 2 ch | PASS |
| resolution / frame rate | 1920x1080, 30/1, 9096 frames | PASS |
| duration (long-form 180-360 s) | 303.216 s by ffprobe (5:03.22); video stream 303.200 s, audio 303.216 s | PASS |
| file size (< 100 MB) | 42.73 MB (42,730,457 bytes), sha256 `ca4f0e53b3cfc7826949ef3e65c9f40cbcbfc31b31d949a297dc061c8e9b766a` | PASS |
| thumbnail | `thumbnail.jpg`, 1280x720 mjpeg, 119,337 bytes, sha256 `827f90bff395780c5b4b91cd60b9d4211e8aaa1e03bcaa9a0e316d2905b02f6f` | PASS |
| spoken words / rate | 871 words, 2.89 words per second over the 301.62 s of narration | PASS |
| last word ends at | 301.616 s, 1.60 s before the video ends | PASS |
| narration not cut off (`pipeline/narration_qc.py`, in code) | ok = True for all 44 sentences: worst tail -40.8 dB under the clip's loudest 50 ms, smallest room after a last word 0.048 s, the audio (303.216 s) fits the video (303.216 s) | PASS |
| captions match the spoken words | 44 of 44 sentences (the two end-card lines are spoken only) | PASS |
| audio (`pipeline/audio.py`) | integrated -16.0 LUFS, true peak -1.5 dBFS, clipped samples 0, sentence level spread 0.56 dB, clicks at pauses 0, question loudness ok True | PASS |
| video checks (`pipeline/finalize.py`) | h264, 30fps, aac, under_100mb, 1920x1080, duration_180_360 | PASS |
| on-screen dwell (strict: seconds at 50% opacity or more) | 169 text items; shortest 3.00 s; under 3.0 s: 0 | PASS |
| title | 86 characters (limit 100) | PASS |
| description | 4,281 characters, 4,340 UTF-8 bytes (limit 5,000 bytes); contains Sources, the Z-Anatomy credit and "Not medical advice." | PASS |
| chapters | 8 chapters, first at 0:00, shortest 24 s (YouTube needs at least 3 chapters of 10 s or more, the first at 0:00) | PASS |
| tags | 15 tags, 294 characters joined (limit 500) | PASS |
| hashtags | 8 in the description, no #shorts, last #bodyscope | PASS |
| mp4 audio against the checked mix (independent, in code) | correlation 0.9998 between the audio decoded from video.mp4 and build/mix.wav over 303.2 s (best alignment 0.0 ms); length difference 0.016 s | PASS |
| every sentence is audible in the mp4 (independent, in code) | 44 of 44 sentence windows are more than 6 dB above the music-only tail (-39.6 dBFS); quietest sentence -19.4 dBFS | PASS |

## Strict dwell table: the 25 on-screen text items with the shortest time on screen
Seconds each item is at 50% opacity or more (fade-in and fade-out counted). Rule: 3.0 s or more for every item.
| readable from | to | seconds | item |
|---|---|---|---|
| 2:56.77 | 2:59.77 | 3.00 | text: HOW MUCH PROTEIN CAN A MUSCLE / USE FROM ONE MEAL? |
| 3:46.53 | 3:49.56 | 3.03 | bar: 100 G DRINK: FROM THE BODY'S OWN PROTEIN: 73% |
| 2:09.07 | 2:12.11 | 3.04 | bar: AMINO ACIDS AFTER EXERCISE: +291% |
| 1:30.83 | 1:34.02 | 3.19 | label on the 3D model: SMALL INTESTINE |
| 1:17.55 | 1:20.75 | 3.20 | bar: 48 HOURS AFTER: +34% |
| 2:13.41 | 2:16.63 | 3.22 | panel state line: THE BALANCE TIPS TO NET GAIN |
| 1:23.50 | 1:26.72 | 3.22 | panel state line: NOT FED: STILL A NET LOSS |
| 0:14.53 | 0:17.76 | 3.23 | panel state line: TOWARD BUILDING FOR 24-48 H |
| 0:46.05 | 0:49.29 | 3.24 | panel label: ITS SENSOR: / NOT PINNED DOWN |
| 0:22.03 | 0:25.28 | 3.24 | text: A PROTEIN LIMIT? |
| 3:12.61 | 3:15.85 | 3.24 | text: ANYTHING MORE: ASSUMED TO BE BURNED |
| 2:53.24 | 2:56.49 | 3.25 | text: DOES IT ADD ANYTHING? / STILL DEBATED |
| 3:55.15 | 3:58.40 | 3.25 | text: NO IMPORTANT DIFFERENCE / TO LEAN MASS |
| 4:54.65 | 4:58.00 | 3.35 | end card: WHICH HAD YOU HEARD BEFORE? / TINY TEARS OR THE PROTEIN LIMIT |
| 3:30.87 | 3:34.22 | 3.35 | bar: HOURS 4-12: ~40% HIGHER |
| 0:59.21 | 1:02.60 | 3.39 | panel label: EARLY RISE IN PROTEIN BUILDING / (~40% AT 1-2 H): BLOCKED |
| 0:52.20 | 0:55.60 | 3.39 | panel label: mTORC1 = mTOR COMPLEX 1 |
| 2:24.35 | 2:27.81 | 3.45 | text: “MUSCLES GROW BY / REPAIRING TINY TEARS” |
| 2:24.35 | 2:27.81 | 3.45 | chapter chip: MYTH CHECK · TINY TEARS |
| 3:45.83 | 3:49.56 | 3.73 | bar: 25 G DRINK: FROM THE BODY'S OWN PROTEIN: 91% |
| 0:00.00 | 0:03.73 | 3.73 | title: INSIDE YOUR MUSCLES / AFTER A WORKOUT |
| 0:26.05 | 0:29.79 | 3.74 | label on the 3D model: VASTUS LATERALIS: / SAMPLED IN SEVERAL / OF THESE STUDIES |
| 1:30.22 | 1:34.02 | 3.80 | label on the 3D model: STOMACH |
| 4:10.09 | 4:14.00 | 3.91 | chart text: ~1.6 / NO FURTHER GAIN |
| 4:50.40 | 4:54.38 | 3.98 | text: FOOD PROTEIN: RAW MATERIAL |

## Notes
- Fix-and-rebuild rounds: 1 of 2 used. The first full encode (6 min 58 s of encoding) was discarded: the strict
  dwell table above, written while it ran, found two bar values that were readable for under 3 s ("48 HOURS
  AFTER: +34%" 2.90 s and "HOURS 4-12: ~40% HIGHER" 2.75 s). The +34% bars are now held 0.3 s into the next
  sentence and the 100 g bars start earlier; the file was encoded again (6 min 46 s) and every check on this
  page was run again on the new file. The narration is the same in both encodes.
- Frames checked by eye: stills of all 44 sentences before the encode (the changed ones rendered again after
  each fix), a 31-frame preview sheet (one frame every 10 s), then 45 frames cut from the finished video.mp4, at
  0.0, 2.0, 10.0, 16.8, 24.5, 27.5, 33.0, 40.0, 47.5, 53.5, 60.5, 66.5, 76.0, 80.6, 85.5, 93.5, 101.0, 110.0,
  118.0, 129.5, 135.5, 141.0, 146.5, 152.0, 163.0, 169.0, 175.5, 178.5, 187.0, 194.5, 203.0, 212.5, 219.5, 228.0,
  237.0, 246.0, 252.5, 261.0, 271.0, 277.0, 285.0, 292.5, 297.0, 300.5 and 302.9 s. Looked for: text cut off,
  overlapping or running under the ILLUSTRATION tag; chips or labels greyed out by a panel's dim; captions
  inside the frame; labels on the right structure; bar values and study names against `facts` in spec.json; the
  Z-Anatomy credit on the end card. Nothing wrong was found in the 45 final frames. Frame 0 shows the title.
- Scans of the finished file in code (ffmpeg): no black stretch of 0.3 s or longer and no frozen picture of 3 s
  or longer (blackdetect, freezedetect at -55 dB); the longest pause in the narration is 0.86 s (silencedetect
  at -45 dB on build/narration.wav), so there is no dead air.
- Caption and word timing are ESTIMATES. Sentence start and end times are exact (`build/timings.json`); caption
  chunks and the on-screen items that "land on a word" use `pipeline/align.py` (voiced regions from the audio
  energy, the voice's comma pauses as fixed points, words spread by phoneme count). The video has no
  caption_times.json. As a check only, `pipeline/caption_asr.py` (whisper base.en through sherpa-onnx 2.0.4,
  model from the sherpa-onnx GitHub release) was run on a COPY of the episode after the encode: of 191 chunk
  boundaries it left 103 where the estimate put them and proposed moving 41 by 0.08 s or less. It proposed 28
  moves of 0.2 s or more: 21 are in the seven sentences whose captions hold digits, where that tool cannot be
  trusted (it compares letter counts, and the recogniser writes "100 gram", "1.6" and "-2 to +59%" its own
  way, so it "corrects" boundaries that are fine); the other 7 are all 0.24 s earlier, in five sentences
  (0:18, 0:42, 0:56, 2:24, 4:47). So a caption chunk can appear about a quarter of a second after its first
  word in a few places. The proposals were not applied: it would have used the last rebuild round on timings
  that are partly wrong. The cut-off check does not depend on any of this: it uses the audio itself.
- Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release. The phonemes Kokoro
  produced for all 44 sentences were read (phonemes.txt). Four words are respelled for the voice only
  (`voice_lex` in spec.json; captions and on-screen text keep the real spelling): tears -> "tares" (said as in
  "tear a page", /tɛɹz/, not as in crying), mTOR -> "em-tor" (/ˈɛmtˈɔːɹ/), ribosomes -> "rybosomes"
  (/ɹˈaɪbəsˌoʊmz/), nuclei -> "nucleye" (/nˈuːklɪˌaɪ/). Also read and left alone: sarcomeres /sˈɑːɹkəmˌɪɹz/,
  myosin /mˈaɪəsˌɪn/, leucine /lˈuːsiːn/, amino /ɐmˈiːnoʊ/.
- Listening check by machine (independent of Kokoro's phonemes): whisper base.en transcribed the voice track
  sentence by sentence. 39 of 44 sentences came back word for word (numbers as digits, "M-Tor", "Body Scope"),
  and every number and technical term was heard as written: 1.5%, 112%, 65%, 34%, 45%, 11%, 140%, 290%, 20, 25,
  40 and 100 grams, 1.6, 49 trials, 1,863 and 585 people, -2 to +59%, 2009, 2023, 2025, 2026, 2018, sarcomeres,
  actin, myosin, mTOR, ribosomes, leucine, satellite cells, nuclei. Five sentences differ by one short word, the
  kind a small recogniser confuses: "pull" heard as "pole" (0:36), "in muscle" as "and muscle" (0:39), "can
  fuse" as "confuse" (2:46), "What is" as "but is" (4:33), "And a" as "In a" (4:40). Kokoro's phonemes are the
  right ones in all five (/pˈʊl/, /ɪn/, /kæn fjˈuːz/, /wˌʌt/, /ænd/), the clip onsets are not clipped (checked
  on the waveform), and the captions show the written words, so nothing was changed.
- Dwell method: for every text item, the seconds it is at 50% opacity or more, from the window and fade rules of
  `pipeline/compose.py` (fade in 0.25 s, fade out 0.3 s; chained panels have no fade). `make_spec.py --layout`
  adds the texts that are drawn inside panels (balance state lines, table columns, glasses, chart labels). A
  chapter chip that keeps the same words across a shot change is listed once per shot (2:24-2:56 is one chip
  with two 0.27 s cross-fades). Every unspoken sentence is on screen for 3.0 s or more.
- Sources: research.md quotes 37 papers and notices, all found and read through PubMed (the PubMed connector);
  three of them were read for context and deliberately not used (they are recommendations). The description
  cites 28: the 27 behind the 41 `facts` in spec.json plus Snijders 2015. Three papers and one correction were
  read in full (Trommelen 2023, Groen 2015, Pinckaers 2021, the Morton 2018 correction); 30 of 30 full-text
  quotes were matched against the saved full texts in code. The other quotes are from abstracts, which the
  connector returns as text in the session and not as files: they were copied from that text and cannot be
  matched in code afterwards. Four abstracts were fetched a second time and compared again by eye (Damas 2016,
  Casuso & Goossens 2025, Drummond 2009, Hubal 2005): no difference. Every number in the narration and on
  screen is listed with its quote in research.md, and every calculation is in `calc` in spec.json, evaluated
  by `pipeline/verify.py` on each build.
- 3D anatomy: Z-Anatomy atlas only (CC BY-SA 4.0; credit in the description and on the end card). Blender is
  run with `--factory-startup --disable-autoexec`. The kidney and inner-ear models are not used: `shots.json`
  names no such object, and `pipeline/shots.py` and `pipeline/verify.py` both refuse them by name. Shots: the
  "Muscles" collection (whole body, and the thigh with rectus femoris and the three vasti highlighted) and a
  digestion shot (esophagus, stomach, duodenum, jejunum, liver, heart; portal, superior mesenteric and hepatic
  veins, inferior vena cava, aorta down to the femoral arteries; the thigh muscles; the skeleton as a faint
  ghost). Everything else is drawn by `pipeline/diagrams.py` and tagged ILLUSTRATION.
- Pipeline files changed for this episode: `pipeline/diagrams.py` (new kinds balance, squat, mtor, ribosome,
  digest, glasses, plateau, range; fiber mode "fuse"; weeks `delay`), `pipeline/narration_qc.py` and
  `pipeline/align.py` (per-episode `cap_map` in spec.json), `pipeline/thumbnail.py` (long-form options band,
  shade, shade_k, text_x, text_w). Checked against the versions before this episode, in code: all 52 drawn
  panels of the older episodes (44 in the Dec 9 long-form, 8 in the Dec 19 Short; 312 frames, all 20 older
  kinds) come out pixel-identical; the cover for an old-style long-form setting is byte-identical; with no
  `cap_map` the caption map is unchanged; `pipeline/verify.py` still passes on all six older episodes.
- spec.json and the video: `make_spec.py` rewrites spec.json byte for byte (same sha256). The spec in the repo
  differs from the one the final video was encoded from in two keys that are not drawn into the video:
  `thumbnail` (the cover layout was changed while the encode ran; thumbnail.jpg is made from the new one) and
  `using_vidiq` (one phrase made exact). Sentences, shots, fx, facts and metadata are identical (compared in
  code against a copy of the spec saved during the encode).
- Not done in this step, on purpose: nothing was posted or scheduled, the topic was not moved to "## Used",
  posted.md has no row for this video, and the independent fact-check is a separate later step.
