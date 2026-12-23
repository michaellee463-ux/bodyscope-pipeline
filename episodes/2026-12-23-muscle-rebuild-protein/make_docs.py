"""Writes script.md, word_times.tsv, phonemes.txt, copy.md, copy-exact.json and qc-report.md for this episode from
spec.json, the build/ files (timings.json, word_times.tsv, phonemes.txt, narration_qc.json, audio_qc.json,
video_qc.json) and the finished video.mp4 / thumbnail.jpg, so the documents always match the build.

Run from the repo root, after make_spec.py and the build:
    python3 episodes/2026-12-23-muscle-rebuild-protein/make_docs.py
Edit copy text in make_spec.py, never in copy.md. The viral-critic review at the end of copy.md is CRITIC below.
"""
import hashlib, json, re, shutil, subprocess
from pathlib import Path

CRITIC = r'''## Viral-critic review (strict; done on the script before the voice was made, and again on stills of all 44 sentences)
- Hook (0-25 s): a statement, not a question: "Right now, your muscles are taking themselves apart and
  rebuilding." (3.6 s). The first hard number is spoken at 6-7 s and is on screen from 5.6 s (about 1.5% a
  day, with the number of men and which muscle), then the reframe ("does not build muscle on the spot"), then the promise with two loops the viewer
  already cares about ("tiny tears and the famous protein limit are both shakier than they sound", 18-25 s).
  Frame 0 already shows the title over the muscle figure. Verdict: specific and honest. Its weakest part is
  4-12 s, one 8.4 s sentence; it is kept because it carries who was measured, and the panel moves under it
  (units swap in and out, the "~1.5%" line lands on the word "about").
- Weakest stretches: (1) 0:30-0:36 and 1:03-1:09, two textbook definitions (sarcomeres, ribosomes). Each is one
  sentence over an animated drawing, and each is needed later (the damage is shown on sarcomeres; "building"
  needs a builder). (2) 3:49-4:12, three sentences of pooled statistics in a row. They are staged as big numbers
  that land on their spoken words and are followed at once by the 2026 quote and the -2% to +59% range, the
  most surprising number of the chapter.
- Pacing: 44 sentences in 303 s. Almost every sentence has its own visual state (27 panels, 3 plates from the 3D
  atlas with camera moves, 12 chapter chips); inside the long sentences, bars, table columns and labels arrive
  on their spoken words. Longest sentence 11.2 s (the three Phillips numbers: one bar per number).
- Payoffs: "tiny tears" is answered at 2:24-2:56 (the damage is real; it was highest when building did not track
  growth; "probably not what drives growth ... still debated"). "The protein limit" is answered at 2:56-3:49
  (2009: tops out at 20 g; 2023: a longer response to 100 g; then the limits in the authors' own words; then the
  recycled-protein surprise as a second payoff).
- Ending: what is still unknown (two sentences), a one-sentence recap that mirrors the chapters, an either/or
  comment question that matches the pinned comment, then subscribe. No advice hook.
- Title and cover: the title opens with the exact search phrase and adds the two things this video delivers:
  "hour by hour" and "where the protein really goes" (the tracer numbers). The cover carries the myth in four
  words ("TINY TEARS? NOT QUITE") beside the highlighted thigh muscles and does not repeat the title.
- Honesty costs accepted (about 60 words): every study's size and population is spoken or printed on its panel
  ("eight young men", "untrained volunteers", "at rest", "by drip", "an estimated", "one session in healthy
  young men"). Nothing in the title or on the cover goes beyond what the video shows.
- Fixed after the review and the stills, before the final encode:
  1. A sentence comparing a trained with a rested leg was cut: it was not supported by what had been opened.
  2. "the muscle's stem cells" was cut for the same reason; the line now says what satellite cells do.
  3. The mTORC1 panel is held into the next sentence and bars and table columns land on spoken words, so no
     frame stays static for more than about 4 s.
  4. Balance panels: the state line ran under the ILLUSTRATION tag; it now sits left of it (`state_x`).
  5. Chapter chips and two plate labels were greyed out by the panel dim; they are now drawn after it.
  6. Plateau chart: the x-axis label ran into the tag; it is now two lines, left of the tag.
  7. Second hook panel: the strip named Phillips 1997 "NOT FED" beside a beam tipping to the building side,
     but that study found a smaller net LOSS in the fasted state. The strip now reads "TIME COURSE: PHILLIPS
     1997 · SCHEMATIC DRAWING"; the net result has its own panel at 1:20.
  8. "INCLUDING ~11% BUILT INTO MUSCLE PROTEIN" could be read as 11% of the 55%: now "~11% OF THE DRINK".
  9. The shortest trial lengths (4 weeks, 6 weeks) were added on screen because the narration says "over months".
  10. Two bar values were readable for under 3 s (2.90 s and 2.75 s at 50% opacity or more): their timing was
      moved and the first full encode was discarded (fix-and-rebuild round 1 of 2).
  11. Cover: one line of text across the knees became stacked text beside the thighs (letters about 1.5x taller).
- Fixed after the independent fact-check (fix-and-rebuild round 2 of 2; text only, the narration is unchanged):
  three on-screen texts at 3:49-4:14 were made exact: what the 2013 timing analysis found, that the +0.30 kg is
  pooled from 27 of the 49 trials, and the interval and the size of the analysis behind "~1.6". Details in
  qc-report.md.
- Test for this video (one, labelled; logged in learnings.md): vidIQ-driven packaging on a long-form. The title
  is the exact search phrase and the structure follows the "hour by hour" breakout that vidIQ found. Compare
  with the Dec 9 long-form (blood clotting: 5 views, 15 s average view in Metricool on Dec 23).
'''

QC_NOTES = r'''## Notes
- Fix-and-rebuild rounds: 2 of 2 used. Round 1 (step A): the first full encode (6 min 58 s of encoding) was
  discarded: the strict dwell table above, written while it ran, found two bar values that were readable for
  under 3 s ("48 HOURS AFTER: +34%" 2.90 s and "HOURS 4-12: ~40% HIGHER" 2.75 s). The +34% bars are now held
  0.3 s into the next sentence and the 100 g bars start earlier; the file was encoded again (6 min 46 s). Round
  2: the three text fixes from the independent fact-check (next note). The narration is the same in all encodes.
- Independent fact-check, round 1 (a separate agent that had not seen this work): nothing spoken was wrong and
  nothing was advice; three on-screen texts in the "Months later" chapter were not exact enough. All three were
  changed, the whole video was composed again from the same 3D plates and the same build/mix.wav
  (7 min 28 s of encoding), and every check on this page was run again on the new file. Only text changed: no sentence,
  timing, caption, chapter, title, description or tag (spec.json compared in code with the round-1 spec:
  `sentences`, `shots` and `metadata` are identical, `fx` differs in exactly the four items below, `facts` has
  three more entries).
  1. 3:49.83-3:58.40, the small print under "NO IMPORTANT DIFFERENCE TO LEAN MASS": "2013: 23 STUDIES, 525
     PEOPLE" is now "2013: 23 STUDIES, 525 PEOPLE: NO SIGNIFICANT EFFECT ONCE TOTAL PROTEIN WAS ACCOUNTED FOR".
     The 2013 pooled analysis did find a small effect of timing before total protein intake was accounted for.
     The fact-check's wording was "NO EFFECT ONCE ..."; the word "SIGNIFICANT" was added because the paper's own
     sentence is "The difference between treatment and control was not significant (difference = 0.14 ± 0.11;
     CI: -0.07, 0.35,; P = 0.19)."
  2. 3:58.68-4:07.59: "FAT-FREE MASS +0.30 KG (95% CI 0.09 TO 0.52)" has a second line, "POOLED FROM 27 OF THE
     TRIALS" (Morton 2018, table 1: 27 studies in the fat-free-mass analysis). The headline "49 TRIALS · 1,863
     PEOPLE" is the size of the whole meta-analysis and stays.
  3. 4:07.87-4:14.00, the chart: the break point "~1.6" is followed by "(95% CI 1.03 TO 2.20)", and the source
     strip "MORTON 2018 · SCHEMATIC OF A RESULT, NOT ADVICE" is now "MORTON 2018 · 42 STUDY GROUPS, 723 PEOPLE ·
     NOT ADVICE". The break point comes from a separate analysis of 42 study arms, which the paper presents
     "despite not being statistically significant" (p = 0.079). The drawn line was left as it was (this round was
     text only; the fact-check's "consider drawing the plateau less sharp" was optional) and the panel keeps
     its ILLUSTRATION tag.
  Morton 2018 (PMC5867436) and Schoenfeld 2013 (PMC3879660) were opened in full through the PubMed connector for
  this; the three quotes are in `facts` in spec.json and in research.md. After the change `make_spec.py --layout`
  reports LAYOUT: OK (no wrap, no overlap, nothing outside the text area; the three changed items are up for
  8.8 s, 5.1 s and 3.8 s and need 7.8 s, 4.5 s and 3.0 s by its reading-time rule) and the strict dwell table
  above has no item under 3.0 s. Frames cut from the new video.mp4 at 3:50, 3:55, 4:00, 4:05, 4:10 and 4:13
  were looked at: the new text is complete, inside its box and clear of the captions, the
  chart's axis label and the ILLUSTRATION tag; nothing else in those frames differs from round 1. The audio was not touched: the AAC stream in the new file is packet for packet the
  one in the round-1 file (table above).
- Cover: a stray pale-blue piece of the model on the top edge (x 687-759, y 0-19 of the 1280x720 image, cut off
  by the crop) was painted out (`thumbnail.erase`: filled in from the background around it). Compared in code
  with the round-1 cover: 285 pixels differ by more than 24 (of 765), all of them inside x 686-759, y 0-20.
- Frames checked by eye: stills of all 44 sentences before the encode (the changed ones rendered again after
  each fix), a 31-frame preview sheet (one frame every 10 s), then 45 frames cut from the finished video.mp4
  of round 1 (for the fact-check rebuild see the note above and "spec.json and the video" below), at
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
  cites 28: the 27 behind the 44 `facts` in spec.json plus Snijders 2015. Three papers and one correction were
  read in full (Trommelen 2023, Groen 2015, Pinckaers 2021, the Morton 2018 correction); 30 of 30 full-text
  quotes were matched against the saved full texts in code. After the fact-check Morton 2018 and Schoenfeld 2013
  were read in full as well: their three new quotes were copied from the connector's text in the session (not
  saved as files, so not matched in code). The other quotes are from abstracts, which the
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
  `cap_map` the caption map is unchanged; `pipeline/verify.py` still passes on all six older episodes. After
  the fact-check: `pipeline/diagrams.py` (plateau: optional `knee_note`, small print beside the knee number) and
  `pipeline/thumbnail.py` (long-form option `erase`). Both do nothing unless a spec sets them, and no older
  episode uses the plateau drawing; `pipeline/verify.py` was run again on the older episodes (all six pass).
- spec.json and the video: `make_spec.py` rewrites spec.json byte for byte (same sha256). The final video (the
  fact-check rebuild) was encoded from the spec in the repo except for two things that are not drawn into the
  video and were written while the encode ran: the `thumbnail.erase` key (thumbnail.jpg is made from the new
  one) and the wording of one new `facts` quote. Sentences, shots, fx and metadata are the ones the encode read.
  Checked in code: 63 frames (one every 6 s, plus 12 between 3:50 and 4:14) were rendered again from the
  spec in the repo and compared with the same frames decoded from the new video.mp4: PSNR 36.3 dB or more on
  every frame, median 38.3 dB, which is the loss of the encode itself. The same 63 frames were compared with
  the round-1 file: of the 47 outside the three changed sentences (3:49.7-4:14.0), 43 decode bit for bit the
  same and 4 (at 1:30, 1:36, 3:42 and 4:18) differ at the level of encoder noise only (PSNR 43.3 dB or more; at
  most 16 pixels of a frame differ by more than 40 of 255); inside the changed sentences the frames differ
  where the text changed (18.2 to 26.9 dB), except the two frames at 4:00, before the changed lines come in
  (44.2 and 44.3 dB).
- Not done in this step, on purpose: nothing was posted or scheduled, the topic was not moved to "## Used" and
  posted.md has no row for this video. The independent check of the rebuilt file is a separate later step.
'''

EP = Path(__file__).resolve().parent
B = EP / 'build'
R1_AUDIO_MD5 = '111d69e6ab2edc6e85304c565ba323bb'   # ffmpeg -i video.mp4 -map 0:a:0 -c copy -f md5 - on the round-1 file (commit 3ab9b99)
spec = json.loads((EP / 'spec.json').read_text())
T = json.loads((B / 'timings.json').read_text())
NQ = json.loads((B / 'narration_qc.json').read_text())
AQ = json.loads((B / 'audio_qc.json').read_text())
VQ = json.loads((B / 'video_qc.json').read_text())
S = spec['sentences']
M = spec['metadata']
ts = T['sentences']
assert len(ts) == len(S)
# sentence keys as used in make_spec.py and research.md
KEYS = ("h1 h2 h3 h4 d1 d2 d3 d4 f1 f2 f3 f4 f5 m1 m2 m3 m4 m5 m6 m7 n1 t1 t2 t3 t4 t5 p1 p2 p3 p4 p5 p6 p7 "
        "o1 o2 o3 o4 o5 u1 u3 u4 u5 u6 u7").split()
assert len(KEYS) == len(S)

# word times
rows = [l.split('\t') for l in (B / 'word_times.tsv').read_text().strip().split('\n')[1:]]
wt = {}
for si, w, a, b in rows:
    wt.setdefault(int(si), []).append((w, float(a), float(b)))
nwords = sum(len(v) for v in wt.values())
assert nwords == sum(len((s.get('say') or s['text']).split()) for s in S), nwords

# phonemes
ph_lines = (B / 'phonemes.txt').read_text().rstrip('\n').split('\n')
ph = {}
for i in range(0, len(ph_lines), 2):
    m = re.match(r'\[(\d+)\] (.*)', ph_lines[i])
    ph[int(m.group(1))] = (m.group(2), ph_lines[i + 1].strip())
assert len(ph) == len(S)

VIDEO_S = NQ['durations']['video']
LAST = NQ['last_word_end']
starts = [t['start'] for t in ts] + [VIDEO_S]


def kind(s):
    return (s.get('kind') or 'normal')


def mmss(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def clean(x):
    return x.replace('\n', ' / ').replace('*', '')


NO_CAP = '(none: this line is spoken only; the end card shows it as text)'

# ---------------------------------------------------------------- on-screen text, with the time each item is readable
gend = {}
i = 0
while i < len(S):
    j = i
    while j + 1 < len(S) and S[j + 1]['shot'] == S[i]['shot']:
        j += 1
    for k in range(i, j + 1):
        gend[k] = j
    i = j + 1

screen = []      # (t_on, t_off, kind, text, first sentence, last sentence)


def add(kind_, text, f, appear=0.0, fin=None):
    """t_on / t_off = when the item reaches / drops below 50% opacity (same window rules as pipeline/compose.py)."""
    a, z = f['span']
    t0 = starts[a] + f.get('t0', 0.0)
    t1 = starts[min(z, len(ts) - 1) + 1] + f.get('t1', 0.0)
    if not f.get('t1'):
        t1 = min(t1, starts[gend[a] + 1])
    fi = f.get('fade_in', 0.25) if fin is None else fin
    fo = f.get('fade_out', 0.3)
    screen.append((t0 + appear + fi / 2.0, t1 - fo / 2.0, kind_, clean(text), a, z))


for f in spec['fx']:
    ty = f['type']
    if ty in ('title', 'bigtext', 'label', 'endcard'):
        add({'title': 'title', 'bigtext': 'text', 'label': 'label on the 3D model', 'endcard': 'end card'}[ty], f['text'], f)
        if f.get('credit'):
            add('end card credit', f['credit'], f)
    elif ty == 'chapter':
        add('chapter chip', f['text'], f)
    elif ty == 'panel':
        k = f['kind']
        add(f'panel title ({k} drawing, tagged ILLUSTRATION)', f['title'], f)
        for lab in f.get('labels', []):
            add('panel label', lab['text'], f, appear=lab.get('after', 0.0), fin=0.25)
        for b in f.get('bars', []):
            add('bar', b['label'] + ': ' + b['text'], f, appear=b['at'] + 0.24, fin=0.16)
        if f.get('note'):
            add('panel note', f['note'], f)
        if k == 'balance':
            add('drawn words', 'CONTRACTILE PROTEIN / FREE AMINO ACIDS / BREAKDOWN / BUILDING', f)
            if f.get('state'):
                add('panel state line', f['state'], f, appear=f.get('state_at', 0.9), fin=0.3)
        if k == 'weeks':
            cols = f.get('cols', ['WEEK 1', 'WEEK 3', 'WEEK 10'])
            for r in f['rows']:
                add('table row name', r['label'], f)
            for ci, name in enumerate(cols):
                cells = ' / '.join(r['cells'][ci][0] for r in f['rows'])
                add('table column', f'{name}: {cells}', f, appear=f.get('delay', 0.15) + ci * f.get('stagger', 0.35), fin=0.3)
        if k == 'glasses':
            for gi, it in enumerate(f.get('items', [['0 G', 0.0], ['25 G', 0.25], ['100 G', 1.0]])):
                add('glass label', it[0], f, appear=0.2 + gi * f.get('stagger', 0.5), fin=0.4)
        if k == 'plateau':
            add('chart axes', f.get('ylabel', 'LEAN MASS GAINED WITH TRAINING') + ' (y) / '
                + f.get('xlabel', 'TOTAL PROTEIN PER DAY (G PER KG OF BODY WEIGHT)') + ' (x)', f)
            add('chart text', f.get('knee_text', '~1.6') + (' ' + f['knee_note'] if f.get('knee_note') else '') + ' / '
                + f.get('flat_text', 'NO FURTHER GAIN'), f, appear=f.get('draw_s', 2.6) - 0.5, fin=0.5)
        if k == 'range':
            if f.get('top'):
                add('chart heading', f['top'], f)
            add('chart text', f.get('lo_text', '-2%') + ' to ' + f.get('hi_text', '+59%') + ' (axis mark 0%)', f, appear=1.6, fin=0.4)
        if k == 'squat':
            add('drawn words', 'FRONT OF THE THIGH' + (' / PROTEIN BUILDING / AT REST' if f.get('gauge') else ''), f)
        if k == 'mtor':
            ins = ' / '.join(x.upper() for x in f.get('inputs', ['tension']))
            add('drawn words', f'{ins} / ? (sensor) / mTORC1 OFF, then ON / PROTEIN BUILDING' + (' / DRUG' if f.get('block') else ''), f)
        if k == 'ribosome':
            add('drawn words', 'RIBOSOME / AMINO ACIDS / NEW PROTEIN CHAIN', f)
        if k == 'digest':
            add('drawn words', 'PROTEIN / AMINO ACIDS / GUT WALL / BLOOD', f)
        if k == 'sarcomere':
            add('drawn words', 'Z-DISC' + (' / Z-DISCS SMEARED' if f.get('mode') == 'damage' else ''), f)
screen.sort(key=lambda r: (r[0], r[4]))
SHORT = [r for r in screen if r[1] - r[0] < 3.0]


def on_screen_during(i):
    a, b = starts[i], starts[i + 1]
    out = []
    for on, off, kd, txt, s0, s1 in screen:
        if on < b - 0.05 and off > a + 0.05:
            new = on >= a - 0.2
            out.append(f"  - {'NEW ' if new else 'held'} {mmss(max(on, 0))}-{mmss(off)} ({off - on:.1f} s) {kd}: {txt}")
    return out


# ---------------------------------------------------------------- script.md
out = []
out.append('# Script for checking - BodyScope long-form, 2026-12-23 (muscles after a workout, and protein)\n')
out.append('Everything that is said, when it is said, and every piece of text that is on screen while it is said.')
out.append(f'Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (fetched by `pipeline/setup.sh`).')
out.append(f'{len(S)} sentences, {nwords} spoken words. Narration ends at {LAST:.3f} s; the video is {VIDEO_S:.3f} s '
           f'({VIDEO_S - LAST:.2f} s of music tail after the last word).')
out.append('Sentence start/end times are exact (where `pipeline/voice.py` placed each clip: `build/timings.json`).')
out.append('Word times are ESTIMATES from `pipeline/align.py` (Kokoro returns no word timings: voiced regions are found from')
out.append('the audio energy, the voice\'s own comma pauses are fixed points, and between them each word gets a share in')
out.append('proportion to its phoneme count; inside a long clause they can be up to about 0.3 s off). Caption chunks and the')
out.append('on-screen items that "land on a word" use the same estimates (the video uses no speech-recogniser timings; a recogniser')
out.append('pass was run afterwards as a check only: see the notes in qc-report.md).')
out.append('On-screen times are when an item is at 50% opacity or more (fades counted), by the window rules of `pipeline/compose.py`.')
out.append('"Say" is shown only where the text sent to the voice differs from the caption spelling.\n')
out.append('| # | key | kind | shot | start | end | length s | words | pause after s |')
out.append('|---|---|---|---|---|---|---|---|---|')
for i, (s, t) in enumerate(zip(S, ts)):
    out.append(f"| {i} | {KEYS[i]} | {kind(s)} | {s['shot']} | {mmss(t['start'])} | {mmss(t['end'])} | {t['end'] - t['start']:.2f} | {len(wt[i])} | {t['pause_after']:.2f} |")
out.append('')
for i, (s, t) in enumerate(zip(S, ts)):
    out.append(f"## {i} ({KEYS[i]}). [{kind(s)}] {mmss(t['start'])}-{mmss(t['end'])} ({t['start']:.2f}-{t['end']:.2f} s), shot `{s['shot']}`")
    out.append(f"Text: {s['text']}")
    if s.get('say') and s['say'] != s['text']:
        out.append(f"Say (sent to the voice): {s['say']}")
    out.append(f"Captions: {s['caption'].strip() or NO_CAP}")
    assert ph[i][0] == (s.get('say') or s['text']), (i, ph[i][0])
    out.append(f"Phonemes: `{ph[i][1]}`")
    out.append('Word times (start-end, s): ' + ' · '.join(f"{w} {a:.2f}-{b:.2f}" for w, a, b in wt[i]))
    q = NQ['sentences'][i]
    out.append(f"Cut-off check: last word \"{q['last_word']}\" ends about {q['last_word_end_est']:.3f} s, clip ends {q['end']:.3f} s; "
               f"tail level {q['tail_db']} dB under the clip's loudest 50 ms; captions match the spoken words: {q['captions_match']}.")
    out.append('On screen during this sentence (besides the captions and the BODYSCOPE watermark):')
    out += on_screen_during(i) or ['  - (3D model only)']
    out.append('')
out.append('## Voice respellings (spec.json `voice_lex`)')
for k, v in spec['voice_lex'].items():
    out.append(f'- "{k}" -> {v}. Captions and copy keep the normal spelling.')
out.append('')
out.append('## Numbers in captions (spec.json `cap_map`: how a caption number is matched to the spoken words)')
out.append(', '.join(f'{k} = "{v}"' for k, v in spec.get('cap_map', {}).items()))
out.append('')
(EP / 'script.md').write_text('\n'.join(out), encoding='utf-8')
shutil.copyfile(B / 'word_times.tsv', EP / 'word_times.tsv')
shutil.copyfile(B / 'phonemes.txt', EP / 'phonemes.txt')

# ---------------------------------------------------------------- copy-exact.json (byte-exact upload copy)
desc = M['description']
tags = M['youtube_tags']
hashtags = M['hashtags']
title = M['youtube_title']
exact = {"youtube_title": title, "description": desc, "tags": tags, "pinned_comment": M['pinned_comment'],
         "hashtags_in_description": hashtags, "youtube_type": "video",
         "note": "Byte-exact upload copy for 2026-12-23. Read with a JSON parser (UTF-8); do not retype. "
                 "The description already contains the chapters, hashtags, sources and credits."}
(EP / 'copy-exact.json').write_text(json.dumps(exact, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
back = json.loads((EP / 'copy-exact.json').read_text(encoding='utf-8'))
assert back['description'] == desc and back['youtube_title'] == title and back['tags'] == tags

# ---------------------------------------------------------------- copy.md
chap = re.findall(r'^(\d+):(\d\d) (.+)$', desc, re.M)
c = []
c.append('# Upload copy - BodyScope long-form, 2026-12-23\n')
c.append(f'Episode: `episodes/2026-12-23-muscle-rebuild-protein` - video.mp4 ({VIDEO_S:.2f} s, 1920x1080), thumbnail.jpg (1280x720)')
c.append('Topic (Michael\'s queue, first line under "## Long-form"): "What happens to muscles when you work and then they')
c.append('rebiuld using protien" (spelled "rebuild" and "protein" in the video).')
c.append('Angle: one workout followed hour by hour, and the protein followed from the plate to the muscle. The two things')
c.append('viewers have already heard ("muscles grow by repairing tiny tears", "you can only use 20-25 g of protein per')
c.append('meal") are named in the hook and each gets its own chapter with the studies for and against. The video says who')
c.append('was tested next to every number and ends on what is still unknown.')
c.append('Platform: YouTube only (Metricool brand 8613814), type "video". NOT posted from this step: posting, the posted.md')
c.append('row and moving the topic to "Used" are later steps. The byte-exact copy for the upload is `copy-exact.json`.\n')
c.append(spec['using_vidiq'] + '\n')
c.append(f'## YouTube title ({len(title)} characters)')
c.append(title + '\n')
c.append(f'## YouTube description ({len(desc):,} characters, {len(desc.encode("utf-8")):,} UTF-8 bytes; YouTube stops at 5,000)')
c.append(desc + '\n')
c.append(f'## Chapters (in the description; first at 0:00, {len(chap)} chapters, shortest '
         f'{min(b - a for a, b in zip([int(m) * 60 + int(s_) for m, s_, _ in chap], [int(m) * 60 + int(s_) for m, s_, _ in chap][1:] + [int(VIDEO_S)]))} s)')
for m_, s_, name in chap:
    c.append(f'{m_}:{s_} {name}')
c.append('')
c.append(f'## Hashtags (in the description, {len(hashtags)}; no #shorts; last #bodyscope)')
c.append(' '.join(hashtags) + '\n')
c.append(f'## YouTube tags ({len(tags)} tags, {len(", ".join(tags))} characters joined)')
c.append(json.dumps(tags, indent=1, ensure_ascii=False) + '\n')
c.append('## Pinned comment')
c.append(M['pinned_comment'] + '\n')
c.append('## Cover (thumbnail.jpg, 1280x720 JPEG)')
th = spec['thumbnail']
c.append(f"Text: \"{clean(th['text'])}\" (the last two words highlighted), stacked on the right; on the left the front of both")
c.append('thighs from the Z-Anatomy atlas with the quadriceps in orange.\n')
c.append('## TikTok caption (BodyScope has no TikTok account and nothing is posted there; kept because verify.py needs the field)')
c.append(M['tiktok_caption'] + '\n')
c.append('## Narration script (am_puck, Kokoro, speed 1.0)')
for i, s in enumerate(S):
    c.append(f"{i:2d} {KEYS[i]:2s} [{kind(s):8s}] {mmss(ts[i]['start']):>8s}-{mmss(ts[i]['end']):>8s}  {s['text']}")
c.append('\nWord-level timings, phonemes, per-sentence cut-off checks and the on-screen text per sentence: `script.md`.\n')
c.append('## On-screen captions')
for i, s in enumerate(S):
    c.append(f"{i:2d}. {s['caption'].strip() or NO_CAP}")
c.append('')
c.append('## Other on-screen text, in order (for the fact-check; the times are when each item is readable, at 50% opacity or more)')
for on, off, kd, txt, s0, s1 in screen:
    c.append(f'- {mmss(max(on, 0))}-{mmss(off)} ({off - on:4.1f} s)  {kd}: {txt}')
c.append('- every frame: BODYSCOPE watermark (top right); every panel: ILLUSTRATION tag (bottom right of the panel)')
c.append('')
(EP / 'copy.md').write_text('\n'.join(c) + '\n' + CRITIC, encoding='utf-8')


# ---------------------------------------------------------------- qc-report.md
def ffprobe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(path)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


P = ffprobe(EP / 'video.mp4')
v = next(s for s in P['streams'] if s['codec_type'] == 'video')
a = next(s for s in P['streams'] if s['codec_type'] == 'audio')
dur = float(P['format']['duration'])
size = (EP / 'video.mp4').stat().st_size
TP = ffprobe(EP / 'thumbnail.jpg')
tv = TP['streams'][0]
tsize = (EP / 'thumbnail.jpg').stat().st_size
dbytes = len(desc.encode('utf-8'))
cs = [int(m_) * 60 + int(s_) for m_, s_, _ in chap]
chap_len = [b - a_ for a_, b in zip(cs, cs[1:] + [int(dur)])]
ok = lambda b: 'PASS' if b else 'FAIL'


def decode(path, sr=16000):
    import numpy as np
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-vn', '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype='<i2').astype('float32') / 32768.0


def extra_checks(sr=16000):
    """Independent of the pipeline's own checks: decode the audio that is really inside video.mp4 and compare it
    with build/mix.wav (the mix that narration_qc.py checked), then measure every sentence window in the mp4."""
    import numpy as np
    A, Mx = decode(EP / 'video.mp4', sr), decode(B / 'mix.wav', sr)
    n = min(len(A), len(Mx))
    seg = slice(10 * sr, 30 * sr)
    best, lag = -2.0, 0
    for L in range(-1600, 1601, 4):                    # +/- 100 ms: the AAC encoder delay shifts the audio a little
        x = A[seg]
        y = Mx[seg.start + L:seg.stop + L]
        cc = float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12))
        if cc > best:
            best, lag = cc, L
    a0, m0 = (0, lag) if lag >= 0 else (-lag, 0)
    m = min(len(A) - a0, len(Mx) - m0)
    x, y = A[a0:a0 + m], Mx[m0:m0 + m]
    corr = float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12))
    db = lambda z: float(20 * np.log10(np.sqrt(np.mean(z ** 2)) + 1e-9))
    tail = A[int((LAST + 0.3) * sr):int((len(A) / sr - 0.1) * sr)]      # after the last word: music only
    lev = [db(A[int(t['start'] * sr):int(t['end'] * sr)]) for t in ts]
    return {"audio_corr": corr, "lag_ms": 1000.0 * lag / sr, "audio_seconds": m / sr,
            "audio_len_diff_s": (len(A) - len(Mx)) / sr, "music_tail_db": db(tail), "tail_rms_db": db(A[-sr // 2:]),
            "sentence_db": [round(v_, 1) for v_ in lev], "quietest_sentence_db": min(lev),
            "sentences_audible": sum(1 for v_ in lev if v_ > db(tail) + 6.0)}


extra = extra_checks()
(B / 'extra_qc.json').write_text(json.dumps(extra, indent=1))
q = []
q.append('# QC report - 2026-12-23 muscle-rebuild-protein (BodyScope long-form)\n')
q.append('Built in step A and rebuilt once after the independent fact-check (three on-screen text fixes; nothing was')
q.append('posted). All values below are read from the finished files by')
q.append('`make_docs.py`; the checks themselves are `pipeline/verify.py`, `pipeline/audio.py`, `pipeline/finalize.py`,')
q.append('`pipeline/narration_qc.py`, the layout and dwell checks in `make_spec.py --layout`, and the strict dwell table below.\n')
q.append('| check | value | pass |')
q.append('|---|---|---|')
q.append(f"| container / codecs | {v['codec_name']} ({v.get('profile')}) + {a['codec_name']} ({a.get('profile')}), {v.get('pix_fmt')}, {a.get('sample_rate')} Hz, {a.get('channels')} ch | {ok(v['codec_name'] == 'h264' and a['codec_name'] == 'aac')} |")
q.append(f"| resolution / frame rate | {v['width']}x{v['height']}, {v['r_frame_rate']}, {v.get('nb_frames')} frames | {ok(v['width'] == 1920 and v['height'] == 1080 and v['r_frame_rate'] == '30/1')} |")
q.append(f"| duration (long-form 180-360 s) | {dur:.3f} s by ffprobe ({mmss(dur)}); video stream {float(v['duration']):.3f} s, audio {float(a['duration']):.3f} s | {ok(180 <= dur <= 360)} |")
q.append(f"| file size (< 100 MB) | {size / 1e6:.2f} MB ({size:,} bytes), sha256 `{sha(EP / 'video.mp4')}` | {ok(size < 100e6)} |")
q.append(f"| thumbnail | `thumbnail.jpg`, {tv['width']}x{tv['height']} {tv['codec_name']}, {tsize:,} bytes, sha256 `{sha(EP / 'thumbnail.jpg')}` | {ok(tv['width'] == 1280 and tv['height'] == 720 and tsize < 2e6)} |")
q.append(f"| spoken words / rate | {nwords} words, {nwords / LAST:.2f} words per second over the {LAST:.2f} s of narration | PASS |")
q.append(f"| last word ends at | {LAST:.3f} s, {dur - LAST:.2f} s before the video ends | {ok(dur - LAST > 0.5)} |")
q.append(f"| narration not cut off (`pipeline/narration_qc.py`, in code) | ok = {NQ['ok']} for all {len(NQ['sentences'])} sentences: worst tail {NQ['worst_tail_db']} dB under the clip's loudest 50 ms, smallest room after a last word {NQ['min_room_s']} s, the audio ({NQ['durations']['mix']} s) fits the video ({NQ['durations']['video']} s) | {ok(NQ['ok'])} |")
q.append(f"| captions match the spoken words | {sum(1 for x in NQ['sentences'] if x['captions_match'])} of {len(NQ['sentences'])} sentences (the two end-card lines are spoken only) | {ok(all(x['captions_match'] for x in NQ['sentences']))} |")
aq = AQ['checks']
q.append(f"| audio (`pipeline/audio.py`) | integrated {aq['integrated_lufs']['value']} LUFS, true peak {aq['peak']['true_peak_dbfs']} dBFS, clipped samples {aq['clipping']['clipped_samples']}, sentence level spread {aq['sentence_level_spread_db']['value']} dB, clicks at pauses {len(aq['clicks_at_pauses']['at_s'])}, question loudness ok {aq['question_loudness']['ok']} | {ok(all(x['ok'] for x in aq.values()))} |")
q.append(f"| video checks (`pipeline/finalize.py`) | {', '.join(k for k, val in VQ['checks'].items() if val)} | {ok(VQ['ok'])} |")
q.append(f"| on-screen dwell (strict: seconds at 50% opacity or more) | {len(screen)} text items; shortest {min(r[1] - r[0] for r in screen):.2f} s; under 3.0 s: {len(SHORT)} | {ok(not SHORT)} |")
q.append(f"| title | {len(title)} characters (limit 100) | {ok(len(title) <= 100)} |")
q.append(f"| description | {len(desc):,} characters, {dbytes:,} UTF-8 bytes (limit 5,000 bytes); contains Sources, the Z-Anatomy credit and \"Not medical advice.\" | {ok(dbytes < 5000 and 'Not medical advice.' in desc and 'Z-Anatomy' in desc and 'Sources:' in desc)} |")
q.append(f"| chapters | {len(chap)} chapters, first at {chap[0][0]}:{chap[0][1]}, shortest {min(chap_len)} s (YouTube needs at least 3 chapters of 10 s or more, the first at 0:00) | {ok(cs[0] == 0 and min(chap_len) >= 10 and len(chap) >= 3)} |")
q.append(f"| tags | {len(tags)} tags, {len(', '.join(tags))} characters joined (limit 500) | {ok(len(', '.join(tags)) <= 500)} |")
q.append(f"| hashtags | {len(hashtags)} in the description, no #shorts, last {hashtags[-1]} | {ok(3 <= len(hashtags) <= 10 and '#shorts' not in hashtags and hashtags[-1] == '#bodyscope')} |")
if extra:
    q.append(f"| mp4 audio against the checked mix (independent, in code) | correlation {extra['audio_corr']:.4f} between the audio decoded from video.mp4 and build/mix.wav over {extra['audio_seconds']:.1f} s (best alignment {extra['lag_ms']:.1f} ms); length difference {extra['audio_len_diff_s']:.3f} s | {ok(extra['audio_corr'] > 0.98 and abs(extra['audio_len_diff_s']) < 0.1)} |")
    q.append(f"| every sentence is audible in the mp4 (independent, in code) | {extra['sentences_audible']} of {len(S)} sentence windows are more than 6 dB above the music-only tail ({extra['music_tail_db']:.1f} dBFS); quietest sentence {extra['quietest_sentence_db']:.1f} dBFS | {ok(extra['sentences_audible'] == len(S))} |")
amd5 = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(EP / 'video.mp4'), '-map', '0:a:0', '-c', 'copy', '-f', 'md5', '-'],
                      capture_output=True, text=True, check=True).stdout.strip().split('=')[-1]
q.append(f"| audio stream unchanged by the fact-check rebuild | md5 of the AAC packets in video.mp4 `{amd5}`; in the round-1 file (commit 3ab9b99) `{R1_AUDIO_MD5}`; {a.get('nb_frames')} packets, {float(a['duration']):.3f} s | {ok(amd5 == R1_AUDIO_MD5)} |")
q.append('')
q.append('## Strict dwell table: the 25 on-screen text items with the shortest time on screen')
q.append('Seconds each item is at 50% opacity or more (fade-in and fade-out counted). Rule: 3.0 s or more for every item.')
q.append('| readable from | to | seconds | item |')
q.append('|---|---|---|---|')
for on, off, kd, txt, s0, s1 in sorted(screen, key=lambda r: r[1] - r[0])[:25]:
    q.append(f"| {mmss(max(on, 0))} | {mmss(off)} | {off - on:.2f} | {kd}: {txt[:90]} |")
q.append('')
q.append(QC_NOTES.rstrip('\n'))
q.append('')
(EP / 'qc-report.md').write_text('\n'.join(q), encoding='utf-8')
print('script.md', (EP / 'script.md').stat().st_size, 'bytes; copy.md', (EP / 'copy.md').stat().st_size,
      '; copy-exact.json', (EP / 'copy-exact.json').stat().st_size, '; qc-report.md', (EP / 'qc-report.md').stat().st_size)
print(f'on-screen items {len(screen)}, shortest {min(r[1] - r[0] for r in screen):.2f} s, under 3 s: {len(SHORT)}')
print(f'video {dur:.3f} s {v["width"]}x{v["height"]} {size / 1e6:.2f} MB; description {dbytes} bytes; chapters {chap_len}')
