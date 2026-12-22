# April 2027 extras (staged for daily-ops)

Built by the "Build 6-7s shorts and IZ motivational lane" thread on 2026-12-21 (moaz, Dec 21: "get all channels
April videos ready ... don't mix them up, raise the quality bar and don't repeat any mistakes"). Every clip is final
(1080x1920, 60 fps, -14 LUFS, captions, sources and first comments in the manifests). Same flow as February and
March: copy each file into the brand's video folder under its code, add the schedule entries from the manifest,
post the `first_comment` (pin it where the platform allows), and verify each post goes live on its day.
One brand and one lane per PR. Nothing already scheduled before April moves.

| Folder | Lane | Count | Codes | Slot (UTC) | Manifest |
|---|---|---|---|---|---|
| BO/ | ultra-short (6.8-8 s) | 8 | BO-E39..E46 | 17:00, Tue + Sat, Apr 3 - Apr 27 (no Fridays: BO film teaser) | BO/manifest_april.json |
| WL/ | ultra-short (neon look, 7.2-8.5 s loop) + cover jpg | 9 | WL-E39..E47 | 18:00, Tue + Fri, Apr 2 - Apr 30 (no Sundays: WL long-form) | WL/manifest_april.json |
| IZ/ (IZ-U-*) | ultra-short (sung explain verse, 4.5-5.6 s loop) | 9 | IZ-E59..E67 | 18:15, Thu + Sat, Apr 1 - Apr 29 (no Wednesdays: IZ long-form) | IZ/manifest_april.json |
| IZ/ (IZ-MOT*) | motivational song (58 s) + cover jpg | 4 | IZ-E68..E71 | 22:00, Sundays Apr 4, 11, 18, 25 | IZ/manifest_motivational_april.json |

Platforms for every entry: YouTube, Instagram, Facebook, TikTok, Threads. Not made for kids.

Growth rules (moaz, Dec 8; reconfirmed Dec 14): a ~1.5 s follow nudge right after the payoff that gives a reason or
opens a loop to the next episode, clearing before the loop restarts; `first_comment` = a question. Study rule
(moaz, Dec 21): a clip built on one published study adds a blank line and "📄 The study: https://doi.org/..." under
the question (9 BO/WL ultras; each DOI checked on Crossref and at doi.org); every other clip keeps the question only;
clean-audio mix checked by `audio_qa_micro.py` on every final file (`*.audioqa.json`, all pass).

Topics: every pick was checked by meaning (several word stems) against all captions in schedule*.json on main
(BO, WL, IZ, FS), every staged manifest through March and the other April slates. No fact or idiom repeats on any
brand. IZ ultras only reuse episodes that aired before the ultra's date (`source_aired` in the manifest).
Each title names one concrete fact (or the idiom) and holds back the answer.

How each file was checked: frame 0 at full size as the cover, then a frame every 0.7-1.5 s at full size (text cut
off at an edge, text on text, text over a face, a scene flash at the loop point); every on-screen word read for
spelling; BO equations through `bo_eqqa.py` (real LaTeX, all pass); WL narration pace counted by hand (160-175
words a minute); IZ sung lines checked on the separated vocal track; the audio gate on the final mp4.

What changed since March:
- IZ: the Feb-Mar source episodes are kid-rap songs whose chorus only shouts the phrase, so the ultra now loops
  Kiki's two-line explain verse ("Nope, it means ..."), the part that sings the meaning (`IZ_WINDOW=explain`).
  The loop end is measured on the demucs vocal stem (`IZ_TB`, seconds after Kiki's first word) so no word is cut
  and no payoff word leaks in. About 4 in 10 verses had a blurred or wrong word (Whisper medium.en on the vocal
  stem: "safer" heard as "safe firm", "there's harm" as "best harm", "sweet talk" as "sweet tuck", ...); those
  episodes were dropped, not used.
- IZ frame check caught three things the old engine did, all fixed in `iz_micro.py` before the final render: the
  engine holds a sung line 0.3 s after it ends, so frame 0 showed the previous line's caption and Bruno's mouth moved
  to Kiki's voice (the window now only knows the explain lines, and a new line takes over as soon as it starts); the
  first explain shot ("top") pushed both characters down under the caption bar (now the wide frame, then the
  episode's cut to Kiki on her second line); when the measured loop end fell after the aligned payoff start, the
  last frames flashed the payoff scene with a whoosh (the explain act now runs to the end of the window).
- IZ follow chip: "Next: <the next ultra's idiom>" (open loop to the next date; the last one says "New idiom every
  day").
- WL: pace held at 160-175 wpm per episode (`SPEED` + `GAP` in each wlu file, words counted by hand); the follow pill
  takes a per-episode `FOLLOW_REASON`; labels that must stay readable during a camera zoom are drawn in screen space.
  Lessons are in `wl_neon/WL_NEON_METHOD.md` ("Raising the bar").
- IZ songs: every take was checked line by line on the separated vocal track (Whisper medium.en, doubtful spots
  re-checked on the stem alone); only takes with every line sung clearly were kept. Two kept takes sing the chorus
  three times, so their captions follow all three (`lyrics_sung.json`). Every photo was checked by id and by picture
  content against all earlier songs: 5 first picks had already run in December/February songs and were swapped.
  `clean_marks.py` now also paints a NASA logo off a spacesuit and trims a scanned print's paper border;
  `fetch_imgs.py` handles NASA ids that contain spaces.
- BO: every frame checked at full size; one clip (the dragonfly) was re-rendered so the dragonfly's path never
  touches the tick rows.

Rebuild:
- BO = `extras_engines/bo/bo_micro_38..45.py` (bo_nb.py + bo_micro_kit.py + bo_draw.py; `BO_ROOT` = the studio
  folder, `BO_WORK` = scratch; modes `tl`, `frame t out.png`, `after out.mp4`); equations:
  `bo_eqqa.py bo_micro_NN`.
- WL = `extras_engines/wl_neon/ultras/wlu_19..27.py` (system python3 with skia-python + kokoro-onnx): `voice`, then
  `sheet out.png` (look at it), then `render out.mp4` (ends with the audio gate); check `lufs` in the .audioqa.json
  and run `ultras/relevel.sh` if it is under -14.5.
- IZ ultras = `extras_engines/iz/iz_micro.py IZ/_source/<IZ0NN> out.mp4` with `IZ_WINDOW=explain`,
  `IZ_NUDGE="Next: ..."` and, where the manifest lists one, `IZ_TB`. Run it from the kid-rap engine
  (`git archive origin/iz-render-jobs iz_render` and copy iz_micro.py in), with `IZ_RENDER_KIT=<that>/kit`; the
  episode's `iz_render/jobs/<IZ0NN>/master.flac` on that branch, converted to master.wav, goes next to the
  aligned.json and config.json in `_source/<IZ0NN>`. Loop ends used: IZ102 5.16, IZ093 4.98, IZ116 4.52 (the
  others end on the aligned payoff start).
- IZ songs = `extras_engines/motivational/IZ917..IZ920` (film.json, words.json, song.m4a) rendered with
  `extras_engines/iz_motivational_photo.py film.json song.m4a words.json out.mp4` (`IZ_RENDER_KIT` = the kid-rap kit,
  photos from `motivational/fetch_imgs.py` + `clean_marks.py` in `MOT_IMG_DIR`), then a CRF 21 delivery copy; covers
  with `motivational/feb/song_cover.py film.json song.m4a words.json out.jpg <t_bg>` (title over the song's strongest
  picture; times in `COVER_T`). The manifest comes from `IZ/make_mot_manifest.py`.
