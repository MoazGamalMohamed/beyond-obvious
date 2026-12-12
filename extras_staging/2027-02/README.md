# February 2027 extras (staged for daily-ops)

Built by the "Build 6-7s shorts and IZ motivational lane" thread on 2026-12-12. Every clip is final (1080x1920,
about -14 LUFS, captions, sources and first comments in the manifests). Same flow as January (PR 124): copy each
file into the brand's video folder under its code, add the schedule entries from the manifest, post the
`first_comment` (pin it where the platform allows), and verify each post goes live on its day.

| Folder | Lane | Count | Codes | Slot (UTC) | Manifest |
|---|---|---|---|---|---|
| BO/ | ultra-short (6-7 s) | 8 | BO-E22..E29 | 17:00, Tue + Sat, Feb 2 - Feb 27 (no Fridays: BO film teaser) | BO/manifest_february.json |
| IZ/ (IZ-U-*) | ultra-short (sung chorus, 4-7.5 s loop) | 8 | IZ-E35..E42 | 18:15, Thu + Sat, Feb 4 - Feb 27 (no Wednesdays: IZ long-form) | IZ/manifest_february.json |
| WL/ | ultra-short (neon look, 6.5-7.5 s loop) + cover jpg | 8 | WL-E22..E29 | 18:00, Tue + Fri, Feb 2 - Feb 26 (no Sundays: WL long-form) | WL/manifest_february.json |
| IZ/ (IZ-MOT*) | motivational song (58 s) + cover jpg | 4 | IZ-E43..E46 | 22:00, Sundays Feb 7, 14, 21, 28 | IZ/manifest_motivational_february.json |

Platforms for every entry: YouTube, Instagram, Facebook, TikTok, Threads. Not made for kids.

New from February (moaz, Dec 8): a ~1.5 s follow nudge after the payoff, `first_comment` = a question (never a
link), and the clean-audio mix checked by `audio_qa_micro.py` on every final file (`*.audioqa.json`, all pass).

What If Lab February ultras are the first batch in the new neon look moaz approved on Dec 12 ("what if lab perfect"):
faceless Watt on a midnight-blue stage, to-scale line art, Kokoro am_michael voice, a synthesised score (no stock music,
so no music credit in the captions). Frame 0 is the cover; `*_cover.jpg` is that frame.

IZ Sunday songs (IZ-E43..E46): Your Own Pace (Feb 7), Be Kind to You (Feb 14, Valentine's), Rest, Then Rise (Feb 21),
Lift Someone Up (Feb 28). Same locked treatment as January (no characters, no takeaway card, public-domain NASA imagery),
plus the February growth rules: "Next Sunday: <title>" after the last sung line and a question as `first_comment`.
Each song was checked line by line (vocals separated, then transcribed) so every lyric line is actually sung. Covers:
frame 0 for 09/11/12; for Be Kind to You the vocal starts at 0 s, so its cover is a designed still (frame-0 picture +
title, `extras_engines/motivational/feb/song_cover.py`). Fi Sabil February ultras (FS-U09..U16) are voiced on the Fi Sabil
branch and stay unpublished while FS is on hold.

Rebuild: BO = `extras_engines/bo/bo_micro_20..23.py` and `bo_micro_25..28.py` (bo_nb.py + bo_micro_kit.py + bo_draw.py);
IZ = `extras_engines/iz/iz_micro.py IZ/_source/<IZ0NN>` + the episode's `songs_idiomzoo_v2/<slug>.wav` as master.wav.
WL = `extras_engines/wl_neon/ultras/wlu_02..09.py` (system python3 with skia-python + kokoro-onnx; Whisper word times in a
faster-whisper venv; `MICRO_TESTS=extras_engines` for the audio gate): `voice`, then `sheet out.png` (look at it), then
`render out.mp4`. Method and lessons: `extras_engines/wl_neon/WL_NEON_METHOD.md`.
Songs = `extras_engines/motivational/IZ90N/` (film.json, words.json, song.m4a) rendered with `extras_engines/iz_motivational_photo.py`;
takes from `.github/workflows/generate_iz_cpu_takes.yml` (song specs `songsrc_idiomzoo/IZ-909..912.json`), picked with
`motivational/feb/check.sh`, mastered with `master.sh`, shots in `films.py`, render with `render_one.sh`.
