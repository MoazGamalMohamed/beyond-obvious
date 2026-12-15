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
| IZ/ (IZ-MOT*) | motivational song (58 s) + cover jpg | 4 | IZ-E55..E58 | 22:00, Sundays Mar 7, 14, 21, 28 | IZ/manifest_motivational_march.json |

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
- IZ songs: about three in four free song takes drop or blur a line, mostly in the repeat chorus. Every kept take
  was checked line by line (vocals separated with demucs, transcribed with Whisper medium.en, doubtful spots
  re-checked alone) and aligned 100%. One More Try (take s2913) and Not Alone (s12914) are whole takes. Begin Again
  (s7915) and Little Wins (s6916) had a clean first chorus and a broken repeat, so the clean chorus vocal was copied
  onto the repeat over the take's own backing, one musical period later (`extras_engines/motivational/chorus_splice.py`;
  the period is measured on the backing track, so the copy lands on the same beat and chords).
- IZ songs: every frame was checked at full size, not just the contact sheet. Brand marks in six NASA photos
  (shirt logos, a boat maker's name, cargo-ship decals, a NASA logo on a truck) are painted out by
  `extras_engines/motivational/clean_marks.py`; one shot (a robotic arm with a printed wordmark) was swapped for
  a crew handshake through the hatch. Not Alone sings from 0.4 s, so its cover is a designed title still.
- WL: six clips came out of the kit 1-1.5 LU quiet; they were brought to -14 LUFS with `wl_neon/ultras/relevel.sh`
  (audio only, video stream copied) and re-gated. Lessons are in `wl_neon/WL_NEON_METHOD.md` ("Raising the bar").

Rebuild: BO = `extras_engines/bo/bo_micro_29..37.py` (bo_nb.py + bo_micro_kit.py + bo_draw.py; `BO_ROOT` = the studio
folder, `BO_WORK` = scratch; modes `tl`, `frame t1,t2 out.png`, `after out.mp4`).
IZ = `extras_engines/iz/iz_micro.py IZ/_source/<IZ0NN> out.mp4` (run from the repo's iz_render/, with
`IZ_RENDER_KIT=<repo>/iz_render/kit`) + the episode's `songs_idiomzoo_v2/<slug>.wav` copied in as master.wav.
WL = `extras_engines/wl_neon/ultras/wlu_10..18.py` (system python3 with skia-python + kokoro-onnx): `voice`, then
`sheet out.png` (look at it), then `render out.mp4` (ends with the audio gate); check `lufs` in the .audioqa.json.
IZ songs = `extras_engines/motivational/`: `fetch_imgs.py <ids>` (NASA originals) then `clean_marks.py`, takes from
`generate_iz_cpu_takes.yml`, `feb/check.sh` (line check), splice if needed:
`chorus_splice.py take44k.wav sep/htdemucs/<stem> 30.08 39.5 39.68 58 out.wav` (Begin Again, s7915) and
`chorus_splice.py take44k.wav sep/htdemucs/<stem> 22.95 35.4 42.22 58 out.wav 35.4` (Little Wins, s6916; the take
is resampled to 44.1 kHz first and the result back to 48 kHz; Begin Again was cut with the tool's first version,
same period and cut points but without today's sample-level fine alignment, so a re-run differs slightly in the
copied chorus; the exact audio of each song is its `song.m4a`), `feb/master.sh <wav> IZ91N` (-14 LUFS),
`align_lyrics.py songsrc_idiomzoo/IZ-91N.json song.m4a words.json --model medium.en`, film.json from
`feb/films.py` (`make_film`), then `feb/render_one.sh IZ91N <stem>` (render + audio gate + CRF 21 copy). Cover = frame 0,
or `feb/song_cover.py` when the vocal starts at 0 s. The finished film.json, words.json and song.m4a per song are in
`extras_engines/motivational/IZ913..IZ916`.

