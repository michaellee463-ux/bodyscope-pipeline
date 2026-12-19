# BODYSCOPE production standards

BodyScope is a faceless YouTube Shorts + TikTok channel owned by Hutch Media LLC (Michael "Hutch" Hutchison).
One idea: **what really happens inside your body**, shown on real 3D anatomy. Goal: as many views as possible
without ever posting something wrong.

BodyScope is its own channel. Never mix it with Explorer Man or MoneyScope: own repo, own Metricool brand,
own accounts (config/publish.json lists the IDs that are forbidden here).

## 1. Explain, never advise (non-negotiable)
- Explain how the body works: mechanisms, routes, numbers.
- Never: remedies, doses, diets, "foods that cleanse/fix X", diagnoses, when-to-see-a-doctor advice, product picks.
- No AI doctor or expert character. Neutral narrator only. (YouTube's July 2026 rules deny monetization to AI
  personas giving health advice and to repetitive template content.)
- Naming a drug generically to explain a mechanism is fine ("a painkiller like ibuprofen"). Telling anyone to
  take, stop or change anything is not.
- Every description and caption ends with the sources, the 3D model credit and "Not medical advice."
- pipeline/verify.py blocks common advice wording. It is a net, not the judge. You are the judge.

## 2. Topics
- One plain question per video, the kind people type or wonder: "What happens after you swallow a pill?"
- Best-performing family so far (vidIQ, Nov 2026): "What happens when you swallow/eat X?" journeys. Keep the
  recurring series "Swallowed" about twice a week; fill the rest with one-off body questions.
- Check vidIQ before choosing (see docs/DAILY_TASK_PROMPT.md) and keep learnings.md current.
- Never repeat a topic in posted.md, including near-duplicates.
- Every video its own script, shots and angle. No fill-in-the-blank reuse of a previous spec's wording.

## 3. Format
- 1080x1920, 30 fps, **61-75 seconds** (Michael's standing rule for all channels), about 200-215 spoken words
  (tight pauses since Nov 30, 2026: Michael said the voice was choppy; same fix as MoneyScope).
- Frame 1 carries the hook: the question on screen (title fx with fade_in 0) and the object entering the body.
- Sentence 1-3: the question and a twist. Middle: the journey, one organ per beat, one number per beat at most.
  End: the twist resolved in one line, then "Follow BodyScope for more."
- A new camera move or shot at least every sentence or two (use per-sentence "cam" punch-ins).
- Captions: every spoken word on screen, 2-4 words at a time (split with " | " in "caption"), key words in *stars*.
  A chunk appears when its first word is spoken: compose.py times chunks to the voice (`pipeline/align.py`
  estimate; `pipeline/caption_asr.py` measures them into `<episode>/caption_times.json` when a sherpa-onnx Whisper
  model is at hand). Only the last line may have a blank caption (" "), when the end card shows the same words.
- Labels name organs and carry the numbers. Keep them out of the top 230 px and below the caption line.

## 4. Voice (pipeline/voice.py enforces these)
- Kokoro **am_puck**, speed 1.0, one synthesis call per whole sentence. Pauses: keep the model's own comma
  pauses, ~0.12 s between sentences, ~0.25 s after hook/question/reveal; narration should flow. Model files only from the kokoro-onnx
  GitHub release (pipeline/setup.sh). Never Hugging Face.
- No digits or symbols in "say": write numbers as words. Captions use numerals.
- Questions must start with why/what/where/which/how/who/when. No yes/no or tag questions (they sound wrong).
- Read build/phonemes.txt after every narration run. Respell any word the voice gets wrong and re-run.

## 5. Visuals
- Real anatomy from the Z-Anatomy atlas, rendered headless in Blender (pipeline/shots.py): x-ray skeleton,
  coloured organs, see-through walls where something travels inside, a glow layer for the organ in focus.
- Motion is added in 2D (pipeline/compose.py): camera moves, the travelling object, particle streams,
  ripples, labels, captions. Paths follow the real centre lines of the organs.
- **Never use the atlas kidney or inner-ear models** (non-commercial licences). Kidneys are shown with the
  "bean" light of the spot fx at the top of the ureters; the pipeline rejects those object names.
- Anatomy on screen must match the narration at that moment. If a structure is schematic (for example the
  villi inset or the kidney lights), keep it clearly stylised.
- Always open build/contact.jpg and look at it before posting. Check: left/right correct (the body's left is
  on the viewer's right in front views), labels on the right organ, nothing cut off, captions readable.

## 6. Accuracy
- Every factual claim goes in spec.json "facts" with a source you opened yourself in this run, its URL and the
  exact quote. Prefer: PubMed (connector), Merck/MSD Manual Professional, StatPearls, NIH institute pages
  (NIDDK, NHLBI, NINDS...), standard physiology texts, peer-reviewed papers. No blogs, no wikis, no AI summaries.
- If a source page shows a browser check or CAPTCHA, do not try to get past it. Use another primary source.
- Derived numbers are computed in "calc" (verify.py evaluates them). Never by hand.
- Where science is unsettled, say so in plain words ("the leading explanation is...").
- Old textbook numbers get checked against current literature (example: gut surface is about 32 m2, not a
  tennis court; Helander & Fandriks 2014).
- Cut anything you cannot verify. After the build, an independent fact-check by an agent that has not seen
  your work. Fix what it finds before posting.
- Lessons from episode 1's fact-check (it caught all of these):
  - If the script names an example drug or food, every general statement must also be true for that example
    (ibuprofen is NOT mostly destroyed on first pass; say "for many drugs").
  - State the condition a number depends on ("at rest").
  - Do not say "the chemicals behind X" when they are only some of the chemicals involved.
  - A label's pointer must land on the organ it names as seen in that frame, not on something in front of it.
  - A stylised stand-in still needs true size and position (a kidney is 10-12 cm, about T12 to L3).
  - Words and picture must match (do not say "tablet" over a capsule).

## 7. Licences and credit
- 3D models: Z-Anatomy (CC BY-SA 4.0), built on BodyParts3D (CC BY-SA 2.1 Japan). Michael accepted the
  share-alike terms on Nov 28, 2026: BodyScope videos are released under CC BY-SA 4.0.
- Every YouTube description carries, word for word:
  "3D models: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), based on BodyParts3D, The Database
  Center for Life Science (CC BY-SA 2.1 Japan). This video is shared under CC BY-SA 4.0."
- The end card shows "3D models: Z-Anatomy / BodyParts3D · CC BY-SA 4.0".
- Font: Archivo Black (SIL OFL). Music: generated by pipeline/audio.py.

## 8. Upload copy
- YouTube title: the question, 1-2 emoji, under 100 characters. Put the twist after the question if it fits.
- Description: the story with the key numbers, a comment question, 10 hashtags (first #shorts, last
  #bodyscope), "Sources:" list, the model credit, "Education only. Not medical advice."
- Pinned comment: one simple question.
- TikTok caption: hook, comment question, then
  `▶ More inside-the-body science on YouTube: search "BodyScope" 🫀`, hashtags (no #shorts; include
  #sciencetok #learnontiktok #bodyscope), short credit, "Not medical advice."
- Thumbnail: 1080x1920 from pipeline/thumbnail.py, 2-4 huge words.

## 9. Posting
- Only through Metricool, only the BodyScope brand in config/publish.json, 4:00 PM America/New_York, as two
  posts: YouTube Short and TikTok. Media from commit-pinned raw.githubusercontent.com links (never /main/).
- Nothing posts until config/publish.json has a real brand_id and "live": true.
