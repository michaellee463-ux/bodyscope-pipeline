# Script with timings and phonemes - BodyScope Short, 2026-12-19 (pecs + bench press)

Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (fetched by `pipeline/setup.sh`).
15 sentences, 197 spoken words. Narration ends at 70.037 s; the video is 71.637 s (1.60 s of music tail after the last word).
Sentence start/end times are exact (they are where `pipeline/voice.py` placed each clip: `build/timings.json`).
Word times are ESTIMATES from `pipeline/align.py` (Kokoro returns no word timings: voiced regions are found from
the audio energy, the voice's own comma pauses are fixed points, and between them each word gets a share in
proportion to its phoneme count; inside a long clause they can be up to about 0.3 s late). The full table is
`word_times.tsv` next to this file (copied from the gitignored `build/`), and `phonemes.txt` is the raw phoneme dump.
Caption chunk starts are MEASURED (`caption_times.json`, made by `pipeline/caption_asr.py`: a speech recogniser
transcribes the audio before and after every chunk boundary and the boundary is moved until both sides are whole).
"say" is shown only where the text sent to the voice differs from the caption spelling.

| # | kind | shot | start s | end s | length s | words | pause after s |
|---|---|---|---|---|---|---|---|
| 0 | hook | chest | 0.000 | 3.437 | 3.44 | 13 | 0.25 |
| 1 | normal | chest | 3.687 | 5.134 | 1.45 | 6 | 0.12 |
| 2 | normal | pec | 5.254 | 11.867 | 6.61 | 19 | 0.12 |
| 3 | normal | pec | 11.987 | 13.774 | 1.79 | 7 | 0.30 |
| 4 | normal | bench | 14.074 | 17.169 | 3.10 | 11 | 0.12 |
| 5 | reveal | bench | 17.289 | 25.435 | 8.15 | 20 | 0.28 |
| 6 | normal | micro | 25.715 | 31.787 | 6.07 | 15 | 0.12 |
| 7 | normal | micro | 31.907 | 34.799 | 2.89 | 9 | 0.12 |
| 8 | normal | micro | 34.919 | 42.029 | 7.11 | 17 | 0.12 |
| 9 | normal | micro | 42.149 | 45.281 | 3.13 | 11 | 0.45 |
| 10 | normal | weeks | 45.731 | 53.209 | 7.48 | 23 | 0.12 |
| 11 | normal | weeks | 53.329 | 57.067 | 3.74 | 11 | 0.12 |
| 12 | reveal | end | 57.187 | 60.995 | 3.81 | 13 | 0.28 |
| 13 | normal | end | 61.275 | 68.344 | 7.07 | 18 | 0.12 |
| 14 | normal | end | 68.464 | 70.037 | 1.57 | 4 | 0.00 |

## 0. [hook] 0.00-3.44 s
Text: You've been told bench press tears your pecs so they grow back bigger.
Say (sent to the voice): You've been told bench press tares your pecs so they grow back bigger.
Captions: You've been told | bench press *tears* | your pecs | so they grow | back *bigger.*
Caption chunks appear at (s): You've been told 0.00 · bench press tears 0.63 · your pecs 1.37 · so they grow 1.94 · back bigger. 2.39
Phonemes: `juːv bˌɪn tˈoʊld bˈɛntʃ pɹˈɛs tˈɛɹz jʊɹ pˈɛks sˌoʊ ðeɪ ɡɹˈoʊ bˈæk bˈɪɡɚ.`
Word times (start-end, s): You've 0.03-0.23 · been 0.23-0.44 · told 0.44-0.76 · bench 0.76-1.07 · press 1.07-1.32 · tares 1.32-1.58 · your 1.58-1.73 · pecs 1.73-1.99 · so 1.99-2.19 · they 2.19-2.35 · grow 2.35-2.60 · back 2.60-2.88 · bigger. 2.88-3.38
Cut-off check: last word "bigger." ends about 3.381 s, clip ends 3.437 s; tail level -43.3 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 1. [normal] 3.69-5.13 s
Text: Only half of that holds up.
Captions: Only *half* | of that | holds up.
Caption chunks appear at (s): Only half 3.69 · of that 4.07 · holds up. 4.42
Phonemes: `ˈoʊnli hˈæf ʌv ðæt hˈoʊldz ˈʌp.`
Word times (start-end, s): Only 3.71-4.03 · half 4.03-4.24 · of 4.24-4.34 · that 4.34-4.55 · holds 4.55-4.92 · up. 4.92-5.08
Cut-off check: last word "up." ends about 5.079 s, clip ends 5.134 s; tail level -42.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 2. [normal] 5.25-11.87 s
Text: Each pec has a clavicular head from your collarbone and a sternocostal head from your breastbone and rib cartilage.
Captions: Each pec has | a *clavicular head* | from your collarbone | and a *sternocostal head* | from your breastbone | and rib cartilage.
Caption chunks appear at (s): Each pec has 5.25 · a clavicular head 5.86 · from your collarbone 7.00 · and a sternocostal head 8.01 · from your breastbone 9.29 · and rib cartilage. 10.28
Phonemes: `ˈiːtʃ pˈɛk hɐz ɐ klævˈɪkjʊlɚ hˈɛd fɹʌm jʊɹ kˈɑːlɚbˌoʊn ænd ɐ stˈɜːnəkˌɔstəl hˈɛd fɹʌm jʊɹ bɹˈɛstboʊn ænd ɹˈɪb kˈɑːɹɾɪlɪdʒ.`
Word times (start-end, s): Each 5.29-5.57 · pec 5.57-5.80 · has 5.80-6.03 · a 6.03-6.20 · clavicular 6.20-6.82 · head 6.82-7.05 · from 7.05-7.27 · your 7.27-7.44 · collarbone 7.44-8.06 · and 8.06-8.23 · a 8.23-8.40 · sternocostal 8.40-9.20 · head 9.20-9.42 · from 9.42-9.65 · your 9.65-9.82 · breastbone 9.82-10.41 · and 10.41-10.58 · rib 10.58-10.81 · cartilage. 10.81-11.44
Cut-off check: last word "cartilage." ends about 11.435 s, clip ends 11.867 s; tail level -46.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 3. [normal] 11.99-13.77 s
Text: Both attach to your upper arm bone.
Captions: Both attach | to your | *upper arm bone.*
Caption chunks appear at (s): Both attach 11.99 · to your 12.47 · upper arm bone. 12.79
Phonemes: `bˈoʊθ ɐtˈætʃ tə jʊɹ ˌʌpɚɹ ˈɑːɹm bˈoʊn.`
Word times (start-end, s): Both 12.02-12.28 · attach 12.28-12.60 · to 12.60-12.76 · your 12.76-12.92 · upper 12.92-13.13 · arm 13.13-13.39 · bone. 13.39-13.71
Cut-off check: last word "bone." ends about 13.715 s, clip ends 13.774 s; tail level -44.4 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 4. [normal] 14.07-17.17 s
Text: As you lower the bar, those fibers lengthen while still pulling.
Captions: As you *lower* | the bar, | those fibers | *lengthen* | while still pulling.
Caption chunks appear at (s): As you lower 14.07 · the bar, 14.54 · those fibers 15.01 · lengthen 15.70 · while still pulling. 16.10
Phonemes: `æz juː lˈoʊɚ ðə bˈɑːɹ, ðoʊz fˈaɪbɚz lˈɛŋθən wˌaɪl stˈɪl pˈʊlɪŋ.`
Word times (start-end, s): As 14.10-14.21 · you 14.21-14.38 · lower 14.38-14.67 · the 14.67-14.78 · bar, 14.78-15.06 · those 15.06-15.36 · fibers 15.36-15.75 · lengthen 15.75-16.15 · while 16.15-16.43 · still 16.43-16.74 · pulling. 16.74-17.08
Cut-off check: last word "pulling." ends about 17.082 s, clip ends 17.169 s; tail level -46.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 5. [reveal] 17.29-25.43 s
Text: In untrained men doing arm curls, about eighty percent of sampled fibers showed disruption after lowering, a third after lifting.
Captions: In untrained men | doing arm curls, | about *80%* | of sampled fibers | showed disruption | after *lowering,* | a third | after lifting.
Caption chunks appear at (s): In untrained men 17.29 · doing arm curls, 18.37 · about 80% 19.37 · of sampled fibers 20.36 · showed disruption 21.60 · after lowering, 22.48 · a third 23.50 · after lifting. 24.05
Phonemes: `ɪn ʌntɹˈeɪnd mˈɛn dˌuːɪŋ ˈɑːɹm kˈɜːlz, ɐbˌaʊt ˈeɪɾi pɚsˈɛnt ʌv sˈæmpəld fˈaɪbɚz ʃˈoʊd dɪsɹˈʌpʃən ˈæftɚ lˈoʊɚɹɪŋ, ɐ θˈɜːd ˈæftɚ lˈɪftɪŋ.`
Word times (start-end, s): In 17.32-17.51 · untrained 17.51-18.08 · men 18.08-18.34 · doing 18.34-18.72 · arm 18.72-19.04 · curls, 19.04-19.42 · about 19.42-19.80 · eighty 19.80-20.12 · percent 20.12-20.57 · of 20.57-20.70 · sampled 20.70-21.21 · fibers 21.21-21.65 · showed 21.65-21.97 · disruption 21.97-22.61 · after 22.61-22.93 · lowering, 22.93-23.49 · a 23.55-23.76 · third 23.76-24.10 · after 24.10-24.44 · lifting. 24.44-24.93
Cut-off check: last word "lifting." ends about 24.926 s, clip ends 25.435 s; tail level -45.2 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 6. [normal] 25.71-31.79 s
Text: Under an electron microscope, you see smeared Z-discs, the anchors of each tiny contracting unit.
Captions: Under an | electron microscope, | you see | *smeared Z-discs,* | the anchors | of each tiny | contracting unit.
Caption chunks appear at (s): Under an 25.71 · electron microscope, 26.15 · you see 27.35 · smeared Z-discs, 27.93 · the anchors 28.94 · of each tiny 29.41 · contracting unit. 30.27
Phonemes: `ˌʌndɚɹ ɐn ᵻlˈɛktɹɑːn mˈaɪkɹəskˌoʊp, juː sˈiː smˈɪɹd zˈiːdˈɪsks, ðɪ ˈæŋkɚz ʌv ˈiːtʃ tˈaɪni kəntɹˈæktɪŋ jˈuːnɪt.`
Word times (start-end, s): Under 25.74-26.04 · an 26.04-26.16 · electron 26.16-26.78 · microscope, 26.78-27.56 · you 27.56-27.74 · see 27.74-27.98 · smeared 27.98-28.34 · Z-discs, 28.34-28.99 · the 28.99-29.11 · anchors 29.11-29.46 · of 29.46-29.58 · each 29.58-29.89 · tiny 29.89-30.25 · contracting 30.25-30.91 · unit. 30.91-31.43
Cut-off check: last word "unit." ends about 31.427 s, clip ends 31.787 s; tail level -45.4 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 7. [normal] 31.91-34.80 s
Text: In rats, the fiber's membrane breaks in places too.
Captions: *In rats,* | the fiber's membrane | *breaks* | in places too.
Caption chunks appear at (s): In rats, 31.91 · the fiber's membrane 32.31 · breaks 33.30 · in places too. 33.59
Phonemes: `ɪn ɹˈæts, ðə fˈaɪbɚz mˈɛmbɹeɪn bɹˈeɪks ɪn plˈeɪsᵻz tˈuː.`
Word times (start-end, s): In 31.93-32.09 · rats, 32.09-32.37 · the 32.37-32.48 · fiber's 32.48-32.86 · membrane 32.86-33.34 · breaks 33.34-33.72 · in 33.72-33.88 · places 33.88-34.33 · too. 34.33-34.55
Cut-off check: last word "too." ends about 34.547 s, clip ends 34.799 s; tail level -43.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 8. [normal] 34.92-42.03 s
Text: Inflammation follows, now seen as part of repair, and stem cells called satellite cells multiply within days.
Captions: *Inflammation* follows, | now seen as | part of *repair,* | and stem cells | called | *satellite cells* | multiply | within days.
Caption chunks appear at (s): Inflammation follows, 34.92 · now seen as 36.18 · part of repair, 36.89 · and stem cells 37.82 · called 38.66 · satellite cells 39.08 · multiply 40.08 · within days. 40.72
Phonemes: `ɪnflæmˈeɪʃən fˈɑːloʊz, nˈaʊ sˈiːn æz pˈɑːɹt ʌv ɹᵻpˈɛɹ, ænd stˈɛm sˈɛlz kˈɔːld sˈæɾəlˌaɪt sˈɛlz mˌʌltɪplˈaɪ wɪðˌɪn dˈeɪz.`
Word times (start-end, s): Inflammation 34.95-35.72 · follows, 35.72-36.23 · now 36.23-36.49 · seen 36.49-36.81 · as 36.81-36.94 · part 36.94-37.35 · of 37.35-37.48 · repair, 37.48-37.87 · and 37.87-38.06 · stem 38.06-38.39 · cells 38.39-38.71 · called 38.71-39.13 · satellite 39.13-39.80 · cells 39.80-40.13 · multiply 40.13-40.85 · within 40.85-41.24 · days. 41.24-41.59
Cut-off check: last word "days." ends about 41.591 s, clip ends 42.029 s; tail level -49.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 9. [normal] 42.15-45.28 s
Text: The muscle also builds protein faster for a day or two.
Captions: The muscle | also builds | *protein* faster | for a day or two.
Caption chunks appear at (s): The muscle 42.15 · also builds 42.54 · protein faster 43.22 · for a day or two. 44.01
Phonemes: `ðə mˈʌsəl ˈɔːlsoʊ bˈɪldz pɹˈoʊtiːn fˈæstɚ fɚɹə dˈeɪ ɔːɹ tˈuː.`
Word times (start-end, s): The 42.18-42.28 · muscle 42.28-42.59 · also 42.59-42.96 · builds 42.96-43.27 · protein 43.27-43.75 · faster 43.75-44.06 · for 44.06-44.27 · a 44.27-44.43 · day 44.43-44.64 · or 44.64-44.80 · two. 44.80-45.01
Cut-off check: last word "two." ends about 45.013 s, clip ends 45.281 s; tail level -43.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 10. [normal] 45.73-53.21 s
Text: But in a ten-week study of ten men's thigh muscles, damage was highest in week one, when protein building did not track growth.
Captions: But in a | ten-week study | of ten men's | thigh muscles, | damage was *highest* | in week one, | when protein building | did *not* | track growth.
Caption chunks appear at (s): But in a 45.73 · ten-week study 46.32 · of ten men's 46.90 · thigh muscles, 47.77 · damage was highest 48.68 · in week one, 49.64 · when protein building 50.46 · did not 51.79 · track growth. 52.37
Phonemes: `bˌʌt ɪn ɐ tˈɛnwˈiːk stˈʌdi ʌv tˈɛn mˈɛnz θˈaɪ mˈʌsəlz, dˈæmɪdʒ wʌz hˈaɪɪst ɪn wˈiːk wˌʌn, wˌɛn pɹˈoʊtiːn bˈɪldɪŋ dɪdnˌɑːt tɹˈæk ɡɹˈoʊθ.`
Word times (start-end, s): But 45.76-46.00 · in 46.00-46.19 · a 46.19-46.37 · ten-week 46.37-46.91 · study 46.91-47.27 · of 47.27-47.39 · ten 47.39-47.63 · men's 47.63-47.98 · thigh 47.98-48.22 · muscles, 48.22-48.64 · damage 48.73-49.16 · was 49.16-49.34 · highest 49.34-49.77 · in 49.77-49.95 · week 49.95-50.26 · one, 50.26-50.51 · when 50.51-50.75 · protein 50.75-51.41 · building 51.41-51.84 · did 51.84-52.09 · not 52.09-52.42 · track 52.42-52.78 · growth. 52.78-53.16
Cut-off check: last word "growth." ends about 53.155 s, clip ends 53.209 s; tail level -43.0 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 11. [normal] 53.33-57.07 s
Text: By week ten, damage was minimal, and protein building tracked growth.
Captions: By week ten, | damage was *minimal,* | and protein building | *tracked growth.*
Caption chunks appear at (s): By week ten, 53.33 · damage was minimal, 54.05 · and protein building 55.07 · tracked growth. 56.13
Phonemes: `baɪ wˈiːk tˈɛn, dˈæmɪdʒ wʌz mˈɪnɪməl, ænd pɹˈoʊtiːn bˈɪldɪŋ tɹˈækt ɡɹˈoʊθ.`
Word times (start-end, s): By 53.36-53.58 · week 53.58-53.87 · ten, 53.87-54.10 · damage 54.10-54.49 · was 54.49-54.66 · minimal, 54.66-55.12 · and 55.12-55.35 · protein 55.35-55.86 · building 55.86-56.26 · tracked 56.26-56.67 · growth. 56.67-57.01
Cut-off check: last word "growth." ends about 57.009 s, clip ends 57.067 s; tail level -43.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 12. [reveal] 57.19-60.99 s
Text: So the damage is real, but probably not what makes your pecs grow.
Captions: So the damage | is *real,* | but *probably not* | what makes | your pecs grow.
Caption chunks appear at (s): So the damage 57.19 · is real, 57.79 · but probably not 58.30 · what makes 59.37 · your pecs grow. 59.71
Phonemes: `sˌoʊ ðə dˈæmɪdʒ ɪz ɹˈiːəl, bˌʌt pɹˈɑːbəbli nˌɑːt wʌt mˌeɪks jʊɹ pˈɛks ɡɹˈoʊ.`
Word times (start-end, s): So 57.22-57.44 · the 57.44-57.54 · damage 57.54-57.92 · is 57.92-58.03 · real, 58.03-58.35 · but 58.35-58.58 · probably 58.58-59.15 · not 59.15-59.42 · what 59.42-59.63 · makes 59.63-59.96 · your 59.96-60.12 · pecs 60.12-60.42 · grow. 60.42-60.94
Cut-off check: last word "grow." ends about 60.942 s, clip ends 60.995 s; tail level -47.9 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 13. [normal] 61.27-68.34 s
Text: A twenty twenty-five review calls mechanical tension the main driver, and whether damage adds anything is still debated.
Captions: A 2025 review | calls *mechanical tension* | the main driver, | and whether damage | adds anything | is *still debated.*
Caption chunks appear at (s): A 2025 review 61.27 · calls mechanical tension 62.84 · the main driver, 64.23 · and whether damage 65.44 · adds anything 66.17 · is still debated. 67.18
Phonemes: `ɐ twˈɛnti twˈɛntifˈaɪv ɹᵻvjˈuː kˈɔːlz mᵻkˈænɪkəl tˈɛnʃən ðə mˈeɪn dɹˈaɪvɚ, ænd wˈɛðɚ dˈæmɪdʒ ˈædz ˈɛnɪθˌɪŋ ɪz stˈɪl dᵻbˈeɪɾᵻd.`
Word times (start-end, s): A 61.31-61.52 · twenty 61.52-61.95 · twenty-five 61.95-62.69 · review 62.69-63.13 · calls 63.13-63.50 · mechanical 63.50-64.17 · tension 64.17-64.60 · the 64.60-64.72 · main 64.72-65.03 · driver, 65.03-65.53 · and 65.53-65.72 · whether 65.72-66.03 · damage 66.03-66.47 · adds 66.47-66.73 · anything 66.73-67.23 · is 67.23-67.35 · still 67.35-67.66 · debated. 67.66-68.21
Cut-off check: last word "debated." ends about 68.214 s, clip ends 68.344 s; tail level -45.7 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## 14. [normal] 68.46-70.04 s
Text: Follow BodyScope for more.
Captions: (none: this line is spoken only; the end card shows FOLLOW BODYSCOPE)
Phonemes: `fˈɑːloʊ bˈɑːdi skˈoʊp fɔːɹ mˈɔːɹ.`
Word times (start-end, s): Follow 68.50-68.86 · BodyScope 68.86-69.47 · for 69.47-69.68 · more. 69.68-69.97
Cut-off check: last word "more." ends about 69.973 s, clip ends 70.037 s; tail level -44.1 dB under the clip's loudest 50 ms; captions match the spoken words: True.

## Voice respellings (spec.json `voice_lex`)
- "tears" -> tares (am_puck reads the correct spelling as 'teers', the crying kind). Captions and copy keep the normal spelling.
