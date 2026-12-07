# BodyScope playbook

## Current playbook (v0, from the Nov 28, 2026 vidIQ study; all tentative until our own videos have data)
1. Title = one plain question. "What happens when you swallow/eat X?" is the breakout family: eleven Shorts
   over 500K views in three months, every one from a channel under 11K subscribers (top: swallow a pill, 8.0M).
2. Digestive "journey" videos lead the niche; process explainers about animals lead overall (chick in an egg
   18.6M) but we have no animal models.
3. Winners in this niche run 8-31 seconds. Our rule is 61-75 s (owner's decision, for TikTok rewards). So the
   first 3 seconds and a new visual every sentence matter even more for us. Watch average-percent-viewed.
4. Followers come slowly in this format (6.6K subs on 7M+ views for one channel). Ask for the follow at the end.
5. "Foods that cleanse/fix organ X" lists get views (12.2M, 10.3M) but are health advice. Never make them.
6. The niche is full of near-identical AI clips. Real anatomy, a real explanation, sources and a twist are our
   difference; YouTube will not monetize template content.
7. (New, 2026-12-07, tentative) Invert the standard framing of a topic rather than retelling it. Every flu
   explainer narrates the virus attacking; ours opens with "your fever and body aches are not the virus
   hurting you" and holds the answer to the second half. Costs nothing, and it is still true to the sources.
8. (New, 2026-12-07) Mix drawn diagrams with the atlas where the atlas cannot show the thing. Cells and
   viruses have no atlas model, so compose.py now has a "diagram" fx (virion, infected cell) drawn in a
   circular inset and always captioned "ILLUSTRATION". Keep real anatomy and drawings visibly different.
9. (New, 2026-12-07) Say the limit out loud when the evidence has one: "in one model", "in volunteers",
   "in mice", "still not fully explained". Put it in the SAME sentence as the number and on the label that
   carries the number (the fact-check sent back a line whose "in one model" only arrived one sentence
   later). It costs about five words per beat and it is what keeps a health Short honest; it also gives
   the video its ending (an open question), which is a better close than a summary.

## Log
- 2026-11-28: channel planned; study done (10 vidIQ credits). Free plan = 150 credits/month, 25 left until Dec 22.
- 2026-11-29: video 1 made (swallow a pill). No performance data yet.
- 2026-11-30: test video 2 (swallow gum) made; vidIQ 0 credits. Voice pauses tightened (Michael: MoneyScope voice was choppy).
- 2026-12-06: FIRST LIVE POST (YouTube only). vidIQ 0 credits. Topic: crack your knuckles (one-off; hook = doctor's one-hand 50-year experiment, result held to the end). 205 words → 70.8 s. Fact-check lessons: a hook question must not presuppose a false answer (add "if either"); one cross-sectional association ≠ effect; quote a study by its conclusion when its abstract and tables disagree. Kokoro reads "separate" (verb) as the adjective: respell "sepperate". shots.py: put several 're:' patterns in ONE regex per role (two entries break the expansion). Hands in anatomical position sit at the plate edges: frame margin ~1.9 to keep both hands in a 9:16 crop.
- 2026-12-07: Short 2 (flu: what the flu virus does inside your body; Michael's queued topic). 206 words -> 70.1 s at first build; 215 words -> 73.5 s after the fact-check fixes. vidIQ 0 credits (renews Dec 22), Metricool brand 8613814 still has no metrics on the one published video, so no new performance data; angle from the Nov 28 study + a web check. New in the pipeline: compose.py "diagram" fx (virion + infected-cell illustrations, labelled ILLUSTRATION) and a per-fx "fade_out" so two diagram fx can hand over without a blink (fade_out 0 used to divide by zero in env()). Atlas trap: the Z-Anatomy "Hypothalamus" mesh has ONE stray vertex at z=1.148, 46 cm below the organ (core z 1.604-1.624, centre 0,-0.0116,1.6139) - framing or anchoring on it zooms the camera out to the whole torso; frame on Thalamus/Pons/Midbrain and anchor with "xyz:". Kokoro reads "hypothalamus" as thal-AM-us; respell "hypothalimus". Label boxes: measure wrapped line widths before rendering (a 3-line label with a one-word last line looks broken) - max_w 640 is too narrow for a two-line label of about 20 characters per line. Fact-check lessons (independent check said FIX NEEDED, text-only rebuild with SKIP_SHOTS=1): (1) a number from one model or from volunteer studies needs that condition in the same sentence AND on its label, not in the next sentence; (2) "unexplained" is not "not fully explained" - keep the researched wording when tightening a line; (3) "each X is ..." is an absolute: flu particles are spheres or filaments, so "many"; (4) count what a drawing shows against its label (the virus showed 7 strands under "8 GENE SEGMENTS"); (5) the hedges cost about 3.4 s (9 words), so leave that much room under 75 s before the check; (6) fx are drawn in list order and a "pulse" dims everything drawn before it: list the opening pulse BEFORE the title, or the hook text sits at about 59% brightness (Dec 6 and the first Dec 7 build had this); (7) a label that gains a line or a word needs its box re-measured (one-line "MODEL: ~6 H, THEN ~5 H" needs max_w 480 and a right edge at or inside x 958). Posting (same day): YouTube scheduled for 16:00 ET, Metricool 457855225. The Dec 6 Short did publish, but Metricool reports "Could not upload video thumbnail" for it: the custom thumbnail is accepted when the post is scheduled and refused at publish time, so until the channel can take custom Shorts thumbnails YouTube picks the cover frame itself.
