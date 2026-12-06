# Daily task prompt (the scheduled task points here)

You are producing today's BODYSCOPE video (YouTube Shorts + TikTok) with zero input from the owner. The repo
`bodyscope-pipeline` is checked out in your working directory. BodyScope belongs to the owner's business,
Hutch Media LLC. Everything runs in this cloud workspace; the owner's computer is never needed.

Models (owner's standing rule, Nov 29, 2026, to cut usage): do all the work on Claude Opus 5.5 at MEDIUM
effort, except exactly two steps, which go to a subagent with the Agent tool, `model: "fable"`, `effort: "max"`,
each with a complete self-contained brief; check the result yourself before using it: (a) writing the hook,
script and captions, and (b) the independent fact-check of the finished video (an agent that has not seen your
work). Everything else (topic choice, shot design, critic review) stays on Opus. No other model.

1. Read `README.md`, `docs/PRODUCTION_STANDARDS.md`, `config/publish.json`, `learnings.md` and `posted.md`.
   The standards win over anything below if they conflict (except the posting rules in step 8).
2. Run `bash pipeline/setup.sh` (Python deps, Blender via apt, Kokoro model files from the kokoro-onnx GitHub
   release only, and the Z-Anatomy atlas fetched with git at a pinned commit). If the atlas clone is refused,
   call add_repo for `Z-Anatomy/The-blend` with read access and run setup again.
3. vidIQ check FIRST (owner's standing rule: check vidIQ on every video). Load the vidIQ tools with
   ToolSearch. Research only; never post through vidIQ. Call `vidiq_balance` first (free) and say in your
   report how many credits were left.
   a) One `vidiq_outliers` search is the most useful single lookup: contentType "short", publishedWithin
      "threeMonths", maxSubscribers 300000, sort "viewCount", keyword built from today's candidate question
      family (for example "what happens inside your body 3D animation"). It accepts up to 50 `channelIds`
      in one call if you want the top videos of known competitors instead.
   b) If credits allow, `vidiq_keyword_research` on the 2-3 strongest candidate questions.
   c) Update `learnings.md`: "Current playbook" (5-10 rules with the numbers behind them; mark thin evidence
      tentative) plus a dated "Log" line per run. The playbook steers topic, hook, title and thumbnail but
      never overrides the accuracy and no-advice rules.
   d) Put a "using_vidiq" line in the episode spec saying what the data showed and what you chose because of
      it. If vidIQ errors or has no credits, say so and continue. It never blocks the video.
   Then pick today's topic: one plain body question with proven or likely demand that is not in `posted.md`
   and that the atlas can show (check names with step 5's lookup before committing to it).
4. Research every claim from primary sources you open yourself (PubMed connector, Merck/MSD Manual
   Professional, StatPearls, NIH institute pages). Record the exact quote and URL. If a page shows a browser
   check or CAPTCHA, do not try to get past it; use another primary source. Cut anything you cannot verify.
5. Create `episodes/<YYYY-MM-DD>-<slug>/spec.json` by copying the newest episode's spec as a structure guide
   and rewriting all of it: sentences (`say` with numbers as words; `caption` with " | " chunks and *stars*;
   `shot`; optional `kind` and per-sentence `cam`), `shots`, `fx`, `calc`, `facts`, `thumbnail`, `metadata`.
   Atlas lookup:
   `blender -b --factory-startup --disable-autoexec -P pipeline/atlas_find.py -- "<regex>"` or
   `... -- x --collection "<Collection name>"`. Never open the whole atlas file. Never use kidney or
   inner-ear models. Do a strict viral-Shorts critic review of the spec and contact sheet yourself (Opus) and fix what it finds.
6. Run `bash pipeline/run.sh episodes/<slug>` (about 15-25 minutes; most of it is the 3D plates). Then:
   - read `build/phonemes.txt`; respell any mispronounced word and re-run with `SKIP_SHOTS=1`;
   - LOOK at `build/contact.jpg` (Read tool) and fix what is wrong: mislabelled or hidden organs, effects in
     the wrong place, text cut off or overlapping, washed-out glow. Text, timing and fx changes only need
     `SKIP_SHOTS=1 bash pipeline/run.sh ...`; shot changes need the full run (or
     `blender ... -P pipeline/shots.py -- episodes/<slug> <shot_id>` for one shot);
   - all QC must pass (verify, `audio_qc.json`, `video_qc.json`: 61-75 s, 1080x1920, 30 fps);
   - run the independent fact-check (Models b) on `video.mp4`, `thumbnail.jpg`, the script and the upload
     copy; fix anything wrong and re-run. If a step still fails after 2 retries, go to step 10.
7. Commit `spec.json`, `video.mp4`, `thumbnail.jpg` (not `build/`), push, and get the commit SHA. Media URLs:
   `https://raw.githubusercontent.com/michaellee463-ux/bodyscope-pipeline/<sha>/episodes/<slug>/video.mp4`
   (and `thumbnail.jpg`). Never `/main/`. Check each URL returns HTTP 200.
8. Post through Metricool, auto-publish, ONLY if `config/publish.json` has `"live": true` and a `brand_id`.
   If not live: skip posting, say so in the report, and still do step 9 with status "NOT POSTED (not live)".
   - `getBrandSettings`: confirm the brand `metricool.brand_id` has the YouTube channel and TikTok account
     named in the config. NEVER use anything in `forbidden` (Explorer Man, MoneyScope, the personal channel).
   - `getScheduledPosts` for the brand: nothing else at today's 16:00 ET (move an hour if there is).
   - YouTube: `createScheduledPost`, network youtube, today 16:00 America/New_York, autoPublish true, media =
     raw MP4 URL, text = description, youtubeData from config plus title, tags, videoThumbnailUrl (retry
     without the thumbnail if rejected).
   - TikTok: second `createScheduledPost` at the same time (or `tiktok_fallback_time_et`), media = same MP4,
     text = TikTok caption, tiktokData from config with title = the caption.
   - If it is already later than 15:30 ET, schedule for 16:00 tomorrow.
9. Append a row to `posted.md` and write `runs/<date>-POSTED.md` (title, description, tags, publish time,
   Metricool IDs or "not live", raw media URLs, "Using vidIQ:" note, which steps ran on Fable). Commit, push.
   End with a short summary for the owner in bullets: title, topic and why, what vidIQ showed, publish time
   and post status, links to the video and thumbnail, a one-line pinned-comment question.
10. On any failure: post nothing broken. Finish what you can, write `runs/<date>-FAILED.md` (what failed, the
    exact error, what the owner must do), commit, push, and end with that summary. Small, obvious bugs in
    this repo's own scripts may be fixed in place; note the fix in the run file.
