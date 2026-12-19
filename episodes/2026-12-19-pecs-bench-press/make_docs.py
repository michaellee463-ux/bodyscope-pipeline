"""Writes script.md, word_times.tsv, phonemes.txt and copy.md for this episode from spec.json and the build/
files (timings.json, word_times.tsv, phonemes.txt, narration_qc.json), so the documents always match the build.

Run from the repo root, after make_spec.py and (for narration changes) a pipeline run:
    python3 episodes/2026-12-19-pecs-bench-press/make_docs.py
Edit copy text in make_spec.py, never in copy.md. The viral-critic review at the end of copy.md is CRITIC below.
"""
import json, re, shutil
from pathlib import Path

CRITIC = r'''## Viral-critic review (strict; done on the script and the first preview, before the final build)
- Hook (0-5.1 s): frame 0 already shows the question "DO PECS GROW BY TEARING?" over both pecs. The first line
  states the common gym belief (3.4 s), the second breaks it ("Only half of that holds up", 5.1 s) and
  "WHICH HALF?" opens the loop. Verdict: strong, and it does not call the viewer wrong.
- Weakest stretch: 5.3-13.8 s, the anatomy (two heads, one attachment; 8.5 s). Kept, because it is the part of
  the topic Michael asked for ("specifically the pecs") and it is what the 3D atlas is for. Mitigations: each
  label lands on its spoken word (0.8 s and 3.0 s into the sentence), light runs along the fibers from origin to
  arm, the camera moves. The three Shorts with data are watched for 24-30 s on average, so the first number
  (about 80% against a third, 17.3-25.4 s) is placed inside that window.
- Pacing: 13 visual states for the 13 sentences after the hook pair; inside the long sentences something
  arrives every 1.5-3 s (bars fill on their spoken numbers, discs smear, cells arrive, chips appear). Longest
  sentence 8.1 s.
- Payoff: the turn is the 10-week table at 45.7 s (damage HIGHEST / protein building tracks growth? NO), the
  answer to "which half?" comes at 57.2 s ("So the damage is real, but probably not what makes your pecs
  grow"), and the ending is an open question ("still debated") rather than a summary (playbook item 9).
- Comment trigger: a one-word YES/NO prompt on screen for the last ~5 s, repeated in the pinned comment (this
  video's labelled test). No share bait, no advice hook.
- Title: the search phrase first ("What Does Bench Press Do to Your Pecs?"), the twist second ("Tearing Probably
  Isn't Why They Grow"); the hedge "Probably" stays in the title. Cover: five huge words over the two-colour pecs.
- Honesty costs accepted (about 17 words): "In untrained men doing arm curls", "sampled fibers", "In rats", "ten
  men's thigh muscles", "probably", "still debated". Each one is also on the label that carries the number.
- Fixed after the review and the first preview:
  1. The first narration ran 71.5 s (73.1 s video), too close to the 75 s limit to leave room for fact-check
     fixes: cut to 197 words (70.0 s narration, 71.6 s video).
  2. The bench panel stayed on screen under the bars panel (its bar-hold parameter was named `hold`, which
     compose.py reads as "keep until the end of the shot group"): renamed to `rep_hold`.
  3. The two bars now fill when their numbers are spoken (2.4 s and 6.3 s into the sentence), not at its start.
  4. Label times were set from the word times (clavicular at 0.8 s, sternocostal at 3.0 s).
  5. Wording made to match the sources: "8 UNTRAINED ADULTS" -> "8 UNTRAINED VOLUNTEERS"; the protein panel
     title now reads "NEW PROTEIN: AT FIRST, LIKELY FOR REPAIR"; the drawing shows 2 satellite cells becoming 4
     (was 1 becoming 4); the rat 6.9-fold figure moved from the panel to the description, where it has room
     for its conditions.
  6. A caption chunk that wrapped to three lines next to the panel was split ("called" / "satellite cells").
  7. Kokoro read "tears" as "teers": respelled "tares" for the voice only.
'''

EP = Path(__file__).resolve().parent
B = EP / 'build'
spec = json.loads((EP / 'spec.json').read_text())
T = json.loads((B / 'timings.json').read_text())
NQ = json.loads((B / 'narration_qc.json').read_text())
S = spec['sentences']
M = spec['metadata']
ts = T['sentences']
assert len(ts) == len(S)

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

def kind(s):
    return (s.get('kind') or 'normal')

# ---------------------------------------------------------------- script.md
out = []
out.append('# Script with timings and phonemes - BodyScope Short, 2026-12-19 (pecs + bench press)\n')
out.append(f'Voice: Kokoro `am_puck`, speed 1.0, model files from the kokoro-onnx GitHub release (fetched by `pipeline/setup.sh`).')
out.append(f'{len(S)} sentences, {nwords} spoken words. Narration ends at {LAST:.3f} s; the video is {VIDEO_S:.3f} s '
           f'({VIDEO_S - LAST:.2f} s of music tail after the last word).')
out.append('Sentence start/end times are exact (they are where `pipeline/voice.py` placed each clip: `build/timings.json`).')
out.append('Word times are ESTIMATES from `pipeline/narration_qc.py` (Kokoro returns no word timings: voiced regions are found')
out.append('from the audio energy and each word gets a share in proportion to its phoneme count). The full table is')
out.append('`word_times.tsv` next to this file (copied from the gitignored `build/`), and `phonemes.txt` is the raw phoneme dump.')
out.append('"say" is shown only where the text sent to the voice differs from the caption spelling.\n')
out.append('| # | kind | shot | start s | end s | length s | words | pause after s |')
out.append('|---|---|---|---|---|---|---|---|')
for i, (s, t) in enumerate(zip(S, ts)):
    out.append(f"| {i} | {kind(s)} | {s['shot']} | {t['start']:.3f} | {t['end']:.3f} | {t['end'] - t['start']:.2f} | {len(wt[i])} | {t['pause_after']:.2f} |")
out.append('')
for i, (s, t) in enumerate(zip(S, ts)):
    out.append(f"## {i}. [{kind(s)}] {t['start']:.2f}-{t['end']:.2f} s")
    out.append(f"Text: {s['text']}")
    if s.get('say') and s['say'] != s['text']:
        out.append(f"Say (sent to the voice): {s['say']}")
    out.append(f"Captions: {s['caption']}")
    assert ph[i][0] == (s.get('say') or s['text']), (i, ph[i][0])
    out.append(f"Phonemes: `{ph[i][1]}`")
    out.append('Word times (start-end, s): ' + ' · '.join(f"{w} {a:.2f}-{b:.2f}" for w, a, b in wt[i]))
    q = NQ['sentences'][i]
    out.append(f"Cut-off check: last word \"{q['last_word']}\" ends about {q['last_word_end_est']:.3f} s, clip ends {q['end']:.3f} s; "
               f"tail level {q['tail_db']} dB under the clip's loudest 50 ms; captions match the spoken words: {q['captions_match']}.")
    out.append('')
out.append('## Voice respellings (spec.json `voice_lex`)')
for k, v in spec['voice_lex'].items():
    out.append(f'- "{k}" -> {v}. Captions and copy keep the normal spelling.')
out.append('')
(EP / 'script.md').write_text('\n'.join(out), encoding='utf-8')
shutil.copyfile(B / 'word_times.tsv', EP / 'word_times.tsv')
shutil.copyfile(B / 'phonemes.txt', EP / 'phonemes.txt')

# ---------------------------------------------------------------- on-screen text list
def t_abs(span, t0=0.0):
    a = ts[span[0]]['start'] + (t0 or 0.0)
    b = ts[span[1] + 1]['start'] if span[1] + 1 < len(ts) else VIDEO_S
    return a, b

def clean(x):
    return x.replace('\n', ' / ').replace('*', '')

screen = []
for fx in spec['fx']:
    ty = fx['type']
    sp = fx.get('span')
    if ty in ('title', 'bigtext', 'label', 'endcard'):
        a, b = t_abs(sp, fx.get('t0'))
        screen.append((a, b, ty, clean(fx['text'])))
    elif ty == 'panel':
        a, b = t_abs(sp)
        parts = [f"panel \"{fx['kind']}\" titled \"{clean(fx.get('title', ''))}\""]
        tag = fx.get('tag')
        parts.append('tag "' + (clean(tag) if tag is not None else 'ILLUSTRATION') + '"' if tag != '' else 'no tag (the title carries ILLUSTRATION)')
        for bar in fx.get('bars', []):
            parts.append(f"bar \"{bar['label']} {bar['text']}\" (fills {bar['at']:.1f} s in)")
        if fx.get('note'):
            parts.append(f"note \"{fx['note']}\"")
        for lab in fx.get('labels', []):
            parts.append(f"label \"{clean(lab['text'])}\" (+{lab.get('after', 0):.1f} s)")
        if fx.get('rows'):
            cols = fx.get('cols', ['WEEK 1', 'WEEK 3', 'WEEK 10'])
            for r in fx['rows']:
                parts.append(f"row \"{clean(r['label'])}\": " + ' / '.join(f"{c} {cell[0]}" for c, cell in zip(cols, r['cells'])))
            parts.append('highlighted column(s): ' + ', '.join(cols[k] for k in fx['focus']))
        if fx['kind'] == 'bench':
            parts.append('drawn chips "BAR DOWN / PECS LENGTHEN" and "BAR UP / PECS SHORTEN"')
        if fx['kind'] == 'sarcomere' and fx.get('mode') == 'damage':
            parts.append('drawn marks "Z-DISC" and "Z-DISCS SMEARED"')
        screen.append((a, b, 'panel', '; '.join(parts)))
screen.sort(key=lambda r: r[0])

# ---------------------------------------------------------------- copy.md
desc = M['description']
tags = M['youtube_tags']
hashtags = M['hashtags']
title = M['youtube_title']
c = []
c.append('# Upload copy - BodyScope Short, 2026-12-19\n')
c.append(f'Episode: `episodes/2026-12-19-pecs-bench-press` - video.mp4 ({VIDEO_S:.2f} s, 1080x1920), thumbnail.jpg (1080x1920)')
c.append('Topic (Michael\'s queue, first line under "## Shorts"): a shorter video about specifically the pecs and what happens')
c.append('during a bench press to muscles tearing and then getting biult back up')
c.append('Angle: "bench press tears your pecs so they grow back bigger" is half right. The disruption inside the fibers is')
c.append('real and measured (mostly after the lowering half of a lift), but in the one study that followed damage, protein')
c.append('building and growth in the same men for ten weeks, damage was highest when protein building did NOT track growth.')
c.append('The answer to "which half?" is held to the last quarter, and the video ends on what is still debated.')
c.append('Platform: YouTube only (Metricool brand 8613814, posting is a later step). Nothing has been scheduled from here.\n')
c.append(spec['using_vidiq'] + '\n')
c.append('Test for this video (one, labelled; logged in learnings.md): a one-word comment prompt ON SCREEN for the last ~5 s')
c.append('("WERE YOU TOLD IT WAS TEARING? / COMMENT YES OR NO"), repeated as the pinned comment and as the last line of the')
c.append('description. No earlier BodyScope video had an on-screen comment prompt, and none has a comment yet.\n')
c.append(f'## YouTube title ({len(title)} characters)')
c.append(title + '\n')
c.append(f'## YouTube description ({len(desc):,} characters, {len(desc.encode("utf-8")):,} UTF-8 bytes; YouTube stops at 5,000)')
c.append(desc + '\n')
c.append(f'## Hashtags (in the description, exactly {len(hashtags)}, first #shorts, last #bodyscope)')
c.append(' '.join(hashtags) + '\n')
c.append(f'## YouTube tags ({len(tags)} tags, {len(", ".join(tags))} characters joined)')
c.append(json.dumps(tags, indent=1, ensure_ascii=False) + '\n')
c.append('## Pinned comment')
c.append(M['pinned_comment'] + '\n')
c.append('## Cover (thumbnail.jpg, 1080x1920 JPEG)')
th = spec['thumbnail']
c.append(f"Text: \"{th['top']}\" (top) and \"{clean(th['bottom'])}\" (bottom, highlighted), over the front view of both pecs from the")
c.append('Z-Anatomy atlas: clavicular heads orange, sternocostal heads red.\n')
c.append('## TikTok caption (BodyScope has no TikTok account and nothing is posted there; kept because verify.py needs the field)')
c.append(M['tiktok_caption'] + '\n')
c.append('## Narration script (am_puck, Kokoro, speed 1.0; "tares" is a respelling for the voice only)')
for i, s in enumerate(S):
    c.append(f"{i:2d}. [{kind(s):8s}] {ts[i]['start']:6.2f}-{ts[i]['end']:5.2f} s  {s['text']}")
c.append('\nWord-level timings and per-sentence cut-off checks: `script.md` and `word_times.tsv` in this folder.\n')
c.append('## On-screen captions')
for i, s in enumerate(S):
    c.append(f"{i:2d}. {s['caption']}")
c.append('')
c.append('## Other on-screen text, in order (for the fact-check; times are when each item appears and when its scene ends)')
for a, b, ty, txt in screen:
    c.append(f'- {a:5.1f}-{b:4.1f} s  {ty}: {txt}')
c.append('- every frame: BODYSCOPE watermark; end card credit "3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0"')
c.append('')
c.append('## Phonemes (am_puck, en-us, read from build/phonemes.txt - build/ is gitignored; copy in phonemes.txt)')
c.append('```')
c.append((B / 'phonemes.txt').read_text().rstrip('\n'))
c.append('```')
c.append('Only fix needed: line 0 is spoken from the respelling "tares" (tˈɛɹz). The correct spelling made am_puck say')
c.append('"teers" (the crying kind). Captions show "tears".\n')
(EP / 'copy.md').write_text('\n'.join(c) + CRITIC, encoding='utf-8')
print('script.md', (EP / 'script.md').stat().st_size, 'bytes; copy.md', (EP / 'copy.md').stat().st_size)
print('\n'.join(f'{a:5.1f}-{b:4.1f} {ty}: {txt[:150]}' for a, b, ty, txt in screen))
