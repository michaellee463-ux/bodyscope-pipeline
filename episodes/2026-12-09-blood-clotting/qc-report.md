# QC report - 2026-12-09 blood-clotting (BodyScope long-form)

## Machine checks
- ffprobe video.mp4 (after the fact-check fixes, step C1): h264 1920x1080 @ 30/1 fps, audio aac 48000 Hz x2, duration 314.31 s (5:14.31), 47.5 MB.
- ffprobe thumbnail.jpg: mjpeg 1280x720.
- pipeline/verify.py: ok (structure, 20 sourced facts, calc, long-form hashtags + chapters, advice lint, no kidney/inner-ear models).
- build/video_qc.json (finalize.py): ok: h264 ok, 30fps ok, aac ok, under_100mb ok, 1920x1080 ok, duration_180_360 ok
- build/audio_qc.json (audio.py): ok: question_loudness ok, sentence_level_spread_db ok (0.93), clipping ok, peak ok (-1.5 dBFS true peak), integrated_lufs ok (-16.01), clicks_at_pauses ok, duration_180_360 ok (314.31)
- pipeline/narration_qc.py (new): ok. Last word ends 312.71 s; mix 314.31 s, video 314.31 s. Worst clip tail -39.8 dB under the clip's loudest 50 ms (limit -30 dB); smallest gap after the last voiced sound 48 ms (limit 20 ms); captions match the spoken words in all 62/62 sentences. Word times are estimates (Kokoro returns no timings): build/word_times.tsv.

## Looked at by eye
- Sentence-midpoint frames (all 62) rendered from the compose code before the build, and one frame every 15 s
  (21 frames, at 7.5 s, 22.5 s, ...) taken from the final video.mp4 with ffmpeg. Checked for wrong, clipped or
  overlapping text, labels sitting on the ILLUSTRATION tag, and anatomy vs drawing separation.
- Fixed before the final build (round 1 of 2): panel labels that touched the ILLUSTRATION tag (cube count, heal
  timeline "YEARS", prostacyclin label, core label); the "BONE MARROW" label was drawn before the panel and got
  dimmed (moved after it); the end-card credit sat under the last caption (moved to y 890); an animated counter
  flashed wrong in-between numbers ("702,940 per second": now static text); black blobs where drawings faded by
  brightness (thrombin-burst dots at focus 1/2, fibroblasts, lysis fibres, tPA markers); the chart had no axis
  labels and its "clot forms" marker appeared before the curve reached it; the brake panels had no labels.
- The hand plate had a stray atlas fragment at its right edge (x 2784-2879, y 1359-1401 of 2880x1620): painted
  out of base.png and glow.png with the background above it.
- 0:07.5 in the 15 s sheet is mid-dissolve (body -> hand), so its labels are half faded: expected.
- Final 15 s sheet: no overlapping or wrong text found.

## Pronunciation
- Read build/phonemes.txt for every sentence. Respelled for the voice only (spec.json voice_lex): fibrin -> fy-brin
  (was FIB-rin), fibrinogen -> fy-brinnogen, Fibroblasts -> Fye-bro-blasts, plasminogen -> plaz-minnojen
  (was PLAZ-min-o-gen), thromboxane -> throm-boxane, thrombomodulin -> thrombo-modulin, "A D P" -> ADP and
  "T P A" -> TPA (spaced letters made the A a schwa: "uh D P", "T P uh").
- Checked and left as is: megakaryocytes (meg-a-KAR-ee-o-sites), von Willebrand (von WILL-e-brand), hemostatic,
  hemophilia, prostacyclin, antithrombin, thrombin, plasmin, collagen, millimeter, BodyScope (BAH-dee scope).

## Anatomy / illustration separation
- 3D: Z-Anatomy atlas only (hand and finger arteries/veins, skeleton with hip bones and sternum, systemic
  arteries and veins with the heart). No kidney or inner-ear models.
- Every drawing is in a bordered panel tagged ILLUSTRATION (with LAB FLOW EXPERIMENTS / MICE / LAB STUDIES where
  the finding is lab- or mouse-only). The thrombin chart is an illustrative S-curve titled "(LAB)", not plotted data.

## Fix round 1 (step C1, after the independent fact-check FAILED; Opus 5.5 max)
- Applied: R1 (sentence 33 "your blood plasma carries", panel "FIBRINOGEN: 2–4 G/L OF PLASMA"), R2 (sentence 28 "two
  linked enzyme machines that, together, make thrombin"), S1 (sentence 25 "set off"), S6 (sentence 29 "is weak or
  never comes", Riedl 2017 added to the sources), S3 (panel "~12 H: EDGE CELLS SWITCH ON"), S2 (tPA panel tagged
  "ILLUSTRATION · LAB" + description), S8 (US spelling in the description). make_spec.py -> spec.json, verify ok.
- Narration: voice.py re-run with the same voice_lex. Kokoro output is deterministic: compared in code, the 58
  unchanged sentence clips are bit-identical to the previous build; only sentences 25, 28, 29 and 33 changed
  (+0.15, +1.01, +0.76, +0.56 s). "plasma" reads plˈæzmə, "linked" lˈɪŋkt, "set off" sˈɛt ˈɔf, "weak" wˈiːk.
- Rebuilt with SKIP_SHOTS=1 (3D plates unchanged; the hand plate's painted-out atlas fragment at x 2784-2879,
  y 1359-1401 is still clean, checked). thumbnail.jpg is byte-identical to the previous one (same md5).
- Chapters recomputed from build/timings.json: 0:00, 0:25, 1:33, 2:39, 3:18, 3:50, 4:19, 4:43 (each >= 24 s).
- Looked at by eye in the final video.mp4: the changed sentences (2:01.5, 2:15.4, 2:17.5, 2:26.0, 2:40.5, 2:43.3,
  4:15.0, 4:28.0) and one frame every 20 s from 0:00 to 5:00 plus 5:13.5: captions match the new words, the new
  titles clear the BODYSCOPE watermark (fibrinogen title x 1000-1680, 12 h title x 1016-1664; watermark from
  x 1697), nothing wrong or overlapping beyond the minor layout points the fact-check listed as optional (S4).
