# bodyscope-pipeline

Cloud pipeline and episodes for **BodyScope**: 61-75 second Shorts that answer one question about what
really happens inside your body, on real 3D anatomy. A Hutch Media LLC channel. Runs headless on a small
cloud box; no desktop needed.

## How a video is made
`bash pipeline/setup.sh` once per machine, then `bash pipeline/run.sh episodes/<slug>`:

| Step | Script | What it does |
|---|---|---|
| 1 | `verify.py` | lints `spec.json`: structure, sources, no-advice wording, licence rule, upload copy |
| 2 | `voice.py` | Kokoro am_puck narration, one call per sentence, timings |
| 3 | `audio.py` | music bed, mix, loudness and length checks (61-75 s) |
| 4 | `shots.py` (Blender) | appends only the needed organs from the atlas and renders one plate per shot |
| 5 | `compose.py` | camera moves, travelling object, particles, labels, captions; encodes `video.mp4` |
| 6 | `finalize.py` | checks the MP4 |
| 7 | `thumbnail.py` | `thumbnail.jpg` |

Also in `pipeline/`: `narration_qc.py` (run.sh step 6b: no sentence cut off, captions match the voice), `align.py`
(word and caption-chunk times estimated from the narration audio; used by `compose.py` and `narration_qc.py`) and
`caption_asr.py` (optional, not in run.sh: measures the caption-chunk starts with a speech recogniser and writes
`episodes/<slug>/caption_times.json`, which `compose.py` prefers to the estimate).

Everything about an episode lives in `episodes/<slug>/spec.json`. The rules are in
`docs/PRODUCTION_STANDARDS.md`; the daily task's instructions are in `docs/DAILY_TASK_PROMPT.md`.
`posted.md` is the list of topics already used (never repeat one). `learnings.md` is the playbook.

## 3D atlas
The anatomy comes from [Z-Anatomy](https://github.com/Z-Anatomy/The-blend) (CC BY-SA 4.0), which is built on
BodyParts3D (CC BY-SA 2.1 Japan). `setup.sh` fetches it at a pinned commit; it is not stored here.
Look names up with `pipeline/atlas_find.py`. The kidney and inner-ear models in the atlas are
non-commercial and are never used.

## Licence
See `LICENSE.md`. Videos, thumbnails and renders: CC BY-SA 4.0.
