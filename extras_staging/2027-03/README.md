# March 2027 extras (staged for daily-ops)

Built by the "Build 6-7s shorts and IZ motivational lane" thread on 2026-12-14. Every clip is final (1080x1920,
-14 LUFS, captions, sources and first comments in the manifests). Same flow as February (PRs 143/144): copy each
file into the brand's video folder under its code, add the schedule entries from the manifest, post the
`first_comment` (pin it where the platform allows), and verify each post goes live on its day.

| Folder | Lane | Count | Codes | Slot (UTC) | Manifest |
|---|---|---|---|---|---|
| BO/ | ultra-short (6-8 s) | 9 | BO-E30..E38 | 17:00, Tue + Sat, Mar 2 - Mar 30 (no Fridays: BO film teaser) | BO/manifest_march.json |
| IZ/ (IZ-U-*) | ultra-short (sung chorus, 4-7.5 s loop) | 8 | IZ-E47..E54 | 18:15, Thu + Sat, Mar 4 - Mar 27 (no Wednesdays: IZ long-form) | IZ/manifest_march.json |
| WL/ | ultra-short (neon look, 5.5-7 s loop) + cover jpg | 9 | WL-E30..E38 | 18:00, Tue + Fri, Mar 2 - Mar 30 (no Sundays: WL long-form) | WL/manifest_march.json |
| IZ/ (IZ-MOT*) | motivational song (58 s) + cover jpg | 4 | IZ-E55..E58 | 22:00, Sundays Mar 7, 14, 21, 28 | IZ/manifest_motivational_march.json (follows in a second commit) |

Platforms for every entry: YouTube, Instagram, Facebook, TikTok, Threads. Not made for kids.

Same growth rules as February (moaz, Dec 8; reconfirmed Dec 14 "smartly add follow or subscribe"): a ~1.5 s follow
nudge right after the payoff that gives a reason ("New weird fact every day", "A new What If every day", "New idiom
every day"), clearing before the loop restarts; `first_comment` = a question, never a link; clean-audio mix checked by
`audio_qa_micro.py` on every final file (`*.audioqa.json`, all pass).

Topics: every pick was checked by meaning (several word stems) against all captions in schedule*.json on main
(BO, WL, IZ) and the staged February manifests. No fact repeats on any brand. IZ ultras only reuse episodes that
aired before the ultra's date (`source_aired` in the manifest).

What changed since February:
- IZ: long meanings ("be upset about something you can't change") ran off both edges of the frame; the "= meaning"
  card now wraps onto two balanced lines (`iz_micro.py`, `meaning_lines`).
- WL: six clips came out of the kit 1-1.5 LU quiet; they were brought to -14 LUFS with `wl_neon/ultras/relevel.sh`
  (audio only, video stream copied) and re-gated. Lessons are in `wl_neon/WL_NEON_METHOD.md` ("Raising the bar").

Rebuild: BO = `extras_engines/bo/bo_micro_29..37.py` (bo_nb.py + bo_micro_kit.py + bo_draw.py; `BO_ROOT` = the studio
folder, `BO_WORK` = scratch; modes `tl`, `frame t1,t2 out.png`, `after out.mp4`).
IZ = `extras_engines/iz/iz_micro.py IZ/_source/<IZ0NN> out.mp4` (run from the repo's iz_render/, with
`IZ_RENDER_KIT=<repo>/iz_render/kit`) + the episode's `songs_idiomzoo_v2/<slug>.wav` copied in as master.wav.
WL = `extras_engines/wl_neon/ultras/wlu_10..18.py` (system python3 with skia-python + kokoro-onnx): `voice`, then
`sheet out.png` (look at it), then `render out.mp4` (ends with the audio gate); check `lufs` in the .audioqa.json.
