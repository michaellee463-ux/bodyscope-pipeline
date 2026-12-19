# QC report - 2026-12-19 pecs-bench-press (BodyScope Short)

Final file: `video.mp4` re-rendered 2026-12-19 15:47 UTC (10:47 ET) in step C, after the independent fact-check
PASSED (one required copy fix, five optional on-screen polish items; all applied in one round, see "Step C" at
the end). The table below is for this final file. First checked 14:55 UTC (09:55 ET) on the step A build
(14:38 UTC); values that did not change are left as they were.

| check | value | pass |
|---|---|---|
| container / codecs | h264 (High) + aac (LC), yuv420p, 48000 Hz stereo | PASS |
| resolution / frame rate | 1080x1920, 30/1, 2,149 frames | PASS |
| duration (61.0-75.0 s) | 71.637 s by ffprobe (video stream 71.633 s, audio 71.637 s); 3.36 s under the limit | PASS |
| file size | 17.53 MB (17,534,885 bytes), sha256 `baae4a7f8943480936f691026fef5474721cbcbf34bac845df09c7ef8f7ec78a` (step A build: 17,528,674 bytes, `df053ee7...`) | PASS |
| cover | `thumbnail.jpg`, 1080x1920 JPEG, 330,870 bytes, sha256 `a9fc4169090ab063f2cd405dda23df81d9c0df09288f51a38762f6652da6b1ae` | PASS |
| spoken words / rate | 197 words, 2.81 words per second over the 70.04 s of narration (2.75 over the whole video) | PASS |
| last word ends at | 70.037 s, 1.60 s before the video ends | PASS |
| narration not cut off (`pipeline/narration_qc.py`, in code) | ok for all 15 sentences: the quietest-tail check is -42.7 dB at worst (needs 30 dB or more under the clip's loudest 50 ms), the last voiced region ends 0.053 s or more before each clip ends (needs 0.020 s), last word ends 70.037 s, mix 71.637 s, video 71.637 s | PASS |
| every sentence is in the mp4 (independent check on the file's own audio) | the narration track sits in the mp4 audio at +5 ms; correlation per sentence 0.948-0.967 for all 15; mp4 audio against the build mix 0.9998. Final file: its decoded audio is sample-identical to the step A build's (largest difference 0.0), so the narration the fact-check heard is the narration in the final file | PASS |
| after the last word | narration RMS 0.000492; the last 100 ms of the mp4 audio RMS 0.000265 (music faded out) against 0.1119 for the whole file | PASS |
| sentence gaps | min 0.12 s, max 0.45 s (0.25 s after the hook, 0.30 s before the bench panel, 0.45 s before "But in a ten-week study"); the narration track is silent in every gap | PASS |
| captions = narration | caption lines 0-13 match their spoken line word for word (numerals against number words in code: "80%" = "eighty percent", "2025" = "twenty twenty-five"); the caption shows "tears", the voice is sent "tares". Line 14 ("Follow BodyScope for more.") is spoken with no caption on purpose: the end card shows FOLLOW BODYSCOPE (narration_qc allows a blank caption only under an end card) | PASS |
| caption timing | every caption chunk starts with its first spoken word: 63 chunk boundaries measured on the narration with a speech recogniser (`pipeline/caption_asr.py` -> `caption_times.json`), 29 of them moved from the estimate, by 0.32 s at most; "CALLS MECHANICAL TENSION" appears at 62.84 s (the step A build showed it at 62.21 s, about 0.6 s before the words) | PASS |
| verify.py | ok: 15 sentences, 197 words, 7 shots, 16 facts (advice lint, fact sheet, calc entries, copy limits) | PASS |
| audio QC (pipeline) | ok: integrated -16.02 LUFS, sample peak -1.5 dBFS, true peak -1.5 dBFS, 0 clipped samples, clicks [], sentence level spread 0.4 dB | PASS |
| video QC (pipeline) | {"h264": true, "30fps": true, "aac": true, "under_100mb": true, "1080x1920": true, "duration_61_75": true} | PASS |
| layout (`make_spec.py --layout`, measured before rendering) | LAYOUT OK: no label, panel title, tag or caption wraps, overlaps or leaves the frame | PASS |
| copy limits | title 78 characters; description 4,676 characters = 4,713 UTF-8 bytes (YouTube stops at 5,000); 11 tags, 249 characters joined with commas; 10 hashtags, first #shorts, last #bodyscope | PASS |
| video matches the committed spec | the final file was rendered from the committed spec.json (step C re-render); after the render only `facts` (+1, Bak 2000) and the description's source list changed, neither is rendered; the preview contact sheet re-rendered from the committed spec is byte-identical to the one from the final build. Checked again in full at 11:00 ET, after everything was committed: `pipeline/compose.py` run on a scratch copy of this folder (committed spec.json and caption_times.json, the same plates and mix) wrote a video.mp4 that is byte-identical to this one (sha256 `baae4a7f...`), so the file that was posted is exactly what the committed spec renders, although spec.json is the newer file | PASS |
| final file against the fact-checked build | all 287 frames sampled at 4 per second compared in code: outside the caption block the only differences are the clavicular pointer (6-12 s), the "82%" label (20.0-25.5 s) and the end-card credit (68.5-71.3 s); cover `thumbnail.jpg` byte-identical; narration, music and mix byte-identical | PASS |

**Overall: PASS** (verify.py, audio_qc.json, video_qc.json and narration_qc.json all passed in the build run).

## Looked at by eye
- 18 frames pulled from the finished mp4 (not from the preview) at 0.0, 1.0, 4.6, 9.5, 13.2, 16.2, 21.0, 25.0,
  30.5, 33.8, 40.5, 44.8, 50.0, 56.0, 60.2, 65.0, 67.5 and 70.8 s: every label, panel, tag and caption is whole
  and readable, nothing overlaps, and no label sits on the caption line.
- Frame 0 and 1.0 s: "DO PECS GROW / BY TEARING?" is at full strength on the very first frame over both pecs
  (the opening pulse is listed before the title), with the first caption under it.
- 21.0 s and 25.0 s: the 82% bar is full when "eighty percent" has been said; the 33% bar is still an empty
  track at 21.0 s and full at 25.0 s ("a third after lifting").
- 30.5 s: "Z-DISC" and "Z-DISCS SMEARED" on the drawn sarcomeres with "SOME RESEARCHERS READ THIS AS REMODELING,
  NOT DAMAGE" above the panel. 33.8 s: "SHOWN IN RATS / AFTER DOWNHILL RUNNING" and the tag "ILLUSTRATION ·
  MEMBRANE DATA FROM RATS". 40.5 s: four immune cells, four satellite cells, both labels. 44.8 s: the three
  protein-building numbers and "PHILLIPS 1997 / 8 UNTRAINED VOLUNTEERS".
- 50.0 s and 56.0 s: the table highlights WEEK 1, then WEEK 3 and WEEK 10; chips HIGHEST red, LOWER amber,
  MINIMAL green, NO red, YES green.
- 60.2 s: "DAMAGE: REAL", "WHAT MAKES PECS GROW? / PROBABLY NOT THIS" and "BIOPSY EVIDENCE: ARM + THIGH MUSCLES,
  NOT PECS" together. 67.5 s: "MAIN DRIVER (2025 REVIEW) / MECHANICAL TENSION", "DOES DAMAGE ADD ANYTHING? / STILL
  DEBATED" and the comment prompt. 70.8 s: end card, comment prompt, model credit.
- Earlier in the run: `build/contact.jpg` (16 frames) for both builds, full-size sheets for every scene, the
  hard cuts between chained panels (17.05 / 17.30 s: no blink, no leftover panel) and the cover.
- The three 3D plates were looked at when they were rendered: left and right pecs are on the correct sides
  (the model's left is the viewer's right), clavicular head orange above, sternocostal head red below.

## Pronunciation
- `build/phonemes.txt` (copied to `phonemes.txt` and into `script.md`) read line by line. One word was wrong:
  am_puck reads "tears" as "teers" (the crying kind). Respelled in `say` as "tares" (tˈɛɹz); the caption still
  reads "tears". In spec.json `voice_lex` and in learnings.md.
- Checked and correct: "clavicular" klævˈɪkjʊlɚ, "sternocostal" stˈɜːnəkˌɔstəl, "cartilage" kˈɑːɹɾɪlɪdʒ,
  "Z-discs" zˈiːdˈɪsks, "satellite" sˈæɾəlˌaɪt, "multiply" mˌʌltɪplˈaɪ (the verb), "minimal" mˈɪnɪməl,
  "mechanical tension" mᵻkˈænɪkəl tˈɛnʃən, "twenty twenty-five" twˈɛnti twˈɛntifˈaɪv, "BodyScope" bˈɑːdi skˈoʊp.
- Every sentence is one synthesis call with no digits. Voice: Kokoro am_puck, speed 1.0, model files from the
  kokoro-onnx GitHub release (fetched by `pipeline/setup.sh`; nothing from Hugging Face).

## Anatomy / illustration separation
- 3D anatomy (Z-Anatomy atlas, CC BY-SA 4.0, headless Blender + Cycles): clavicular head and sternocostal head
  of pectoralis major on both sides, the atlas's separate "(Abdominal part of pectoralis major muscle)" (coloured
  with the sternocostal head, and declared in the description), left humerus, left clavicle, manubrium and body
  of the sternum, and the ghost skeleton. Three plates: `chest` (front, both pecs), `pec` (three-quarter view of
  the left pec) and `pecTop` (the same view with the pec high in the frame so a panel fits under it).
- Drawn illustrations (`pipeline/diagrams.py`, new kinds `bench`, `bars`, `sarcomere`, `fiber`, `weeks`): the
  lifter and bar, the bar chart, the sarcomeres, the muscle fiber with its membrane, immune cells and satellite
  cells, and the table. The drawings carry "ILLUSTRATION" (in the title for the lifter, in the tag for the
  others); the chart and the table carry their study instead ("GIBALA 1995 · 8 UNTRAINED MEN", "DAMAS 2016 · J
  PHYSIOL"). The description says the drawings are not to scale. The fiber, cells and sarcomeres are schematic:
  cell counts (2 satellite cells becoming 4, four immune cells) are illustrative, not measured ratios.
- No kidney and no inner-ear model anywhere (pipeline/verify.py and shots.py both block them).

## Build rounds
- Build 1 (14:35 UTC): all QC passed. Round 1 fixes, all text / timing / fx (no 3D re-render): label times set
  from the word times, satellite cells 2 -> 4, two label and one panel-title wordings matched to their sources.
- Build 2 (14:38 UTC, `SKIP_SHOTS=1`): the file in the repo. One fix-and-rebuild round used of the 2 allowed.
- After build 2 only copy fields changed (description shortened to fit YouTube's limit, the "Using vidIQ" line,
  one fact quote made verbatim); none of them is rendered, and the preview contact sheet re-rendered from the
  final spec is byte-identical to the one from build 2.
- Build 3 (15:47 UTC, `SKIP_SHOTS=1`, step C): the final file. See below.

## Step C: after the independent fact-check (2026-12-19, 10:36-10:55 ET)
The independent fact-check (a separate Fable max agent that had not seen the build) PASSED the video and asked for
one copy fix (required) and five on-screen polish items (optional). All were applied in one fix round.
- Required: description, "A true pec tear (a tendon rupture)" -> "A true pec tear (most often the tendon tearing
  away at or near the upper arm bone)". Source opened and added (Bak 2000, quoted in research.md section 11).
- Polish 1: the CLAVICULAR HEAD pointer end moved 60 px up its own leader (label fx `adx` 21, `ady` -56; the text
  box did not move): at 9.0 s it is at about (641, 675), in the middle of the yellow band, not on its lower edge.
- Polish 2: end-card credit "3D models: Z-Anatomy (CC BY-SA 4.0), based on BodyParts3D" (two even lines).
- Polish 3: the last line has no caption, so FOLLOW BODYSCOPE is on screen once. It is still spoken.
- Polish 4: "82%" starts 12 px right of the end of its track (`pipeline/diagrams.py`, bars: a value that would
  run across the track end goes right of it).
- Polish 5: caption chunks are timed to the voice (`pipeline/align.py` estimate, then measured with
  `pipeline/caption_asr.py`); the old timing spread chunks by their share of the letters.
- Same narration: `build/narration_raw.wav`, `build/mix.wav`, `build/timings.json` and `build/phonemes.txt` from
  the re-run are byte-identical to the step A files, and so is `thumbnail.jpg`.
- QC on the final file: verify.py ok; audio QC ok (-16.02 LUFS, peak -1.5 dBFS, 0 clipped); video QC ok (h264,
  30 fps, aac, 1080x1920, 71.64 s); narration QC ok for all 15 sentences (worst tail -42.7 dB, least room
  0.053 s, last word ends 70.037 s, video 71.637 s); `make_spec.py --layout` LAYOUT OK.
- Looked at by eye, from the final mp4: 9.0 s (pointer in the band, both labels whole), 22.0 s ("82%" clear of
  the track, second bar still empty), 62.5 s and 62.8 s (caption "A 2025 REVIEW"), 62.9 s (caption "CALLS
  MECHANICAL TENSION" under "MAIN DRIVER (2025 REVIEW) / MECHANICAL TENSION"), 69.0 s and 70.5 s (end card
  FOLLOW BODYSCOPE once, no caption, the comment prompt, the two-line credit), 71.5 s (fade out).
- Video against the final spec (the fact-check had seen spec.json and make_spec.py newer than the video): after the
  re-render only the description's source list and the fact sheet changed (Bak 2000), which are not rendered. Proof:
  a full re-render from the committed spec on a scratch copy (1 min 32 s, 11:00 ET) is byte-identical to the posted
  `video.mp4` (sha256 `baae4a7f8943480936f691026fef5474721cbcbf34bac845df09c7ef8f7ec78a`).

