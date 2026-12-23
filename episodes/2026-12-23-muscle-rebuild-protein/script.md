# Script for checking - BodyScope long-form, 2026-12-23 (muscles after a workout, and protein)

Everything that is said, when it is said, and every piece of text that is on screen while it is said.
Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (fetched by `pipeline/setup.sh`).
44 sentences, 871 spoken words. Narration ends at 301.616 s; the video is 303.216 s (1.60 s of music tail after the last word).
Sentence start/end times are exact (where `pipeline/voice.py` placed each clip: `build/timings.json`).
Word times are ESTIMATES from `pipeline/align.py` (Kokoro returns no word timings: voiced regions are found from
the audio energy, the voice's own comma pauses are fixed points, and between them each word gets a share in
proportion to its phoneme count; inside a long clause they can be up to about 0.3 s off). Caption chunks and the
on-screen items that "land on a word" use the same estimates (the video uses no speech-recogniser timings; a recogniser
pass was run afterwards as a check only: see the notes in qc-report.md).
On-screen times are when an item is at 50% opacity or more (fades counted), by the window rules of `pipeline/compose.py`.
"Say" is shown only where the text sent to the voice differs from the caption spelling.

| # | key | kind | shot | start | end | length s | words | pause after s |
|---|---|---|---|---|---|---|---|---|
| 0 | h1 | hook | body | 0:00.00 | 0:03.63 | 3.63 | 10 | 0.25 |
| 1 | h2 | reveal | body | 0:03.88 | 0:12.25 | 8.37 | 28 | 0.28 |
| 2 | h3 | normal | body | 0:12.53 | 0:17.79 | 5.25 | 19 | 0.12 |
| 3 | h4 | normal | body | 0:17.91 | 0:25.30 | 7.40 | 23 | 0.12 |
| 4 | d1 | normal | thigh | 0:25.43 | 0:29.82 | 4.39 | 16 | 0.12 |
| 5 | d2 | normal | thigh | 0:29.94 | 0:36.19 | 6.25 | 18 | 0.12 |
| 6 | d3 | normal | thigh | 0:36.31 | 0:42.36 | 6.05 | 17 | 0.12 |
| 7 | d4 | normal | thigh | 0:42.48 | 0:49.32 | 6.84 | 22 | 0.12 |
| 8 | f1 | normal | thigh | 0:49.44 | 0:55.48 | 6.04 | 16 | 0.12 |
| 9 | f2 | normal | thigh | 0:55.60 | 1:02.48 | 6.89 | 19 | 0.12 |
| 10 | f3 | normal | thigh | 1:02.60 | 1:09.03 | 6.42 | 15 | 0.12 |
| 11 | f4 | normal | body | 1:09.14 | 1:20.33 | 11.18 | 30 | 0.12 |
| 12 | f5 | normal | body | 1:20.45 | 1:26.75 | 6.30 | 20 | 0.12 |
| 13 | m1 | normal | journey | 1:26.87 | 1:28.21 | 1.33 | 6 | 0.12 |
| 14 | m2 | normal | journey | 1:28.33 | 1:34.05 | 5.72 | 16 | 0.12 |
| 15 | m3 | normal | journey | 1:34.17 | 1:43.40 | 9.23 | 27 | 0.12 |
| 16 | m4 | normal | journey | 1:43.52 | 1:50.68 | 7.16 | 22 | 0.12 |
| 17 | m5 | normal | thigh | 1:50.80 | 1:59.66 | 8.86 | 27 | 0.12 |
| 18 | m6 | normal | thigh | 1:59.78 | 2:11.99 | 12.21 | 31 | 0.12 |
| 19 | m7 | normal | thigh | 2:12.11 | 2:16.66 | 4.55 | 13 | 0.12 |
| 20 | n1 | normal | body | 2:16.78 | 2:24.11 | 7.33 | 23 | 0.12 |
| 21 | t1 | normal | body | 2:24.23 | 2:27.84 | 3.61 | 11 | 0.12 |
| 22 | t2 | normal | thigh | 2:27.96 | 2:33.19 | 5.24 | 14 | 0.12 |
| 23 | t3 | normal | thigh | 2:33.31 | 2:43.43 | 10.11 | 31 | 0.12 |
| 24 | t4 | normal | thigh | 2:43.55 | 2:49.48 | 5.93 | 15 | 0.12 |
| 25 | t5 | normal | body | 2:49.60 | 2:56.52 | 6.92 | 20 | 0.12 |
| 26 | p1 | question | journey | 2:56.64 | 2:59.17 | 2.53 | 10 | 0.75 |
| 27 | p2 | normal | journey | 2:59.92 | 3:10.00 | 10.09 | 29 | 0.12 |
| 28 | p3 | normal | journey | 3:10.12 | 3:15.88 | 5.76 | 16 | 0.12 |
| 29 | p4 | normal | journey | 3:16.00 | 3:26.25 | 10.25 | 28 | 0.12 |
| 30 | p5 | normal | journey | 3:26.37 | 3:34.25 | 7.88 | 22 | 0.12 |
| 31 | p6 | normal | journey | 3:34.38 | 3:41.06 | 6.69 | 24 | 0.12 |
| 32 | p7 | normal | journey | 3:41.18 | 3:49.59 | 8.41 | 25 | 0.12 |
| 33 | o1 | normal | body | 3:49.71 | 3:58.43 | 8.72 | 23 | 0.12 |
| 34 | o2 | normal | body | 3:58.55 | 4:07.62 | 9.07 | 24 | 0.12 |
| 35 | o3 | normal | body | 4:07.74 | 4:14.03 | 6.29 | 22 | 0.12 |
| 36 | o4 | normal | body | 4:14.15 | 4:22.35 | 8.19 | 21 | 0.12 |
| 37 | o5 | normal | body | 4:22.47 | 4:32.94 | 10.47 | 30 | 0.12 |
| 38 | u1 | question | thigh | 4:33.06 | 4:34.13 | 1.07 | 4 | 0.22 |
| 39 | u3 | normal | thigh | 4:34.35 | 4:39.70 | 5.35 | 14 | 0.12 |
| 40 | u4 | normal | thigh | 4:39.82 | 4:46.85 | 7.03 | 21 | 0.12 |
| 41 | u5 | normal | body | 4:46.97 | 4:54.41 | 7.44 | 27 | 0.12 |
| 42 | u6 | question | body | 4:54.53 | 4:57.93 | 3.40 | 11 | 0.22 |
| 43 | u7 | normal | body | 4:58.15 | 5:01.62 | 3.46 | 11 | 0.00 |

## 0 (h1). [hook] 0:00.00-0:03.63 (0.00-3.63 s), shot `body`
Text: Right now, your muscles are taking themselves apart and rebuilding.
Captions: Right now, | your muscles are | *taking themselves apart* | and *rebuilding.*
Phonemes: `ɹˈaɪt nˈaʊ, jʊɹ mˈʌsəlz ɑːɹ tˈeɪkɪŋ ðɛmsˈɛlvz ɐpˈɑːɹt ænd ɹᵻbˈɪldɪŋ.`
Word times (start-end, s): Right 0.03-0.32 · now, 0.32-0.55 · your 0.55-0.72 · muscles 0.72-1.13 · are 1.13-1.31 · taking 1.31-1.71 · themselves 1.71-2.24 · apart 2.24-2.67 · and 2.67-2.85 · rebuilding. 2.85-3.58
Cut-off check: last word "rebuilding." ends about 3.579 s, clip ends 3.634 s; tail level -43.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:00.00-0:03.73 (3.7 s) title: INSIDE YOUR MUSCLES / AFTER A WORKOUT

## 1 (h2). [reveal] 0:03.88-0:12.25 (3.88-12.25 s), shot `body`
Text: In one study of eight young men, about one and a half percent of the contractile protein in a resting thigh muscle was newly built every single day.
Captions: In one study | of 8 young men, | about *1.5%* | of the contractile protein | in a resting thigh muscle | was *newly built* | every single day.
Phonemes: `ɪn wˈʌn stˈʌdi ʌv ˈeɪt jˈʌŋ mˈɛn, ɐbˌaʊt wˈʌn ænd ɐ hˈæf pɚsˈɛnt ʌvðə kəntɹˈæktaɪl pɹˈoʊtiːn ɪn ɐ ɹˈɛstɪŋ θˈaɪ mˈʌsəl wʌz nˈuːli bˈɪlt ˈɛvɹi sˈɪŋɡəl dˈeɪ.`
Word times (start-end, s): In 3.91-4.09 · one 4.09-4.34 · study 4.34-4.70 · of 4.70-4.83 · eight 4.83-5.09 · young 5.09-5.33 · men, 5.33-5.58 · about 5.58-5.99 · one 5.99-6.23 · and 6.23-6.42 · a 6.42-6.60 · half 6.60-6.84 · percent 6.84-7.27 · of 7.27-7.39 · the 7.39-7.52 · contractile 7.52-8.33 · protein 8.33-8.88 · in 8.88-9.07 · a 9.07-9.25 · resting 9.25-9.68 · thigh 9.68-9.92 · muscle 9.92-10.34 · was 10.34-10.52 · newly 10.52-10.88 · built 10.88-11.23 · every 11.23-11.53 · single 11.53-11.96 · day. 11.96-12.20
Cut-off check: last word "day." ends about 12.204 s, clip ends 12.252 s; tail level -48.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:04.01-0:12.53 (8.5 s) panel title (balance drawing, tagged ILLUSTRATION): A RESTING THIGH MUSCLE
  - NEW  0:04.01-0:12.53 (8.5 s) drawn words: CONTRACTILE PROTEIN / FREE AMINO ACIDS / BREAKDOWN / BUILDING
  - NEW  0:04.01-0:12.38 (8.4 s) text: WILKINSON 2014 · 8 YOUNG MEN · NON-EXERCISED LEG
  - NEW  0:05.60-0:12.53 (6.9 s) panel state line: ~1.5% NEWLY BUILT EVERY DAY

## 2 (h3). [normal] 0:12.53-0:17.79 (12.53-17.79 s), shot `body`
Text: A workout does not build muscle on the spot: it tips that balance for the next day or two.
Captions: A workout | does *not* build muscle | on the spot: | it *tips that balance* | for the next day or two.
Phonemes: `ɐ wˈɜːkaʊt dʌznˌɑːt bˈɪld mˈʌsəl ɔnðə spˈɑːt: ɪt tˈɪps ðæt bˈæləns fɚðə nˈɛkst dˈeɪ ɔːɹ tˈuː.`
Word times (start-end, s): A 12.56-12.73 · workout 12.73-13.20 · does 13.20-13.43 · not 13.43-13.71 · build 13.71-14.00 · muscle 14.00-14.34 · on 14.34-14.51 · the 14.51-14.65 · spot: 14.65-15.03 · it 15.03-15.22 · tips 15.22-15.51 · that 15.51-15.74 · balance 15.74-16.16 · for 16.16-16.38 · the 16.38-16.50 · next 16.50-16.86 · day 16.86-17.10 · or 17.10-17.27 · two. 17.27-17.73
Cut-off check: last word "two." ends about 17.727 s, clip ends 17.787 s; tail level -43.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:12.53-0:17.76 (5.2 s) panel title (balance drawing, tagged ILLUSTRATION): AFTER A WORKOUT
  - NEW  0:12.53-0:17.76 (5.2 s) drawn words: CONTRACTILE PROTEIN / FREE AMINO ACIDS / BREAKDOWN / BUILDING
  - NEW  0:12.66-0:17.76 (5.1 s) text: TIME COURSE: PHILLIPS 1997 · SCHEMATIC DRAWING
  - NEW  0:14.53-0:17.76 (3.2 s) panel state line: TOWARD BUILDING FOR 24-48 H

## 3 (h4). [normal] 0:17.91-0:25.30 (17.91-25.30 s), shot `body`
Text: Let's follow one workout hour by hour, and see why tiny tears and the famous protein limit are both shakier than they sound.
Say (sent to the voice): Let's follow one workout hour by hour, and see why tiny tares and the famous protein limit are both shakier than they sound.
Captions: Let's follow one workout | *hour by hour,* | and see why *tiny tears* | and the famous *protein limit* | are both shakier | than they sound.
Phonemes: `lˈɛts fˈɑːloʊ wˈʌn wˈɜːkaʊt ˈaʊɚ baɪ ˈaʊɚ, ænd sˈiː wˌaɪ tˈaɪni tˈɛɹz ænd ðə fˈeɪməs pɹˈoʊtiːn lˈɪmɪt ɑːɹ bˈoʊθ ʃˈeɪkiɚ ðɐn ðeɪ sˈaʊnd.`
Word times (start-end, s): Let's 17.94-18.26 · follow 18.26-18.70 · one 18.70-18.96 · workout 18.96-19.47 · hour 19.47-19.73 · by 19.73-19.98 · hour, 19.98-20.24 · and 20.24-20.43 · see 20.43-20.69 · why 20.69-20.95 · tiny 20.95-21.34 · tares 21.34-21.68 · and 21.68-21.88 · the 21.88-22.00 · famous 22.00-22.45 · protein 22.45-23.06 · limit 23.06-23.46 · are 23.46-23.65 · both 23.65-23.97 · shakier 23.97-24.41 · than 24.41-24.61 · they 24.61-24.80 · sound. 24.80-25.19
Cut-off check: last word "sound." ends about 25.187 s, clip ends 25.305 s; tail level -47.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:18.03-0:25.28 (7.2 s) text: ONE WORKOUT, / HOUR BY HOUR
  - NEW  0:20.95-0:25.28 (4.3 s) text: TINY TEARS?
  - NEW  0:22.03-0:25.28 (3.2 s) text: A PROTEIN LIMIT?

## 4 (d1). [normal] 0:25.43-0:29.82 (25.43-29.82 s), shot `thigh`
Text: Take the big muscle on the front of your thigh, which several of these studies sampled.
Captions: Take the big muscle | on the *front of your thigh,* | which several | of these studies sampled.
Phonemes: `tˈeɪk ðə bˈɪɡ mˈʌsəl ɔnðə fɹˈʌnt ʌv jʊɹ θˈaɪ, wˌɪtʃ sˈɛvɹəl ʌv ðiːz stˈʌdiz sˈæmpəld.`
Word times (start-end, s): Take 25.45-25.76 · the 25.76-25.89 · big 25.89-26.11 · muscle 26.11-26.45 · on 26.45-26.62 · the 26.62-26.73 · front 26.73-27.07 · of 27.07-27.18 · your 27.18-27.35 · thigh, 27.35-27.58 · which 27.58-27.86 · several 27.86-28.25 · of 28.25-28.36 · these 28.36-28.66 · studies 28.66-29.05 · sampled. 29.05-29.50
Cut-off check: last word "sampled." ends about 29.505 s, clip ends 29.816 s; tail level -42.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:25.55-0:29.79 (4.2 s) label on the 3D model: QUADRICEPS / (FRONT OF THE THIGH)
  - NEW  0:25.55-0:49.29 (23.7 s) chapter chip: HOUR 0 · THE WORKOUT
  - NEW  0:26.05-0:29.79 (3.7 s) label on the 3D model: VASTUS LATERALIS: / SAMPLED IN SEVERAL / OF THESE STUDIES

## 5 (d2). [normal] 0:29.94-0:36.19 (29.94-36.19 s), shot `thigh`
Text: Its fibers are packed with repeating units called sarcomeres, where filaments of actin and myosin produce the pull.
Captions: Its fibers are packed | with repeating units | called *sarcomeres,* | where filaments of | *actin* and *myosin* | produce the pull.
Phonemes: `ɪts fˈaɪbɚz ɑːɹ pˈækt wɪð ɹᵻpˈiːɾɪŋ jˈuːnɪts kˈɔːld sˈɑːɹkəmˌɪɹz, wˌɛɹ fˈɪləmənts ʌv ˈæktɪn ænd mˈaɪəsˌɪn pɹədˈuːs ðə pˈʊl.`
Word times (start-end, s): Its 29.96-30.14 · fibers 30.14-30.54 · are 30.54-30.71 · packed 30.71-31.00 · with 31.00-31.21 · repeating 31.21-31.73 · units 31.73-32.21 · called 32.21-32.56 · sarcomeres, 32.56-33.25 · where 33.25-33.55 · filaments 33.55-34.12 · of 34.12-34.24 · actin 34.24-34.62 · and 34.62-34.79 · myosin 34.79-35.31 · produce 35.31-35.79 · the 35.79-35.90 · pull. 35.90-36.13
Cut-off check: last word "pull." ends about 36.133 s, clip ends 36.189 s; tail level -44.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 0:25.55-0:49.29 (23.7 s) chapter chip: HOUR 0 · THE WORKOUT
  - NEW  0:30.06-0:36.31 (6.2 s) panel title (sarcomere drawing, tagged ILLUSTRATION): SARCOMERES: ACTIN + MYOSIN
  - NEW  0:30.06-0:36.31 (6.2 s) drawn words: Z-DISC
  - NEW  0:30.06-0:36.16 (6.1 s) text: SWEENEY & HAMMERS 2018 (REVIEW) · DRAWN, NOT TO SCALE

## 6 (d3). [normal] 0:36.31-0:42.36 (36.31-42.36 s), shot `thigh`
Text: During the exercise itself, protein building in muscle does not speed up: it appears to slow down.
Captions: During the exercise itself, | protein building in muscle | does *not* speed up: | it appears to *slow down.*
Phonemes: `dˈʊɹɹɪŋ ðɪ ˈɛksɚsˌaɪz ɪtsˈɛlf, pɹˈoʊtiːn bˈɪldɪŋ ɪn mˈʌsəl dʌznˌɑːt spˈiːd ˈʌp: ɪɾ ɐpˈɪɹz tə slˈoʊ dˈaʊn.`
Word times (start-end, s): During 36.34-36.77 · the 36.77-36.89 · exercise 36.89-37.50 · itself, 37.50-37.96 · protein 37.96-38.51 · building 38.51-38.94 · in 38.94-39.12 · muscle 39.12-39.49 · does 39.49-39.74 · not 39.74-40.10 · speed 40.10-40.50 · up: 40.50-40.73 · it 40.73-40.85 · appears 40.85-41.22 · to 41.22-41.40 · slow 41.40-41.70 · down. 41.70-42.30
Cut-off check: last word "down." ends about 42.304 s, clip ends 42.362 s; tail level -46.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 0:25.55-0:49.29 (23.7 s) chapter chip: HOUR 0 · THE WORKOUT
  - NEW  0:36.31-0:42.48 (6.2 s) panel title (squat drawing, tagged ILLUSTRATION): DURING THE WORKOUT
  - NEW  0:36.31-0:42.48 (6.2 s) drawn words: FRONT OF THE THIGH / PROTEIN BUILDING / AT REST
  - NEW  0:36.43-0:42.33 (5.9 s) text: KUMAR 2009 (REVIEW) · LEVEL IS SCHEMATIC ONLY

## 7 (d4). [normal] 0:42.48-0:49.32 (42.48-49.32 s), shot `thigh`
Text: What the muscle registers is tension, widely seen as the main trigger for growth, though its sensor is still not pinned down.
Captions: What the muscle registers | is *tension,* | widely seen as | the main trigger for growth, | though its sensor | is still *not pinned down.*
Phonemes: `wˌʌt ðə mˈʌsəl ɹˈɛdʒɪstɚz ɪz tˈɛnʃən, wˈaɪdli sˈiːn æz ðə mˈeɪn tɹˈɪɡɚ fɔːɹ ɡɹˈoʊθ, ðˌoʊ ɪts sˈɛnsɚɹ ɪz stˈɪl nˌɑːt pˈɪnd dˈaʊn.`
Word times (start-end, s): What 42.51-42.76 · the 42.76-42.89 · muscle 42.89-43.26 · registers 43.26-43.89 · is 43.89-44.02 · tension, 44.02-44.47 · widely 44.47-44.93 · seen 44.93-45.25 · as 45.25-45.37 · the 45.37-45.50 · main 45.50-45.84 · trigger 45.84-46.22 · for 46.22-46.47 · growth, 46.47-46.85 · though 46.85-47.15 · its 47.15-47.34 · sensor 47.34-47.72 · is 47.72-47.85 · still 47.85-48.17 · not 48.17-48.58 · pinned 48.58-48.90 · down. 48.90-49.21
Cut-off check: last word "down." ends about 49.213 s, clip ends 49.319 s; tail level -40.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 0:25.55-0:49.29 (23.7 s) chapter chip: HOUR 0 · THE WORKOUT
  - NEW  0:42.48-0:49.29 (6.8 s) panel title (squat drawing, tagged ILLUSTRATION): TENSION ON THE MUSCLE
  - NEW  0:42.48-0:49.29 (6.8 s) drawn words: FRONT OF THE THIGH
  - NEW  0:42.61-0:49.29 (6.7 s) text: VAN EVERY 2025 · WACKERHAGE 2019 (REVIEWS)
  - NEW  0:44.03-0:49.29 (5.3 s) panel label: TENSION: WIDELY SEEN AS / THE MAIN TRIGGER FOR GROWTH
  - NEW  0:46.05-0:49.29 (3.2 s) panel label: ITS SENSOR: / NOT PINNED DOWN

## 8 (f1). [normal] 0:49.44-0:55.48 (49.44-55.48 s), shot `thigh`
Text: After the last rep, a signaling hub inside the fibers, called mTOR complex one, switches on.
Say (sent to the voice): After the last rep, a signaling hub inside the fibers, called em-tor complex one, switches on.
Captions: After the last rep, | a signaling hub | inside the fibers, | called *mTOR complex 1,* | *switches on.*
Phonemes: `ˈæftɚ ðə lˈæst ɹˈɛp, ɐ sˈɪɡnəlɪŋ hˈʌb ɪnsˈaɪd ðə fˈaɪbɚz, kˈɔːld ˈɛmtˈɔːɹ kˈɑːmplɛks wˌʌn, swˈɪtʃᵻz ˈɔn.`
Word times (start-end, s): After 49.47-49.78 · the 49.78-49.91 · last 49.91-50.22 · rep, 50.22-50.48 · a 50.48-50.67 · signaling 50.67-51.23 · hub 51.23-51.49 · inside 51.49-51.93 · the 51.93-52.06 · fibers, 52.06-52.53 · called 52.53-52.92 · em-tor 52.92-53.43 · complex 53.43-54.06 · one, 54.06-54.38 · switches 54.38-54.89 · on. 54.89-55.09
Cut-off check: last word "on." ends about 55.087 s, clip ends 55.479 s; tail level -47.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  0:49.56-0:55.60 (6.0 s) panel title (mtor drawing, tagged ILLUSTRATION): A SIGNALING HUB: mTORC1
  - NEW  0:49.56-0:55.60 (6.0 s) panel label: INSIDE THE MUSCLE FIBER
  - NEW  0:49.56-0:55.60 (6.0 s) drawn words: TENSION / ? (sensor) / mTORC1 OFF, then ON / PROTEIN BUILDING
  - NEW  0:49.56-0:55.45 (5.9 s) text: DRUMMOND 2009 · MEASURED IN HUMAN MUSCLE
  - NEW  0:49.56-1:08.99 (19.4 s) chapter chip: HOURS 1-3 · THE SWITCH
  - NEW  0:52.20-0:55.60 (3.4 s) panel label: mTORC1 = mTOR COMPLEX 1

## 9 (f2). [normal] 0:55.60-1:02.48 (55.60-62.48 s), shot `thigh`
Text: When volunteers took a drug that blocks it before exercising, the early rise in protein building did not happen.
Captions: When volunteers took a drug | that *blocks* it | before exercising, | the early rise | in protein building | did *not* happen.
Phonemes: `wˌɛn vˌɑːləntˈɪɹz tˈʊk ɐ dɹˈʌɡ ðæt blˈɑːks ɪt bᵻfˌɔːɹ ˈɛksɚsˌaɪzɪŋ, ðɪ ˈɜːli ɹˈaɪz ɪn pɹˈoʊtiːn bˈɪldɪŋ dɪdnˌɑːt hˈæpən.`
Word times (start-end, s): When 55.63-55.87 · volunteers 55.87-56.57 · took 56.57-56.81 · a 56.81-56.98 · drug 56.98-57.31 · that 57.31-57.55 · blocks 57.55-58.00 · it 58.00-58.12 · before 58.12-58.53 · exercising, 58.53-59.31 · the 59.31-59.43 · early 59.43-59.72 · rise 59.72-60.02 · in 60.02-60.19 · protein 60.19-60.74 · building 60.74-61.15 · did 61.15-61.38 · not 61.38-61.68 · happen. 61.68-62.05
Cut-off check: last word "happen." ends about 62.052 s, clip ends 62.484 s; tail level -48.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 0:49.56-1:08.99 (19.4 s) chapter chip: HOURS 1-3 · THE SWITCH
  - NEW  0:55.60-1:02.60 (7.0 s) panel title (mtor drawing, tagged ILLUSTRATION): WITH A DRUG THAT BLOCKS IT
  - NEW  0:55.60-1:02.60 (7.0 s) drawn words: TENSION / ? (sensor) / mTORC1 OFF, then ON / PROTEIN BUILDING / DRUG
  - NEW  0:55.72-1:02.60 (6.9 s) panel label: INSIDE THE MUSCLE FIBER
  - NEW  0:55.72-1:02.45 (6.7 s) text: DRUMMOND 2009 · HUMAN VOLUNTEERS · DRUG: RAPAMYCIN
  - NEW  0:59.21-1:02.60 (3.4 s) panel label: EARLY RISE IN PROTEIN BUILDING / (~40% AT 1-2 H): BLOCKED

## 10 (f3). [normal] 1:02.60-1:09.03 (62.60-69.03 s), shot `thigh`
Text: That building is done by ribosomes: molecular machines that join amino acids into new protein.
Say (sent to the voice): That building is done by rybosomes: molecular machines that join amino acids into new protein.
Captions: That building is done | by *ribosomes:* | molecular machines | that join amino acids | into *new protein.*
Phonemes: `ðæt bˈɪldɪŋ ɪz dˈʌn baɪ ɹˈaɪbəsˌoʊmz: məlˈɛkjʊlɚ məʃˈiːnz ðæt dʒˈɔɪn ɐmˈiːnoʊ ˈæsɪdz ˌɪntʊ nˈuː pɹˈoʊtiːn.`
Word times (start-end, s): That 62.64-62.95 · building 62.95-63.38 · is 63.38-63.53 · done 63.53-63.78 · by 63.78-64.02 · rybosomes: 64.02-64.86 · molecular 64.86-65.47 · machines 65.47-65.97 · that 65.97-66.28 · join 66.28-66.65 · amino 66.65-67.14 · acids 67.14-67.51 · into 67.51-67.82 · new 67.82-68.08 · protein. 68.08-68.64
Cut-off check: last word "protein." ends about 68.636 s, clip ends 69.025 s; tail level -47.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 0:49.56-1:08.99 (19.4 s) chapter chip: HOURS 1-3 · THE SWITCH
  - NEW  1:02.60-1:08.99 (6.4 s) panel title (ribosome drawing, tagged ILLUSTRATION): RIBOSOMES BUILD NEW PROTEIN
  - NEW  1:02.60-1:08.99 (6.4 s) drawn words: RIBOSOME / AMINO ACIDS / NEW PROTEIN CHAIN
  - NEW  1:02.73-1:08.99 (6.3 s) text: FIGUEIREDO & McCARTHY 2019 (REVIEW) · NOT TO SCALE

## 11 (f4). [normal] 1:09.14-1:20.33 (69.14-80.33 s), shot `body`
Text: In eight untrained volunteers, muscle protein building was up one hundred twelve percent three hours after a workout, sixty-five percent after a day, and still thirty-four percent after two days.
Captions: In 8 untrained volunteers, | muscle protein building | was up *112%* | 3 hours after a workout, | *65%* after a day, | and still *34%* | after two days.
Phonemes: `ɪn ˈeɪt ʌntɹˈeɪnd vˌɑːləntˈɪɹz, mˈʌsəl pɹˈoʊtiːn bˈɪldɪŋ wʌz ˌʌp wˈʌn hˈʌndɹɪd twˈɛlv pɚsˈɛnt θɹˈiː ˈaʊɚz ˈæftɚɹ ɐ wˈɜːkaʊt, sˈɪkstifˈaɪv pɚsˈɛnt ˈæftɚɹ ɐ dˈeɪ, ænd stˈɪl θˈɜːɾifˈɔːɹ pɚsˈɛnt ˈæftɚ tˈuː dˈeɪz.`
Word times (start-end, s): In 69.18-69.36 · eight 69.36-69.59 · untrained 69.59-70.11 · volunteers, 70.11-70.81 · muscle 70.81-71.15 · protein 71.15-71.70 · building 71.70-72.11 · was 72.11-72.28 · up 72.28-72.45 · one 72.45-72.71 · hundred 72.71-73.18 · twelve 73.18-73.55 · percent 73.55-73.97 · three 73.97-74.26 · hours 74.26-74.55 · after 74.55-74.85 · a 74.85-75.03 · workout, 75.03-75.49 · sixty-five 75.68-76.46 · percent 76.46-76.90 · after 76.90-77.22 · a 77.22-77.41 · day, 77.41-77.68 · and 77.68-77.88 · still 77.88-78.19 · thirty-four 78.19-78.89 · percent 78.89-79.33 · after 79.33-79.69 · two 79.69-79.94 · days. 79.94-80.27
Cut-off check: last word "days." ends about 80.270 s, clip ends 80.329 s; tail level -45.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  1:09.27-1:20.75 (11.5 s) panel title (bars drawing, tagged ILLUSTRATION): PROTEIN BUILDING VS REST
  - NEW  1:09.27-1:20.75 (11.5 s) text: PHILLIPS 1997 · 8 UNTRAINED VOLUNTEERS · NOT FED
  - NEW  1:09.27-1:26.72 (17.5 s) chapter chip: HOURS 3-48 · THE BUILD
  - NEW  1:12.65-1:20.75 (8.1 s) bar: 3 HOURS AFTER THE WORKOUT: +112%
  - NEW  1:15.88-1:20.75 (4.9 s) bar: 24 HOURS AFTER: +65%
  - NEW  1:17.55-1:20.75 (3.2 s) bar: 48 HOURS AFTER: +34%

## 12 (f5). [normal] 1:20.45-1:26.75 (80.45-86.75 s), shot `body`
Text: But breakdown rose too, and because they had not eaten, the muscle was still losing more protein than it made.
Captions: But *breakdown* rose too, | and because they | had not eaten, | the muscle was still | *losing more protein* | than it made.
Phonemes: `bˌʌt bɹˈeɪkdaʊn ɹˈoʊz tˈuː, ænd bɪkˈʌz ðeɪ hæd nˌɑːt ˈiːʔn, ðə mˈʌsəl wʌz stˈɪl lˈuːzɪŋ mˈɔːɹ pɹˈoʊtiːn ðɐn ɪt mˈeɪd.`
Word times (start-end, s): But 80.48-80.76 · breakdown 80.76-81.36 · rose 81.36-81.66 · too, 81.66-81.90 · and 81.90-82.08 · because 82.08-82.44 · they 82.44-82.62 · had 82.62-82.86 · not 82.86-83.20 · eaten, 83.20-83.50 · the 83.50-83.63 · muscle 83.63-83.98 · was 83.98-84.16 · still 84.16-84.46 · losing 84.46-84.88 · more 84.88-85.18 · protein 85.18-85.71 · than 85.71-85.90 · it 85.90-86.02 · made. 86.02-86.33
Cut-off check: last word "made." ends about 86.332 s, clip ends 86.753 s; tail level -47.6 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:09.27-1:20.75 (11.5 s) panel title (bars drawing, tagged ILLUSTRATION): PROTEIN BUILDING VS REST
  - held 1:09.27-1:20.75 (11.5 s) text: PHILLIPS 1997 · 8 UNTRAINED VOLUNTEERS · NOT FED
  - held 1:09.27-1:26.72 (17.5 s) chapter chip: HOURS 3-48 · THE BUILD
  - held 1:12.65-1:20.75 (8.1 s) bar: 3 HOURS AFTER THE WORKOUT: +112%
  - held 1:15.88-1:20.75 (4.9 s) bar: 24 HOURS AFTER: +65%
  - held 1:17.55-1:20.75 (3.2 s) bar: 48 HOURS AFTER: +34%
  - NEW  1:20.75-1:26.72 (6.0 s) panel title (balance drawing, tagged ILLUSTRATION): SAME STUDY: THE NET RESULT
  - NEW  1:20.75-1:26.72 (6.0 s) drawn words: CONTRACTILE PROTEIN / FREE AMINO ACIDS / BREAKDOWN / BUILDING
  - NEW  1:20.75-1:26.72 (6.0 s) text: PHILLIPS 1997 · SMALLER LOSS THAN AT REST
  - NEW  1:23.50-1:26.72 (3.2 s) panel state line: NOT FED: STILL A NET LOSS

## 13 (m1). [normal] 1:26.87-1:28.21 (86.87-88.21 s), shot `journey`
Text: This is where food comes in.
Captions: This is where | *food* comes in.
Phonemes: `ðɪs ɪz wˌɛɹ fˈuːd kˈʌmz ˈɪn.`
Word times (start-end, s): This 86.91-87.12 · is 87.12-87.23 · where 87.23-87.44 · food 87.44-87.72 · comes 87.72-87.99 · in. 87.99-88.15
Cut-off check: last word "in." ends about 88.153 s, clip ends 88.207 s; tail level -46.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  1:27.00-1:50.65 (23.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES

## 14 (m2). [normal] 1:28.33-1:34.05 (88.33-94.05 s), shot `journey`
Text: Protein is broken down in your stomach and small intestine, and its amino acids are absorbed.
Captions: Protein is broken down | in your *stomach* | and *small intestine,* | and its amino acids | are *absorbed.*
Phonemes: `pɹˈoʊtiːn ɪz bɹˈoʊkən dˌaʊn ɪn jʊɹ stˈʌmək ænd smˈɔːl ɪntˈɛstɪn, ænd ɪts ɐmˈiːnoʊ ˈæsɪdz ɑːɹ ɐbsˈɔːɹbd.`
Word times (start-end, s): Protein 88.36-88.90 · is 88.90-89.02 · broken 89.02-89.54 · down 89.54-89.84 · in 89.84-90.02 · your 90.02-90.22 · stomach 90.22-90.64 · and 90.64-90.82 · small 90.82-91.19 · intestine, 91.19-91.78 · and 91.86-92.05 · its 92.05-92.24 · amino 92.24-92.75 · acids 92.75-93.13 · are 93.13-93.33 · absorbed. 93.33-93.93
Cut-off check: last word "absorbed." ends about 93.927 s, clip ends 94.049 s; tail level -45.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:27.00-1:50.65 (23.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - NEW  1:28.45-1:34.02 (5.6 s) panel title (digest drawing, tagged ILLUSTRATION): PROTEIN → AMINO ACIDS
  - NEW  1:28.45-1:34.02 (5.6 s) drawn words: PROTEIN / AMINO ACIDS / GUT WALL / BLOOD
  - NEW  1:28.45-1:34.02 (5.6 s) text: PINCKAERS 2021 (REVIEW) · DRAWN, NOT TO SCALE
  - NEW  1:30.22-1:34.02 (3.8 s) label on the 3D model: STOMACH
  - NEW  1:30.83-1:34.02 (3.2 s) label on the 3D model: SMALL INTESTINE

## 15 (m3). [normal] 1:34.17-1:43.40 (94.17-103.40 s), shot `journey`
Text: In a tracer study of twelve young men at rest, the gut and liver kept about forty-five percent of the amino acids from a twenty-gram protein drink.
Captions: In a tracer study | of 12 young men at rest, | the *gut and liver* | kept about *45%* | of the amino acids | from a 20-gram protein drink.
Phonemes: `ɪn ɐ tɹˈeɪsɚ stˈʌdi ʌv twˈɛlv jˈʌŋ mˈɛn æt ɹˈɛst, ðə ɡˈʌt ænd lˈɪvɚ kˈɛpt ɐbˌaʊt fˈɔːɹɾifˈaɪv pɚsˈɛnt ʌvðɪ ɐmˈiːnoʊ ˈæsɪdz fɹʌm ɐ twˈɛntiɡɹˈæm pɹˈoʊtiːn dɹˈɪŋk.`
Word times (start-end, s): In 94.21-94.39 · a 94.39-94.58 · tracer 94.58-95.01 · study 95.01-95.38 · of 95.38-95.50 · twelve 95.50-95.87 · young 95.87-96.11 · men 96.11-96.36 · at 96.36-96.48 · rest, 96.48-96.79 · the 96.79-96.97 · gut 96.97-97.25 · and 97.25-97.43 · liver 97.43-97.74 · kept 97.74-98.05 · about 98.05-98.44 · forty-five 98.44-99.18 · percent 99.18-99.62 · of 99.62-99.75 · the 99.75-99.87 · amino 99.87-100.36 · acids 100.36-100.73 · from 100.73-100.97 · a 100.97-101.16 · twenty-gram 101.16-101.92 · protein 101.92-102.48 · drink. 102.48-102.91
Cut-off check: last word "drink." ends about 102.910 s, clip ends 103.401 s; tail level -41.4 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:27.00-1:50.65 (23.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - NEW  1:34.29-1:50.65 (16.4 s) label on the 3D model: LIVER
  - NEW  1:34.29-1:50.65 (16.4 s) label on the 3D model: GUT
  - NEW  1:34.29-1:50.65 (16.4 s) text: A 20 G PROTEIN DRINK
  - NEW  1:34.29-1:50.65 (16.4 s) text: GROEN 2015 · 12 YOUNG MEN AT REST · OVER 5 HOURS
  - NEW  1:37.74-1:50.65 (12.9 s) text: ~45% KEPT BY GUT + LIVER

## 16 (m4). [normal] 1:43.52-1:50.68 (103.52-110.68 s), shot `journey`
Text: The rest reached the bloodstream, and after five hours, an estimated eleven percent of the drink had been built into muscle protein.
Captions: The rest reached | the *bloodstream,* | and after 5 hours, | an estimated *11%* | of the drink | had been built | into *muscle protein.*
Phonemes: `ðə ɹˈɛst ɹˈiːtʃt ðə blˈʌdstɹiːm, ænd ˈæftɚ fˈaɪv ˈaʊɚz, ɐn ˈɛstᵻmˌeɪɾᵻd ᵻlˈɛvən pɚsˈɛnt ʌvðə dɹˈɪŋk hɐdbɪn bˈɪlt ˌɪntʊ mˈʌsəl pɹˈoʊtiːn.`
Word times (start-end, s): The 103.56-103.68 · rest 103.68-103.97 · reached 103.97-104.40 · the 104.40-104.52 · bloodstream, 104.52-105.18 · and 105.18-105.41 · after 105.41-105.72 · five 105.72-106.02 · hours, 106.02-106.31 · an 106.31-106.43 · estimated 106.43-107.17 · eleven 107.17-107.58 · percent 107.58-108.00 · of 108.00-108.12 · the 108.12-108.24 · drink 108.24-108.60 · had 108.60-108.83 · been 108.83-109.07 · built 109.07-109.40 · into 109.40-109.70 · muscle 109.70-110.08 · protein. 110.08-110.61
Cut-off check: last word "protein." ends about 110.614 s, clip ends 110.679 s; tail level -46.3 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:27.00-1:50.65 (23.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - held 1:34.29-1:50.65 (16.4 s) label on the 3D model: LIVER
  - held 1:34.29-1:50.65 (16.4 s) label on the 3D model: GUT
  - held 1:34.29-1:50.65 (16.4 s) text: A 20 G PROTEIN DRINK
  - held 1:34.29-1:50.65 (16.4 s) text: GROEN 2015 · 12 YOUNG MEN AT REST · OVER 5 HOURS
  - held 1:37.74-1:50.65 (12.9 s) text: ~45% KEPT BY GUT + LIVER
  - NEW  1:43.69-1:50.65 (7.0 s) text: ~55% REACHED THE BLOOD
  - NEW  1:46.32-1:50.65 (4.3 s) text: ~11% OF THE DRINK: BUILT INTO / MUSCLE PROTEIN (ESTIMATE)

## 17 (m5). [normal] 1:50.80-1:59.66 (110.80-119.66 s), shot `thigh`
Text: In the muscle, amino acids do two jobs: they are the raw material, and one of them, leucine, is also a signal that helps switch mTOR on.
Say (sent to the voice): In the muscle, amino acids do two jobs: they are the raw material, and one of them, leucine, is also a signal that helps switch em-tor on.
Captions: In the muscle, | amino acids do *two jobs:* | they are the *raw material,* | and one of them, *leucine,* | is also a *signal* | that helps switch mTOR on.
Phonemes: `ɪnðə mˈʌsəl, ɐmˈiːnoʊ ˈæsɪdz dˈuː tˈuː dʒˈɑːbz: ðeɪ ɑːɹ ðə ɹˈɔː mətˈɪɹiəl, ænd wˈʌn ʌv ðˌɛm, lˈuːsiːn, ɪz ˈɔːlsoʊ ɐ sˈɪɡnəl ðæt hˈɛlps swˈɪtʃ ˈɛmtˈɔːɹ ˈɔn.`
Word times (start-end, s): In 110.83-111.02 · the 111.02-111.15 · muscle, 111.15-111.54 · amino 111.54-112.05 · acids 112.05-112.43 · do 112.43-112.73 · two 112.73-112.98 · jobs: 112.98-113.43 · they 113.43-113.62 · are 113.62-113.81 · the 113.81-113.94 · raw 113.94-114.19 · material, 114.19-114.77 · and 114.77-114.96 · one 114.96-115.21 · of 115.21-115.34 · them, 115.34-115.60 · leucine, 115.60-116.11 · is 116.11-116.24 · also 116.24-116.71 · a 116.71-116.90 · signal 116.90-117.35 · that 117.35-117.60 · helps 117.60-117.98 · switch 117.98-118.36 · em-tor 118.36-118.89 · on. 118.89-119.08
Cut-off check: last word "on." ends about 119.076 s, clip ends 119.663 s; tail level -47.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  1:50.92-2:02.13 (11.2 s) panel title (mtor drawing, tagged ILLUSTRATION): AMINO ACIDS: TWO JOBS
  - NEW  1:50.92-2:02.13 (11.2 s) drawn words: TENSION / LEUCINE / ? (sensor) / mTORC1 OFF, then ON / PROTEIN BUILDING
  - NEW  1:50.92-2:02.13 (11.2 s) text: PINCKAERS 2021 · SENSOR: CELL STUDY, WOLFSON 2016
  - NEW  1:50.92-2:16.63 (25.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - NEW  1:53.43-2:02.13 (8.7 s) panel label: 1 · RAW MATERIAL FOR NEW PROTEIN
  - NEW  1:55.60-2:02.13 (6.5 s) panel label: 2 · LEUCINE IS ALSO A SIGNAL

## 18 (m6). [normal] 1:59.78-2:11.99 (119.78-131.99 s), shot `thigh`
Text: Exercise makes that response bigger: in six men given amino acids by drip, protein building rose about one hundred forty percent at rest, and about two hundred ninety percent after exercise.
Captions: Exercise makes | that response *bigger:* | in 6 men given | amino acids by drip, | protein building rose | about *140%* at rest, | and about *290%* | after exercise.
Phonemes: `ˈɛksɚsˌaɪz mˌeɪks ðæt ɹᵻspˈɑːns bˈɪɡɚ: ɪn sˈɪks mˈɛn ɡˈɪvən ɐmˈiːnoʊ ˈæsɪdz baɪ dɹˈɪp, pɹˈoʊtiːn bˈɪldɪŋ ɹˈoʊz ɐbˌaʊt wˈʌn hˈʌndɹɪd fˈɔːɹɾi pɚsˈɛnt æt ɹˈɛst, ænd ɐbˌaʊt tˈuː hˈʌndɹɪd nˈaɪnti pɚsˈɛnt ˈæftɚɹ ˈɛksɚsˌaɪz.`
Word times (start-end, s): Exercise 119.81-120.45 · makes 120.45-120.83 · that 120.83-121.09 · response 121.09-121.74 · bigger: 121.74-122.10 · in 122.25-122.44 · six 122.44-122.73 · men 122.73-122.97 · given 122.97-123.32 · amino 123.32-123.80 · acids 123.80-124.15 · by 124.15-124.41 · drip, 124.41-124.70 · protein 124.70-125.23 · building 125.23-125.65 · rose 125.65-125.94 · about 125.94-126.30 · one 126.30-126.54 · hundred 126.54-127.01 · forty 127.01-127.42 · percent 127.42-127.84 · at 127.84-127.95 · rest, 127.95-128.25 · and 128.25-128.47 · about 128.47-128.87 · two 128.87-129.11 · hundred 129.11-129.58 · ninety 129.58-130.00 · percent 130.00-130.42 · after 130.42-130.72 · exercise. 130.72-131.93
Cut-off check: last word "exercise." ends about 131.927 s, clip ends 131.991 s; tail level -45.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:50.92-2:02.13 (11.2 s) panel title (mtor drawing, tagged ILLUSTRATION): AMINO ACIDS: TWO JOBS
  - held 1:50.92-2:02.13 (11.2 s) drawn words: TENSION / LEUCINE / ? (sensor) / mTORC1 OFF, then ON / PROTEIN BUILDING
  - held 1:50.92-2:02.13 (11.2 s) text: PINCKAERS 2021 · SENSOR: CELL STUDY, WOLFSON 2016
  - held 1:50.92-2:16.63 (25.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - held 1:53.43-2:02.13 (8.7 s) panel label: 1 · RAW MATERIAL FOR NEW PROTEIN
  - held 1:55.60-2:02.13 (6.5 s) panel label: 2 · LEUCINE IS ALSO A SIGNAL
  - NEW  2:02.13-2:12.11 (10.0 s) panel title (bars drawing, tagged ILLUSTRATION): RISE IN PROTEIN BUILDING
  - NEW  2:02.13-2:11.96 (9.8 s) text: BIOLO 1997 · 6 UNTRAINED MEN · AMINO ACIDS BY DRIP
  - NEW  2:06.50-2:12.11 (5.6 s) bar: AMINO ACIDS AT REST: +141%
  - NEW  2:09.07-2:12.11 (3.0 s) bar: AMINO ACIDS AFTER EXERCISE: +291%

## 19 (m7). [normal] 2:12.11-2:16.66 (132.11-136.66 s), shot `thigh`
Text: Only with amino acids available does the balance tip from losing to gaining.
Captions: Only with amino acids available | does the balance tip | from *losing* to *gaining.*
Phonemes: `ˈoʊnli wɪð ɐmˈiːnoʊ ˈæsɪdz ɐvˈeɪləbəl dˈʌz ðə bˈæləns tˈɪp fɹʌm lˈuːzɪŋ tə ɡˈeɪnɪŋ.`
Word times (start-end, s): Only 132.14-132.49 · with 132.49-132.66 · amino 132.66-133.12 · acids 133.12-133.47 · available 133.47-134.05 · does 134.05-134.29 · the 134.29-134.44 · balance 134.44-134.84 · tip 134.84-135.08 · from 135.08-135.31 · losing 135.31-135.71 · to 135.71-135.89 · gaining. 135.89-136.29
Cut-off check: last word "gaining." ends about 136.292 s, clip ends 136.657 s; tail level -43.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 1:50.92-2:16.63 (25.7 s) chapter chip: THE MEAL · WHERE PROTEIN GOES
  - NEW  2:12.11-2:16.63 (4.5 s) panel title (balance drawing, tagged ILLUSTRATION): WITH AMINO ACIDS AVAILABLE
  - NEW  2:12.11-2:16.63 (4.5 s) drawn words: CONTRACTILE PROTEIN / FREE AMINO ACIDS / BREAKDOWN / BUILDING
  - NEW  2:12.24-2:16.63 (4.4 s) text: KUMAR 2009 (REVIEW)
  - NEW  2:13.41-2:16.63 (3.2 s) panel state line: THE BALANCE TIPS TO NET GAIN

## 20 (n1). [normal] 2:16.78-2:24.11 (136.78-144.11 s), shot `body`
Text: And the effect lasts: in fifteen young men, a muscle trained to failure still responded more strongly to protein a full day later.
Captions: And the effect *lasts:* | in 15 young men, | a muscle trained to failure | still responded | *more strongly* to protein | a full day later.
Phonemes: `ænd ðɪ ɪfˈɛkt lˈæsts: ɪn fˈɪftiːn jˈʌŋ mˈɛn, ɐ mˈʌsəl tɹˈeɪnd tə fˈeɪlɪɹ stˈɪl ɹᵻspˈɑːndᵻd mˈɔːɹ stɹˈɔŋli tə pɹˈoʊtiːn ɐ fˈʊl dˈeɪ lˈeɪɾɚ.`
Word times (start-end, s): And 136.81-136.99 · the 136.99-137.10 · effect 137.10-137.47 · lasts: 137.47-137.82 · in 137.82-138.00 · fifteen 138.00-138.49 · young 138.49-138.73 · men, 138.73-138.97 · a 138.97-139.20 · muscle 139.20-139.55 · trained 139.55-139.98 · to 139.98-140.16 · failure 140.16-140.57 · still 140.57-140.87 · responded 140.87-141.55 · more 141.55-141.86 · strongly 141.86-142.34 · to 142.34-142.52 · protein 142.52-143.05 · a 143.05-143.23 · full 143.23-143.47 · day 143.47-143.70 · later. 143.70-144.06
Cut-off check: last word "later." ends about 144.057 s, clip ends 144.110 s; tail level -45.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  2:16.90-2:24.08 (7.2 s) text: A FULL DAY LATER:
  - NEW  2:16.90-2:24.08 (7.2 s) text: STILL MORE RESPONSIVE / TO PROTEIN
  - NEW  2:16.90-2:24.08 (7.2 s) text: BURD 2011 · 15 YOUNG MEN · TRAINED TO FAILURE
  - NEW  2:16.90-2:24.08 (7.2 s) chapter chip: 24 HOURS LATER

## 21 (t1). [normal] 2:24.23-2:27.84 (144.23-147.84 s), shot `body`
Text: You have probably heard that muscles grow by repairing tiny tears.
Say (sent to the voice): You have probably heard that muscles grow by repairing tiny tares.
Captions: You have probably heard | that muscles grow | by repairing *tiny tears.*
Phonemes: `juː hæv pɹˈɑːbəbli hˈɜːd ðæt mˈʌsəlz ɡɹˈoʊ baɪ ɹᵻpˈɛɹɪŋ tˈaɪni tˈɛɹz.`
Word times (start-end, s): You 144.26-144.43 · have 144.43-144.68 · probably 144.68-145.25 · heard 145.25-145.53 · that 145.53-145.75 · muscles 145.75-146.19 · grow 146.19-146.47 · by 146.47-146.69 · repairing 146.69-147.15 · tiny 147.15-147.50 · tares. 147.50-147.78
Cut-off check: last word "tares." ends about 147.782 s, clip ends 147.837 s; tail level -41.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  2:24.35-2:27.81 (3.5 s) text: “MUSCLES GROW BY / REPAIRING TINY TEARS”
  - NEW  2:24.35-2:27.81 (3.5 s) chapter chip: MYTH CHECK · TINY TEARS

## 22 (t2). [normal] 2:27.96-2:33.19 (147.96-153.19 s), shot `thigh`
Text: Unfamiliar exercise can damage muscle, most of all when it is lengthened under load.
Captions: Unfamiliar exercise | can *damage* muscle, | most of all | when it is *lengthened* | under load.
Phonemes: `ʌnfəmˈɪlɪɹ ˈɛksɚsˌaɪz kæn dˈæmɪdʒ mˈʌsəl, mˈoʊst əv ˈɔːl wɛn ɪɾ ɪz lˈɛŋθənd ˌʌndɚ lˈoʊd.`
Word times (start-end, s): Unfamiliar 147.99-148.66 · exercise 148.66-149.33 · can 149.33-149.60 · damage 149.60-150.07 · muscle, 150.07-150.47 · most 150.54-150.96 · of 150.96-151.09 · all 151.09-151.33 · when 151.33-151.58 · it 151.58-151.70 · is 151.70-151.82 · lengthened 151.82-152.32 · under 152.32-152.62 · load. 152.62-153.14
Cut-off check: last word "load." ends about 153.141 s, clip ends 153.195 s; tail level -46.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  2:28.08-2:33.31 (5.2 s) panel title (sarcomere drawing, tagged ILLUSTRATION): AFTER UNFAMILIAR EXERCISE
  - NEW  2:28.08-2:33.31 (5.2 s) drawn words: Z-DISC / Z-DISCS SMEARED
  - NEW  2:28.08-2:33.16 (5.1 s) text: SCHOENFELD 2012 · DAMAS 2016: “Z-BAND STREAMING”
  - NEW  2:28.08-2:49.45 (21.4 s) chapter chip: MYTH CHECK · TINY TEARS

## 23 (t3). [normal] 2:33.31-2:43.43 (153.31-163.43 s), shot `thigh`
Text: But in ten young men followed for ten weeks, that damage was highest at the start and minimal by week ten, and protein building tracked growth only once it had eased.
Captions: But in 10 young men | followed for 10 weeks, | that damage was *highest* | at the start | and *minimal* by week 10, | and protein building | tracked growth | only once it had eased.
Phonemes: `bˌʌt ɪn tˈɛn jˈʌŋ mˈɛn fˈɑːloʊd fɔːɹ tˈɛn wˈiːks, ðæt dˈæmɪdʒ wʌz hˈaɪɪst æt ðə stˈɑːɹt ænd mˈɪnɪməl baɪ wˈiːk tˈɛn, ænd pɹˈoʊtiːn bˈɪldɪŋ tɹˈækt ɡɹˈoʊθ ˈoʊnli wˈʌns ɪt hæd ˈiːzd.`
Word times (start-end, s): But 153.35-153.59 · in 153.59-153.77 · ten 153.77-154.02 · young 154.02-154.26 · men 154.26-154.50 · followed 154.50-154.99 · for 154.99-155.24 · ten 155.24-155.48 · weeks, 155.48-155.86 · that 155.86-156.12 · damage 156.12-156.54 · was 156.54-156.72 · highest 156.72-157.15 · at 157.15-157.27 · the 157.27-157.40 · start 157.40-157.83 · and 157.83-158.02 · minimal 158.02-158.50 · by 158.50-158.75 · week 158.75-159.11 · ten, 159.11-159.39 · and 159.39-159.65 · protein 159.65-160.21 · building 160.21-160.63 · tracked 160.63-161.05 · growth 161.05-161.42 · only 161.42-161.78 · once 161.78-162.09 · it 162.09-162.21 · had 162.21-162.46 · eased. 162.46-162.79
Cut-off check: last word "eased." ends about 162.787 s, clip ends 163.427 s; tail level -50.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:28.08-2:49.45 (21.4 s) chapter chip: MYTH CHECK · TINY TEARS
  - NEW  2:33.31-2:43.55 (10.2 s) panel title (weeks drawing, tagged ILLUSTRATION): 10 WEEKS OF TRAINING
  - NEW  2:33.31-2:43.55 (10.2 s) table row name: MUSCLE DAMAGE
  - NEW  2:33.31-2:43.55 (10.2 s) table row name: BUILDING LINKED / TO GROWTH?
  - NEW  2:33.44-2:43.40 (10.0 s) text: DAMAS 2016 · 10 YOUNG MEN · THIGH BIOPSIES
  - NEW  2:35.90-2:43.55 (7.7 s) table column: WEEK 1: HIGHEST / NO
  - NEW  2:36.97-2:43.55 (6.6 s) table column: WEEK 3: LOWER / YES
  - NEW  2:38.05-2:43.55 (5.5 s) table column: WEEK 10: MINIMAL / YES

## 24 (t4). [normal] 2:43.55-2:49.48 (163.55-169.48 s), shot `thigh`
Text: Repair also involves satellite cells, which can fuse with muscle fibers and add new nuclei.
Say (sent to the voice): Repair also involves satellite cells, which can fuse with muscle fibers and add new nucleye.
Captions: Repair also involves | *satellite cells,* | which can fuse | with muscle fibers | and add *new nuclei.*
Phonemes: `ɹᵻpˈɛɹ ˈɔːlsoʊ ɪnvˈɑːlvz sˈæɾəlˌaɪt sˈɛlz, wˌɪtʃ kæn fjˈuːz wɪð mˈʌsəl fˈaɪbɚz ænd ˈæd nˈuː nˈuːklɪˌaɪ.`
Word times (start-end, s): Repair 163.57-163.94 · also 163.94-164.40 · involves 164.40-164.95 · satellite 164.95-165.58 · cells, 165.58-165.89 · which 165.89-166.21 · can 166.21-166.47 · fuse 166.47-166.83 · with 166.83-167.02 · muscle 167.02-167.39 · fibers 167.39-167.82 · and 167.82-168.00 · add 168.00-168.19 · new 168.19-168.43 · nucleye. 168.43-169.05
Cut-off check: last word "nucleye." ends about 169.046 s, clip ends 169.479 s; tail level -47.6 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:28.08-2:49.45 (21.4 s) chapter chip: MYTH CHECK · TINY TEARS
  - NEW  2:43.55-2:49.45 (5.9 s) panel title (fiber drawing, tagged ILLUSTRATION): SATELLITE CELLS ADD NUCLEI
  - NEW  2:43.67-2:49.45 (5.8 s) panel label: MUSCLE FIBER
  - NEW  2:43.67-2:49.45 (5.8 s) panel label: SATELLITE CELLS
  - NEW  2:43.67-2:49.45 (5.8 s) text: SNIJDERS 2015 · MURACH 2021 · NOT TO SCALE
  - NEW  2:45.37-2:49.45 (4.1 s) panel label: ONE FUSES WITH THE FIBER: / A NEW NUCLEUS

## 25 (t5). [normal] 2:49.60-2:56.52 (169.60-176.52 s), shot `body`
Text: So repair is real, but damage is probably not what drives growth, and whether it adds anything is still debated.
Captions: So repair is *real,* | but damage is *probably not* | what drives growth, | and whether it adds anything | is *still debated.*
Phonemes: `sˌoʊ ɹᵻpˈɛɹ ɪz ɹˈiːəl, bˌʌt dˈæmɪdʒ ɪz pɹˈɑːbəbli nˌɑːt wʌt dɹˈaɪvz ɡɹˈoʊθ, ænd wˈɛðɚɹ ɪɾ ˈædz ˈɛnɪθˌɪŋ ɪz stˈɪl dᵻbˈeɪɾᵻd.`
Word times (start-end, s): So 169.63-169.88 · repair 169.88-170.25 · is 170.25-170.38 · real, 170.38-170.75 · but 170.75-171.01 · damage 171.01-171.47 · is 171.47-171.59 · probably 171.59-172.23 · not 172.23-172.54 · what 172.54-172.81 · drives 172.81-173.26 · growth, 173.26-173.64 · and 173.64-173.85 · whether 173.85-174.16 · it 174.16-174.29 · adds 174.29-174.53 · anything 174.53-175.04 · is 175.04-175.17 · still 175.17-175.48 · debated. 175.48-176.05
Cut-off check: last word "debated." ends about 176.047 s, clip ends 176.522 s; tail level -47.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  2:49.72-2:56.49 (6.8 s) text: REPAIR: REAL
  - NEW  2:49.72-2:56.49 (6.8 s) text: WACKERHAGE 2019 · DAMAS 2018 (REVIEWS)
  - NEW  2:49.72-2:56.49 (6.8 s) chapter chip: MYTH CHECK · TINY TEARS
  - NEW  2:50.75-2:56.49 (5.7 s) text: DAMAGE AS THE DRIVER: / PROBABLY NOT
  - NEW  2:53.24-2:56.49 (3.2 s) text: DOES IT ADD ANYTHING? / STILL DEBATED

## 26 (p1). [question] 2:56.64-2:59.17 (176.64-179.17 s), shot `journey`
Text: How much protein can a muscle use from one meal?
Captions: How much protein | can a muscle use | from *one meal?*
Phonemes: `hˌaʊ mˈʌtʃ pɹˈoʊtiːn kæn ɐ mˈʌsəl jˈuːs fɹʌm wˈʌn mˈiːl?`
Word times (start-end, s): How 176.67-176.87 · much 176.87-177.13 · protein 177.13-177.57 · can 177.57-177.78 · a 177.78-177.93 · muscle 177.93-178.22 · use 178.22-178.47 · from 178.47-178.67 · one 178.67-178.86 · meal? 178.86-179.11
Cut-off check: last word "meal?" ends about 179.111 s, clip ends 179.167 s; tail level -49.6 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  2:56.77-2:59.77 (3.0 s) text: HOW MUCH PROTEIN CAN A MUSCLE / USE FROM ONE MEAL?
  - NEW  2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL

## 27 (p2). [normal] 2:59.92-3:10.00 (179.92-190.00 s), shot `journey`
Text: In two thousand nine, six young men drank up to forty grams of egg protein after leg exercise, and over four hours, muscle protein building topped out at twenty.
Captions: In 2009, | 6 young men drank | up to 40 grams | of egg protein | after leg exercise, | and over 4 hours, | muscle protein building | *topped out at 20.*
Phonemes: `ɪn tˈuː θˈaʊzənd nˈaɪn, sˈɪks jˈʌŋ mˈɛn dɹˈæŋk ˌʌp tə fˈɔːɹɾi ɡɹˈæmz ʌv ˈɛɡ pɹˈoʊtiːn ˈæftɚ lˈɛɡ ˈɛksɚsˌaɪz, ænd ˌoʊvɚ fˈɔːɹ ˈaʊɚz, mˈʌsəl pɹˈoʊtiːn bˈɪldɪŋ tˈɑːpt ˈaʊt æt twˈɛnti.`
Word times (start-end, s): In 179.95-180.14 · two 180.14-180.38 · thousand 180.38-180.86 · nine, 180.86-181.16 · six 181.16-181.47 · young 181.47-181.71 · men 181.71-181.95 · drank 181.95-182.31 · up 182.31-182.53 · to 182.53-182.71 · forty 182.71-183.14 · grams 183.14-183.50 · of 183.50-183.65 · egg 183.65-183.83 · protein 183.83-184.38 · after 184.38-184.69 · leg 184.69-184.93 · exercise, 184.93-185.53 · and 185.53-185.79 · over 185.79-186.09 · four 186.09-186.39 · hours, 186.39-186.70 · muscle 186.70-187.11 · protein 187.11-187.67 · building 187.67-188.10 · topped 188.10-188.46 · out 188.46-188.72 · at 188.72-188.90 · twenty. 188.90-189.32
Cut-off check: last word "twenty." ends about 189.320 s, clip ends 190.002 s; tail level -46.4 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:00.04-3:09.97 (9.9 s) panel title (weeks drawing, tagged ILLUSTRATION): EGG PROTEIN AFTER EXERCISE
  - NEW  3:00.04-3:09.97 (9.9 s) table row name: MUSCLE PROTEIN / BUILDING
  - NEW  3:00.04-3:09.97 (9.9 s) text: MOORE 2009 · 6 YOUNG MEN · MEASURED OVER 4 HOURS
  - NEW  3:02.35-3:09.97 (7.6 s) table column: 5-10 G: RISING
  - NEW  3:03.45-3:09.97 (6.5 s) table column: 20 G: MAX
  - NEW  3:04.55-3:09.97 (5.4 s) table column: 40 G: NO HIGHER

## 28 (p3). [normal] 3:10.12-3:15.88 (190.12-195.88 s), shot `journey`
Text: That became a famous ceiling: twenty to twenty-five grams, with anything more assumed to be burned.
Captions: That became | a famous *ceiling:* | *20 to 25 grams,* | with anything more | assumed to be *burned.*
Phonemes: `ðæt bɪkˌeɪm ɐ fˈeɪməs sˈiːlɪŋ: twˈɛnti tə twˈɛntifˈaɪv ɡɹˈæmz, wɪð ˈɛnɪθˌɪŋ mˈɔːɹ ɐsˈuːmd təbi bˈɜːnd.`
Word times (start-end, s): That 190.15-190.41 · became 190.41-190.82 · a 190.82-191.00 · famous 191.00-191.41 · ceiling: 191.41-191.85 · twenty 191.92-192.31 · to 192.31-192.48 · twenty-five 192.48-193.17 · grams, 193.17-193.50 · with 193.50-193.67 · anything 193.67-194.12 · more 194.12-194.40 · assumed 194.40-194.83 · to 194.83-195.00 · be 195.00-195.22 · burned. 195.22-195.82
Cut-off check: last word "burned." ends about 195.823 s, clip ends 195.882 s; tail level -53.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:10.25-3:15.85 (5.6 s) text: THE FAMOUS CEILING
  - NEW  3:10.25-3:15.85 (5.6 s) text: 20-25 G PER MEAL
  - NEW  3:10.25-3:15.85 (5.6 s) text: THE BELIEF, AS DESCRIBED BY SCHOENFELD & ARAGON 2018
  - NEW  3:12.61-3:15.85 (3.2 s) text: ANYTHING MORE: ASSUMED TO BE BURNED

## 29 (p4). [normal] 3:16.00-3:26.25 (196.00-206.25 s), shot `journey`
Text: In twenty twenty-three, thirty-six young men got no protein, twenty-five grams, or a hundred grams of milk protein after a full-body workout, and were tracked for twelve hours.
Captions: In 2023, | 36 young men got | no protein, 25 grams, | or 100 grams | of milk protein | after a full-body workout, | and were tracked | for 12 hours.
Phonemes: `ɪn twˈɛnti twˈɛntiθɹˈiː, θˈɜːɾisˈɪks jˈʌŋ mˈɛn ɡɑːt nˈoʊ pɹˈoʊtiːn, twˈɛntifˈaɪv ɡɹˈæmz, ɔːɹ ɐ hˈʌndɹɪd ɡɹˈæmz ʌv mˈɪlk pɹˈoʊtiːn ˈæftɚɹ ɐ fˈʊlbˈɑːdi wˈɜːkaʊt, ænd wɜː tɹˈækt fɔːɹ twˈɛlv ˈaʊɚz.`
Word times (start-end, s): In 196.03-196.20 · twenty 196.20-196.61 · twenty-three, 196.61-197.31 · thirty-six 197.31-197.96 · young 197.96-198.19 · men 198.19-198.43 · got 198.43-198.72 · no 198.72-198.98 · protein, 198.98-199.50 · twenty-five 199.50-200.28 · grams, 200.28-200.63 · or 200.63-200.80 · a 200.80-200.98 · hundred 200.98-201.45 · grams 201.45-201.80 · of 201.80-201.91 · milk 201.91-202.21 · protein 202.21-202.81 · after 202.81-203.12 · a 203.12-203.29 · full-body 203.29-203.88 · workout, 203.88-204.34 · and 204.53-204.72 · were 204.72-204.90 · tracked 204.90-205.29 · for 205.29-205.54 · twelve 205.54-205.89 · hours. 205.89-206.18
Cut-off check: last word "hours." ends about 206.178 s, clip ends 206.253 s; tail level -48.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:16.13-3:26.37 (10.2 s) panel title (glasses drawing, tagged ILLUSTRATION): 2023: THREE DRINKS, 12 HOURS
  - NEW  3:16.13-3:26.37 (10.2 s) panel note: MILK PROTEIN AFTER A FULL-BODY WORKOUT
  - NEW  3:16.13-3:26.22 (10.1 s) text: TROMMELEN 2023 · 36 YOUNG MEN · RANDOMIZED TRIAL
  - NEW  3:16.40-3:26.37 (10.0 s) glass label: 0 G
  - NEW  3:17.80-3:26.37 (8.6 s) glass label: 25 G
  - NEW  3:19.20-3:26.37 (7.2 s) glass label: 100 G

## 30 (p5). [normal] 3:26.37-3:34.25 (206.37-214.25 s), shot `journey`
Text: The hundred-gram drink took longer to digest, and muscle protein building stayed higher than with twenty-five grams for the whole twelve hours.
Captions: The 100-gram drink | took *longer to digest,* | and muscle protein building | stayed *higher* | than with 25 grams | for the whole 12 hours.
Phonemes: `ðə hˈʌndɹɪdɡɹˈæm dɹˈɪŋk tˈʊk lˈɔŋɡɚ tə daɪdʒˈɛst, ænd mˈʌsəl pɹˈoʊtiːn bˈɪldɪŋ stˈeɪd hˈaɪɚ ðɐn wɪð twˈɛntifˈaɪv ɡɹˈæmz fɚðə hˈoʊl twˈɛlv ˈaʊɚz.`
Word times (start-end, s): The 206.41-206.53 · hundred-gram 206.53-207.32 · drink 207.32-207.69 · took 207.69-207.94 · longer 207.94-208.30 · to 208.30-208.49 · digest, 208.49-209.10 · and 209.10-209.28 · muscle 209.28-209.68 · protein 209.68-210.23 · building 210.23-210.67 · stayed 210.67-211.04 · higher 211.04-211.34 · than 211.34-211.53 · with 211.53-211.71 · twenty-five 211.71-212.47 · grams 212.47-212.83 · for 212.83-213.08 · the 213.08-213.20 · whole 213.20-213.51 · twelve 213.51-213.88 · hours. 213.88-214.20
Cut-off check: last word "hours." ends about 214.202 s, clip ends 214.255 s; tail level -43.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:26.37-3:34.22 (7.9 s) panel title (bars drawing, tagged ILLUSTRATION): 100 G VS 25 G: PROTEIN BUILDING
  - NEW  3:26.50-3:34.22 (7.7 s) label on the 3D model: 100 G: STILL BEING / ABSORBED AT 12 H
  - NEW  3:26.50-3:34.22 (7.7 s) text: TROMMELEN 2023 · 100 G GROUP VS 25 G GROUP
  - NEW  3:29.48-3:34.22 (4.7 s) bar: HOURS 0-4: ~20% HIGHER
  - NEW  3:30.87-3:34.22 (3.4 s) bar: HOURS 4-12: ~40% HIGHER

## 31 (p6). [normal] 3:34.38-3:41.06 (214.38-221.06 s), shot `journey`
Text: But it was one session in healthy young men, and its authors say they do not know whether it carries over to other groups.
Captions: But it was *one session* | in healthy young men, | and its authors say | they *do not know* | whether it carries over | to other groups.
Phonemes: `bˌʌt ɪt wʌz wˈʌn sˈɛʃən ɪn hˈɛlθi jˈʌŋ mˈɛn, ænd ɪts ˈɔːθɚz sˈeɪ ðeɪ duːnˌɑːt nˈoʊ wˈɛðɚɹ ɪt kˈæɹiz ˌoʊvɚ tʊ ˈʌðɚ ɡɹˈuːps.`
Word times (start-end, s): But 214.40-214.65 · it 214.65-214.77 · was 214.77-214.95 · one 214.95-215.19 · session 215.19-215.56 · in 215.56-215.74 · healthy 215.74-216.11 · young 216.11-216.35 · men, 216.35-216.60 · and 216.60-216.81 · its 216.81-217.02 · authors 217.02-217.39 · say 217.39-217.63 · they 217.63-217.82 · do 217.82-218.06 · not 218.06-218.37 · know 218.37-218.61 · whether 218.61-218.91 · it 218.91-219.05 · carries 219.05-219.42 · over 219.42-219.72 · to 219.72-219.91 · other 219.91-220.15 · groups. 220.15-220.64
Cut-off check: last word "groups." ends about 220.642 s, clip ends 221.063 s; tail level -44.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:34.50-3:41.03 (6.5 s) text: ONE SESSION · HEALTHY YOUNG MEN
  - NEW  3:34.50-3:41.03 (6.5 s) text: “…DO NOT KNOW IF OUR OBSERVATIONS / CAN BE EXTRAPOLATED TO OTHER / POPULATIONS AND/OR CONDITIONS”
  - NEW  3:34.50-3:41.03 (6.5 s) text: THE AUTHORS' OWN WORDS · TROMMELEN 2023

## 32 (p7). [normal] 3:41.18-3:49.59 (221.18-229.59 s), shot `journey`
Text: One more surprise: most of the amino acids built into new muscle protein came not from the drink, but from the body's own recycled protein.
Captions: One more surprise: | most of the amino acids | built into new muscle protein | came *not from the drink,* | but from the body's own | *recycled protein.*
Phonemes: `wˈʌn mˈɔːɹ sɚpɹˈaɪz: mˈoʊst əv ðɪ ɐmˈiːnoʊ ˈæsɪdz bˈɪlt ˌɪntʊ nˈuː mˈʌsəl pɹˈoʊtiːn kˈeɪm nˌɑːt fɹʌmðə dɹˈɪŋk, bˌʌt fɹʌmðə bˈɑːdiz ˈoʊn ɹᵻsˈaɪkəld pɹˈoʊtiːn.`
Word times (start-end, s): One 221.22-221.46 · more 221.46-221.76 · surprise: 221.76-222.25 · most 222.25-222.67 · of 222.67-222.79 · the 222.79-222.91 · amino 222.91-223.40 · acids 223.40-223.76 · built 223.76-224.14 · into 224.14-224.46 · new 224.46-224.70 · muscle 224.70-225.09 · protein 225.09-225.64 · came 225.64-225.94 · not 225.94-226.26 · from 226.26-226.51 · the 226.51-226.63 · drink, 226.63-227.01 · but 227.01-227.30 · from 227.30-227.54 · the 227.54-227.66 · body's 227.66-228.09 · own 228.09-228.33 · recycled 228.33-228.98 · protein. 228.98-229.53
Cut-off check: last word "protein." ends about 229.530 s, clip ends 229.589 s; tail level -43.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 2:56.77-3:49.56 (52.8 s) chapter chip: THE DEBATE · PROTEIN PER MEAL
  - NEW  3:41.31-3:49.56 (8.3 s) panel title (bars drawing, tagged ILLUSTRATION): AMINO ACIDS BUILT INTO MUSCLE
  - NEW  3:41.31-3:49.56 (8.3 s) panel note: THE REST CAME FROM THE DRINK: 9% AND 27%
  - NEW  3:41.31-3:49.56 (8.3 s) text: TROMMELEN 2023 · OVER 12 HOURS AFTER EXERCISE
  - NEW  3:45.83-3:49.56 (3.7 s) bar: 25 G DRINK: FROM THE BODY'S OWN PROTEIN: 91%
  - NEW  3:46.53-3:49.56 (3.0 s) bar: 100 G DRINK: FROM THE BODY'S OWN PROTEIN: 73%

## 33 (o1). [normal] 3:49.71-3:58.43 (229.71-238.43 s), shot `body`
Text: Over months, pooled trials, including a twenty twenty-five analysis, found the timing of protein around training made no important difference to lean mass.
Captions: Over months, | pooled trials, | including a 2025 analysis, | found the *timing* of protein | around training | made *no important difference* | to lean mass.
Phonemes: `ˌoʊvɚ mˈʌnθs, pˈuːld tɹˈaɪəlz, ɪŋklˈuːdɪŋ ɐ twˈɛnti twˈɛntifˈaɪv ɐnˈæləsˌɪs, fˈaʊnd ðə tˈaɪmɪŋ ʌv pɹˈoʊtiːn ɚɹˈaʊnd tɹˈeɪnɪŋ mˌeɪd nˈoʊ ɪmpˈɔːɹtənt dˈɪfɹəns tə lˈiːn mˈæs.`
Word times (start-end, s): Over 229.74-230.02 · months, 230.02-230.36 · pooled 230.36-230.74 · trials, 230.74-231.20 · including 231.20-231.78 · a 231.78-231.95 · twenty 231.95-232.35 · twenty-five 232.35-233.04 · analysis, 233.04-233.61 · found 233.61-233.99 · the 233.99-234.11 · timing 234.11-234.53 · of 234.53-234.65 · protein 234.65-235.23 · around 235.23-235.63 · training 235.63-236.09 · made 236.09-236.37 · no 236.37-236.60 · important 236.60-237.24 · difference 237.24-237.70 · to 237.70-237.87 · lean 237.87-238.15 · mass. 238.15-238.38
Cut-off check: last word "mass." ends about 238.381 s, clip ends 238.434 s; tail level -42.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  3:49.83-3:58.40 (8.6 s) text: TIMING OF PROTEIN / AROUND TRAINING
  - NEW  3:49.83-3:58.40 (8.6 s) text: 2025: 5 STUDIES, EACH 4 WEEKS OR LONGER: / PROTEIN BEFORE VS AFTER TRAINING / 2013: 23 STUDIES, 525 PEOPLE: NO SIGNIFICANT EFFECT / ONCE TOTAL PROTEIN WAS ACCOUNTED FOR
  - NEW  3:49.83-3:58.40 (8.6 s) text: CASUSO 2025 · SCHOENFELD 2013 (META-ANALYSES)
  - NEW  3:49.83-4:32.91 (43.1 s) chapter chip: MONTHS LATER · WHAT ADDS UP
  - NEW  3:55.15-3:58.40 (3.2 s) text: NO IMPORTANT DIFFERENCE / TO LEAN MASS

## 34 (o2). [normal] 3:58.55-4:07.62 (238.55-247.62 s), shot `body`
Text: Across forty-nine trials with one thousand eight hundred sixty-three people, extra protein added about three hundred grams of lean mass on top of training.
Captions: Across 49 trials | with 1,863 people, | extra protein added | about *300 grams* | of lean mass | on top of training.
Phonemes: `əkɹˌɑːs fˈɔːɹtinˈaɪn tɹˈaɪəlz wɪð wˈʌn θˈaʊzənd ˈeɪt hˈʌndɹɪd sˈɪkstiθɹˈiː pˈiːpəl, ˈɛkstɹə pɹˈoʊtiːn ˈædᵻd ɐbˌaʊt θɹˈiː hˈʌndɹɪd ɡɹˈæmz ʌv lˈiːn mˈæs ˌɔn tˈɑːp ʌv tɹˈeɪnɪŋ.`
Word times (start-end, s): Across 238.59-239.00 · forty-nine 239.00-239.66 · trials 239.66-240.10 · with 240.10-240.27 · one 240.27-240.49 · thousand 240.49-240.93 · eight 240.93-241.16 · hundred 241.16-241.60 · sixty-three 241.60-242.26 · people, 242.26-242.70 · extra 242.79-243.23 · protein 243.23-243.81 · added 243.81-244.12 · about 244.12-244.51 · three 244.51-244.83 · hundred 244.83-245.33 · grams 245.33-245.71 · of 245.71-245.84 · lean 245.84-246.15 · mass 246.15-246.40 · on 246.40-246.59 · top 246.59-246.91 · of 246.91-247.04 · training. 247.04-247.56
Cut-off check: last word "training." ends about 247.562 s, clip ends 247.621 s; tail level -42.3 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 3:49.83-4:32.91 (43.1 s) chapter chip: MONTHS LATER · WHAT ADDS UP
  - NEW  3:58.68-4:07.59 (8.9 s) text: 49 TRIALS · 1,863 PEOPLE
  - NEW  3:58.68-4:07.59 (8.9 s) text: MORTON 2018 · TRIALS OF 6 WEEKS OR LONGER
  - NEW  4:02.80-4:07.59 (4.8 s) text: EXTRA PROTEIN, ON TOP OF TRAINING:
  - NEW  4:02.80-4:07.59 (4.8 s) text: ABOUT +300 G OF LEAN MASS
  - NEW  4:02.80-4:07.59 (4.8 s) text: FAT-FREE MASS +0.30 KG (95% CI 0.09 TO 0.52) / POOLED FROM 27 OF THE TRIALS

## 35 (o3). [normal] 4:07.74-4:14.03 (247.74-254.03 s), shot `body`
Text: That gain leveled off at a total of about one point six grams of protein per kilogram of body weight a day.
Captions: That gain *leveled off* | at a total of about | *1.6 grams* of protein | per kilogram of body weight | a day.
Phonemes: `ðæt ɡˈeɪn lˈɛvəld ˈɔf æɾə tˈoʊɾəl ʌv ɐbˌaʊt wˈʌn pˈɔɪnt sˈɪks ɡɹˈæmz ʌv pɹˈoʊtiːn pɜː kˈɪləɡɹˌæm ʌv bˈɑːdi wˈeɪt ɐ dˈeɪ.`
Word times (start-end, s): That 247.77-248.03 · gain 248.03-248.32 · leveled 248.32-248.72 · off 248.72-248.90 · at 248.90-249.02 · a 249.02-249.20 · total 249.20-249.60 · of 249.60-249.72 · about 249.72-250.06 · one 250.06-250.31 · point 250.31-250.66 · six 250.66-250.97 · grams 250.97-251.32 · of 251.32-251.44 · protein 251.44-252.01 · per 252.01-252.19 · kilogram 252.19-252.77 · of 252.77-252.88 · body 252.88-253.29 · weight 253.29-253.57 · a 253.57-253.75 · day. 253.75-253.98
Cut-off check: last word "day." ends about 253.981 s, clip ends 254.034 s; tail level -45.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 3:49.83-4:32.91 (43.1 s) chapter chip: MONTHS LATER · WHAT ADDS UP
  - NEW  4:07.87-4:14.00 (6.1 s) panel title (plateau drawing, tagged ILLUSTRATION): WHERE THE GAIN LEVELED OFF
  - NEW  4:07.87-4:14.00 (6.1 s) chart axes: LEAN MASS GAINED WITH TRAINING (y) / TOTAL PROTEIN PER DAY (G PER KG OF BODY WEIGHT) (x)
  - NEW  4:07.87-4:14.00 (6.1 s) text: MORTON 2018 · 42 STUDY GROUPS, 723 PEOPLE · NOT ADVICE
  - NEW  4:10.09-4:14.00 (3.9 s) chart text: ~1.6 (95% CI 1.03 TO 2.20) / NO FURTHER GAIN

## 36 (o4). [normal] 4:14.15-4:22.35 (254.15-262.35 s), shot `body`
Text: A twenty twenty-six review puts it this way: resistance exercise is the primary driver, with protein playing a minor supporting role.
Captions: A 2026 review | puts it this way: | resistance exercise | is the *primary driver,* | with protein playing | a *minor supporting role.*
Phonemes: `ɐ twˈɛnti twˈɛntisˈɪks ɹᵻvjˈuː pˌʊts ɪt ðɪs wˈeɪ: ɹᵻsˈɪstəns ˈɛksɚsˌaɪz ɪz ðə pɹˈaɪmɚɹi dɹˈaɪvɚ, wɪð pɹˈoʊtiːn plˈeɪɪŋ ɐ mˈaɪnɚ səpˈɔːɹɾɪŋ ɹˈoʊl.`
Word times (start-end, s): A 254.19-254.39 · twenty 254.39-254.79 · twenty-six 254.79-255.47 · review 255.47-255.87 · puts 255.87-256.18 · it 256.18-256.29 · this 256.29-256.52 · way: 256.52-256.78 · resistance 256.88-257.54 · exercise 257.54-258.18 · is 258.18-258.31 · the 258.31-258.44 · primary 258.44-259.05 · driver, 259.05-259.50 · with 259.50-259.69 · protein 259.69-260.30 · playing 260.30-260.75 · a 260.75-260.94 · minor 260.94-261.33 · supporting 261.33-261.97 · role. 261.97-262.29
Cut-off check: last word "role." ends about 262.293 s, clip ends 262.346 s; tail level -44.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 3:49.83-4:32.91 (43.1 s) chapter chip: MONTHS LATER · WHAT ADDS UP
  - NEW  4:14.28-4:22.32 (8.0 s) text: “RESISTANCE EXERCISE IS THE / PRIMARY DRIVER, WITH PROTEIN / PLAYING A MINOR SUPPORTING ROLE”
  - NEW  4:14.28-4:22.32 (8.0 s) text: GREYVENSTEIN ET AL. · PHYSIOLOGY 2026 (REVIEW)

## 37 (o5). [normal] 4:22.47-4:32.94 (262.47-272.94 s), shot `body`
Text: And people differ: after the same twelve weeks of arm training, the biceps of five hundred eighty-five people changed in size by anything from minus two to plus fifty-nine percent.
Captions: And people *differ:* | after the same 12 weeks | of arm training, | the biceps of 585 people | changed in size | by anything from | *minus 2* | to *plus 59 percent.*
Phonemes: `ænd pˈiːpəl dˈɪfɚ: ˈæftɚ ðə sˈeɪm twˈɛlv wˈiːks ʌv ˈɑːɹm tɹˈeɪnɪŋ, ðə bˈaɪsɛps ʌv fˈaɪv hˈʌndɹɪd ˈeɪɾifˈaɪv pˈiːpəl tʃˈeɪndʒd ɪn sˈaɪz baɪ ˈɛnɪθˌɪŋ fɹʌm mˈaɪnəs tˈuː tə plˈʌs fˈɪftinˈaɪn pɚsˈɛnt.`
Word times (start-end, s): And 262.50-262.68 · people 262.68-263.09 · differ: 263.09-263.39 · after 263.39-263.72 · the 263.72-263.83 · same 263.83-264.13 · twelve 264.13-264.49 · weeks 264.49-264.85 · of 264.85-264.97 · arm 264.97-265.27 · training, 265.27-265.75 · the 265.75-265.88 · biceps 265.88-266.38 · of 266.38-266.50 · five 266.50-266.80 · hundred 266.80-267.27 · eighty-five 267.27-267.87 · people 267.87-268.36 · changed 268.36-268.92 · in 268.92-269.10 · size 269.10-269.40 · by 269.40-269.69 · anything 269.69-270.23 · from 270.23-270.47 · minus 270.47-270.89 · two 270.89-271.15 · to 271.15-271.33 · plus 271.33-271.63 · fifty-nine 271.63-272.37 · percent. 272.37-272.79
Cut-off check: last word "percent." ends about 272.791 s, clip ends 272.941 s; tail level -42.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 3:49.83-4:32.91 (43.1 s) chapter chip: MONTHS LATER · WHAT ADDS UP
  - NEW  4:22.59-4:32.91 (10.3 s) panel title (range drawing, tagged ILLUSTRATION): SAME PROGRAM, DIFFERENT GAINS
  - NEW  4:22.59-4:32.91 (10.3 s) panel note: 585 PEOPLE · THE SAME ARM TRAINING PROGRAM
  - NEW  4:22.59-4:32.91 (10.3 s) chart heading: CHANGE IN BICEPS SIZE AFTER 12 WEEKS
  - NEW  4:22.59-4:32.91 (10.3 s) text: HUBAL 2005 · 585 PEOPLE · BICEPS MEASURED BY MRI
  - NEW  4:24.27-4:32.91 (8.6 s) chart text: -2% to +59% (axis mark 0%)

## 38 (u1). [question] 4:33.06-4:34.13 (273.06-274.13 s), shot `thigh`
Text: What is still unknown?
Captions: What is still *unknown?*
Phonemes: `wˌʌt ɪz stˈɪl ʌnnˈoʊn?`
Word times (start-end, s): What 273.09-273.30 · is 273.30-273.41 · still 273.41-273.68 · unknown? 273.68-274.07
Cut-off check: last word "unknown?" ends about 274.069 s, clip ends 274.127 s; tail level -48.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  4:33.19-4:46.82 (13.6 s) text: STILL UNKNOWN
  - NEW  4:33.19-4:46.82 (13.6 s) chapter chip: WHAT WE STILL DON'T KNOW

## 39 (u3). [normal] 4:34.35-4:39.70 (274.35-279.70 s), shot `thigh`
Text: Early spikes in protein building have not predicted how much muscle people eventually gain.
Captions: *Early spikes* | in protein building | have *not predicted* | how much muscle | people eventually gain.
Phonemes: `ˈɜːli spˈaɪks ɪn pɹˈoʊtiːn bˈɪldɪŋ hɐvnˌɑːt pɹɪdˈɪktᵻd hˌaʊ mˈʌtʃ mˈʌsəl pˈiːpəl ᵻvˈɛntʃuːəli ɡˈeɪn.`
Word times (start-end, s): Early 274.38-274.66 · spikes 274.66-275.10 · in 275.10-275.27 · protein 275.27-275.79 · building 275.79-276.19 · have 276.19-276.41 · not 276.41-276.75 · predicted 276.75-277.32 · how 277.32-277.55 · much 277.55-277.83 · muscle 277.83-278.20 · people 278.20-278.65 · eventually 278.65-279.33 · gain. 279.33-279.62
Cut-off check: last word "gain." ends about 279.616 s, clip ends 279.697 s; tail level -49.0 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 4:33.19-4:46.82 (13.6 s) text: STILL UNKNOWN
  - held 4:33.19-4:46.82 (13.6 s) chapter chip: WHAT WE STILL DON'T KNOW
  - NEW  4:34.47-4:39.67 (5.2 s) text: EARLY SPIKES IN PROTEIN BUILDING / DID NOT PREDICT LATER GROWTH
  - NEW  4:34.47-4:39.67 (5.2 s) text: DAMAS 2015 · DAMAS 2018 (REVIEWS)

## 40 (u4). [normal] 4:39.82-4:46.85 (279.82-286.85 s), shot `thigh`
Text: And a twenty eighteen review of this field put it bluntly: we are far from understanding exactly how muscle growth develops.
Captions: And a 2018 review | of this field | put it bluntly: | we are *far from understanding* | exactly how | muscle growth develops.
Phonemes: `ænd ɐ twˈɛnti ˈeɪtiːn ɹᵻvjˈuː ʌv ðɪs fˈiːld pˌʊt ɪt blˈʌntli: wiː ɑːɹ fˈɑːɹ fɹʌm ˌʌndɚstˈændɪŋ ɛɡzˈæktli hˌaʊ mˈʌsəl ɡɹˈoʊθ dɪvˈɛləps.`
Word times (start-end, s): And 279.85-280.02 · a 280.02-280.21 · twenty 280.21-280.62 · eighteen 280.62-281.02 · review 281.02-281.43 · of 281.43-281.55 · this 281.55-281.78 · field 281.78-282.15 · put 282.15-282.40 · it 282.40-282.51 · bluntly: 282.51-283.10 · we 283.10-283.27 · are 283.27-283.45 · far 283.45-283.74 · from 283.74-283.97 · understanding 283.97-284.73 · exactly 284.73-285.27 · how 285.27-285.50 · muscle 285.50-285.85 · growth 285.85-286.19 · develops. 286.19-286.77
Cut-off check: last word "develops." ends about 286.772 s, clip ends 286.851 s; tail level -49.5 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - held 4:33.19-4:46.82 (13.6 s) text: STILL UNKNOWN
  - held 4:33.19-4:46.82 (13.6 s) chapter chip: WHAT WE STILL DON'T KNOW
  - NEW  4:39.94-4:46.82 (6.9 s) text: “WE ARE FAR FROM UNDERSTANDING / EXACTLY HOW MUSCLE HYPERTROPHY / DEVELOPS”
  - NEW  4:39.94-4:46.82 (6.9 s) text: HYPERTROPHY = MUSCLE GROWTH · 2026 REVIEW: PRECISE / MECHANISMS “REMAIN INCOMPLETELY UNDERSTOOD”
  - NEW  4:39.94-4:46.82 (6.9 s) text: DAMAS ET AL. 2018 · GREYVENSTEIN ET AL. 2026 (REVIEWS)

## 41 (u5). [normal] 4:46.97-4:54.41 (286.97-294.41 s), shot `body`
Text: So the workout is the signal, the building runs for a day or two, and protein from your plate adds raw material and helps tip the balance.
Captions: So the workout | is *the signal,* | the building runs | for *a day or two,* | and protein from your plate | adds *raw material* | and helps tip the balance.
Phonemes: `sˌoʊ ðə wˈɜːkaʊt ɪz ðə sˈɪɡnəl, ðə bˈɪldɪŋ ɹˈʌnz fɚɹə dˈeɪ ɔːɹ tˈuː, ænd pɹˈoʊtiːn fɹʌm jʊɹ plˈeɪt ˈædz ɹˈɔː mətˈɪɹiəl ænd hˈɛlps tˈɪp ðə bˈæləns.`
Word times (start-end, s): So 287.00-287.24 · the 287.24-287.35 · workout 287.35-287.83 · is 287.83-287.95 · the 287.95-288.07 · signal, 288.07-288.48 · the 288.48-288.60 · building 288.60-289.02 · runs 289.02-289.32 · for 289.32-289.56 · a 289.56-289.74 · day 289.74-289.97 · or 289.97-290.16 · two, 290.16-290.39 · and 290.39-290.57 · protein 290.57-291.13 · from 291.13-291.37 · your 291.37-291.55 · plate 291.55-291.91 · adds 291.91-292.14 · raw 292.14-292.38 · material 292.38-292.93 · and 292.93-293.11 · helps 293.11-293.49 · tip 293.49-293.76 · the 293.76-293.88 · balance. 293.88-294.32
Cut-off check: last word "balance." ends about 294.320 s, clip ends 294.408 s; tail level -46.8 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  4:47.10-4:54.38 (7.3 s) text: THE WORKOUT: THE SIGNAL
  - NEW  4:48.49-4:54.38 (5.9 s) text: THE BUILDING: A DAY OR TWO
  - NEW  4:50.40-4:54.38 (4.0 s) text: FOOD PROTEIN: RAW MATERIAL

## 42 (u6). [question] 4:54.53-4:57.93 (294.53-297.93 s), shot `body`
Text: Which had you heard before: tiny tears, or the protein limit?
Say (sent to the voice): Which had you heard before: tiny tares, or the protein limit?
Captions: (none: this line is spoken only; the end card shows it as text)
Phonemes: `wˌɪtʃ hæd juː hˈɜːd bᵻfˈɔːɹ: tˈaɪni tˈɛɹz, ɔːɹ ðə pɹˈoʊtiːn lˈɪmɪt?`
Word times (start-end, s): Which 294.56-294.83 · had 294.83-295.05 · you 295.05-295.22 · heard 295.22-295.49 · before: 295.49-295.89 · tiny 295.89-296.22 · tares, 296.22-296.50 · or 296.50-296.67 · the 296.67-296.78 · protein 296.78-297.28 · limit? 297.28-297.69
Cut-off check: last word "limit?" ends about 297.685 s, clip ends 297.933 s; tail level -45.0 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  4:54.65-4:58.00 (3.4 s) end card: WHICH HAD YOU HEARD BEFORE? / TINY TEARS OR THE PROTEIN LIMIT

## 43 (u7). [normal] 4:58.15-5:01.62 (298.15-301.62 s), shot `body`
Text: Tell us in the comments, and subscribe to BodyScope for more.
Captions: (none: this line is spoken only; the end card shows it as text)
Phonemes: `tˈɛl ˌʌs ɪnðə kˈɑːmɛnts, ænd səbskɹˈaɪb tə bˈɑːdi skˈoʊp fɔːɹ mˈɔːɹ.`
Word times (start-end, s): Tell 298.18-298.40 · us 298.40-298.56 · in 298.56-298.73 · the 298.73-298.84 · comments, 298.84-299.33 · and 299.33-299.50 · subscribe 299.50-300.04 · to 300.04-300.21 · BodyScope 300.21-300.86 · for 300.86-301.08 · more. 301.08-301.56
Cut-off check: last word "more." ends about 301.556 s, clip ends 301.616 s; tail level -44.6 dB under the clip's loudest 50 ms; captions match the spoken words: True.
On screen during this sentence (besides the captions and the BODYSCOPE watermark):
  - NEW  4:58.28-5:03.07 (4.8 s) end card: TELL US IN THE COMMENTS / SUBSCRIBE TO BODYSCOPE
  - NEW  4:58.28-5:03.07 (4.8 s) end card credit: 3D models: Z-Anatomy (CC BY-SA 4.0), based on BodyParts3D

## Voice respellings (spec.json `voice_lex`)
- "tears" -> tares. Captions and copy keep the normal spelling.
- "mTOR" -> em-tor. Captions and copy keep the normal spelling.
- "ribosomes" -> rybosomes. Captions and copy keep the normal spelling.
- "nuclei" -> nucleye. Captions and copy keep the normal spelling.

## Numbers in captions (spec.json `cap_map`: how a caption number is matched to the spoken words)
8 = "eight", 6 = "six", 3 = "three", 5 = "five", 15 = "fifteen", 36 = "thirty-six", 40 = "forty", 20 = "twenty", 25 = "twenty-five", 49 = "forty-nine", 59 = "fifty-nine", 300 = "three hundred", 585 = "five hundred eighty-five", 1,863 = "one thousand eight hundred sixty-three", 1.5% = "one and a half percent", 112% = "one hundred twelve percent", 65% = "sixty-five percent", 34% = "thirty-four percent", 45% = "forty-five percent", 11% = "eleven percent", 140% = "one hundred forty percent", 290% = "two hundred ninety percent", 1.6 = "one point six", 20-gram = "twenty-gram", 100-gram = "hundred-gram", 2009 = "two thousand nine", 2023 = "twenty twenty-three", 2026 = "twenty twenty-six", 2018 = "twenty eighteen"
