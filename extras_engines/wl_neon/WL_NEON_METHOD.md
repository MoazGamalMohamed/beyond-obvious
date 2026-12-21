# What If Lab neon method (locked Dec 12 2026)

moaz on WL-N01 (gold cube), Dec 12 05:06Z: "what if lab perfect, keep it up and make sure all of this documented
and we keep going up each time so we have the best quality virality possible."
This is the bar for every new What If Lab short. The old POP look, the Chatterbox narrator and the Kevin MacLeod
tracks are retired for new work (moaz, Dec 12 04:05Z: music annoying, voice wrong, video not attractive).
Already built or published videos are not re-rendered.

## Files
- `wl_neon.py`  engine + the WL-N01 episode (scenes, score, render, contact sheet)
- `neon.py`     shared neon primitives and the faceless character (from the Fi Sabil cinematic engine)
- `wl_voice.py` narration (Kokoro), writes `vo/<voice>.wav` + `.json` (line spans)
- needs: `pip install skia-python kokoro-onnx faster-whisper pyloudnorm librosa soundfile`,
  `apt-get install libegl1 libgl1 libraqm0`, ffmpeg, Inter Display fonts

## Build order (about 10 minutes per short on 4 CPU cores)
1. Write the lines (see Script). `python wl_voice.py am_michael 1.14`.
2. Word timings: faster-whisper large-v3-turbo with `word_timestamps=True` on a 16 kHz numpy array
   -> `vo/<voice>.words.json`. Check the transcript reads back the script.
3. Scenes read their cue times from the words (`wt("mountain")`), never from guessed seconds.
4. `python wl_neon.py sheet out/sheet.png` and LOOK at it: no caption overlap, nothing off-frame, frame 0 complete.
5. `python wl_neon.py render out/NAME.mp4` (60 fps, CRF 17).
6. Audio gate must pass: `audio_qa_micro.py NAME.mp4 --lines NAME.lines.json` (in studio/micro_tests).
   The render's limiter can leave the mix quiet: re-normalise the mix to -14 LUFS and remux if loudness fails.

## Look
- Midnight-blue gradient stage, drifting stars, soft vignette. Gold = the subject, cyan = the comparison,
  red only for "wrong", white for the character and neutral lines.
- Watt = the white faceless character (round head, two dot eyes, bell body) with a warm bulb halo, three light
  rays and a small bolt on the chest. No face, no mouth.
- Glowing neon line art only. No photos, no AI stills, no emoji props, no comic stickers.
- One keyword caption at the top (Inter Display Black, two lines at y 300 and 428, second line coloured),
  popping in on the spoken word. Small labels sit next to the object they name.
- Brand tag "WHAT IF LAB" small at the top.

## Motion and camera (what keeps people watching)
- Something moves in every frame: dashes march, lights sweep, Watt breathes and looks.
- A new camera angle every 2 to 4 seconds by HARD CUT (wide -> close-up -> macro), each with a 2-frame flash
  and a small shake on impacts. WL-N01 has 11 angles in 30 s.
- Frame 0 already shows the scene and the full hook caption (it is the cover).
- Things are drawn TO SCALE when size is the point, with a person for reference and measured arrows.
- The last second fades back to frame 0 so the short loops.

## Script
- Hook names one concrete, almost unbelievable fact in the first sentence; the size or number is held back.
- Then: unusual number -> the wrong guesses -> "not even close" -> reveal with one to-scale picture -> why ->
  one more surprising number -> follow nudge tied to a reason ("a new what if every day").
- 70 to 85 words, 27 to 30 s. Every number checked against a primary source and noted in the file header.

## Voice
- Kokoro `am_michael`, speed 1.14 (about 165 wpm), lines joined with 0.22 to 0.38 s gaps. No time-stretching.
- Beyond Obvious uses `am_puck` / `af_heart`; keep WL on its own voice.

## Music and sound (all synthesised in `score()`, nothing licensed)
- Soft pad chords + pizzicato eighth notes at 108 bpm, chord changes on scene changes, bright chord on the reveal.
- Accents are tonal only: bells, plucks, short thumps at 118 Hz or higher, a pure rising tone into the reveal.
  No white-noise whooshes, risers or drumrolls.
- Voice on top: bed about 21 dB under the voice and ducked slowly under each line; accents about 13 dB under.
- Final mix -14 LUFS, true peak under -1 dB.

## Episode template: one file, one command (added Dec 12, for the February batch on)

Folder `kit/`: `wl_kit.py` (everything shared: look, text, stage, Watt, drawing parts, voice, word times, score, mix,
render, gate), `neon.py` (primitives), `wl_make.py` (the command), `episodes/WL-N01_gold-cube.py` (the approved
sample, written as the template).

1. Copy `episodes/WL-N01_gold-cube.py` to `episodes/WL-NNN_slug.py`. Fill `SPEC`: `id`, `slug`, `title`, `lines`
   (last line = the follow nudge), `gaps`, `speed`, `sources` (every number with its source and check date) and
   `next_tease`.
2. `python wl_make.py episodes/WL-NNN_slug.py voice` makes the narration and the word times and prints what was
   heard and the pace (keep 160-175 wpm; change `speed`, never time-stretch).
3. Write the cue words with `wt("word", after_seconds)` (the moment that word is spoken), then the scenes
   `sc_*(c, t)` and `SCENES = [(start, scene), ...]`, then `cues()` (every sound accent: open, pick, cut, ask, ask2,
   no, land, ding, ding2, drop, follow) and `K.register(...)` (chords per stretch, riser, hush, sheet times).
   Every visual beat hangs on a cue word, never on a typed number of seconds.
4. `python wl_make.py episodes/WL-NNN_slug.py sheet`, LOOK at `out/WL-NNN_slug.sheet.png`, fix overlaps.
5. `python wl_make.py episodes/WL-NNN_slug.py` builds everything and ends with the audio gate. Exit code 1 = gate
   failed = not publishable. Output: `out/WL-NNN_<slug>.mp4` + `.lines.json` (publish_wl.py and the gate read it).

UP NEXT end card: set `next_tease` (60 characters at most; a question or a claim, never the answer; A teases the
same day's B, B teases the next day's A). It cuts in 0.55 s after the follow line with its own chime and holds 1.9 s
as the last frame. With `next_tease: None` the film loops back to its hook frame as WL-N01 does.
Checked Dec 12: the template file gives frames identical to the approved WL-N01 and its mix passes the gate.

## Raising the bar each time
After every short, write one line here: what was new, and what the numbers said once it is posted
(retention at 3 s and at the end, replays, follows). Keep what works, drop what does not.
- WL-N01 gold cube (Dec 12): first neon short. To try next: a second character for scale gags, a hand-drawn
  "write-on" for numbers, per-word caption highlight, a stronger first-second motion (camera already moving).
- February ultras WL-E22..E29 (Dec 12, files `ultras/wl_neon_kit.py` + `ultras/wlu_02..09.py`): the neon look in a
  6-8 s loop. New: the claim sits on frame 0 (it is the cover) and the end fades back to it; one to-scale picture per
  short (Moon as a tennis ball 7 m away, 2 m of DNA next to Watt, 499 gold dots + 1 cyan dot for the Sun's 99.8%);
  live counters that run in real time (3.8 million new cells a second from frame 0). Sound fixes now in the kit:
  bed high-passed at 125 Hz (an F-chord root read as rumble), bed 22.5 dB under the voice (21 sat on the gap limit),
  and a gain + look-ahead limiter loop that lands every mix at -14 LUFS with true peak under -1 dB (one-shot
  normalising landed 1-2 LU low because the limiter ate the peaks). Lessons: keep the payoff caption on a word
  BEFORE the last word, or the FOLLOW pill covers it after 0.2 s; keep ultras at 13-16 words (Kokoro at 1.14 runs
  190+ wpm on 18 words); grep the full WL caption list by meaning, not one keyword (two early picks repeated WL-136
  and WL-E19). To try next: per-word caption highlight, a second character for scale gags.
- March ultras WL-E30..E38 (Dec 14, `ultras/wlu_10..18.py`): new kinds of to-scale picture: a size swap on the
  same Watt (Earth crushed to a 1.8 cm marble, his hair counter running to 100,000), a cutaway at true thickness
  (half of Earth's air 0.035 mm next to one 0.07 mm hair on an apple-sized Earth), a 100-block scale that recolours
  into 60/36/4, all 68 digits of 52! on screen, a 30 m gold line beside buses drawn at 30 px per metre, and a
  pull-back from a candle to a pinprick 2.6 km away. Lessons: Inter Display has no card-suit glyphs (they render
  as boxes), so use rank letters; labels that sit near the top caption (y < 420) collide with it and the FOLLOW pill,
  so put scene labels under the picture; on 5.5-6.5 s clips the kit's loudness loop landed 1-1.5 LU low (-15.3), so
  check `lufs` in each .audioqa.json and relevel with `ultras/relevel.sh` (gain + limiter on the audio only, video
  copied, then re-run the gate). To try next: per-word caption highlight, a second character for scale gags.
- April ultras WL-E39..E47 (Dec 21, `ultras/wlu_19..27.py`): new picture kinds: a ruler counted in body lengths
  (a flea jumps 100 of its own lengths, 1 tick = 1 flea), a drag race (supercar 2.5 s against a chameleon tongue
  0.01 s), a magnifier on a real object (the 7 mm chip a paint fleck made in a space-station window), a gauge that
  drains before the clock (a naked mole-rat 18 minutes with no oxygen) and a particle shower through Watt's hand
  (muons, 1 or 2 a second). New in the kit: `FOLLOW_REASON` per episode (the follow pill can carry a reason or an
  open loop) and `SPEED` per episode, with `GAP` per line. Lessons: hold narration to 160-175 wpm by setting
  SPEED + GAP per episode and counting words by hand (a "97" is one spoken number of two words, "0" is one word;
  the automatic counter gets both wrong); Kokoro speed changes pace only weakly, so trim words before slowing the
  voice; any label inside a zooming camera gets cut at the edge, so draw labels that must stay readable in screen
  space after the camera; keep gauge needles 135 px short of the dial radius so they never cover the numbers, and
  put dial labels outside the arc; clip anything seen through a window to the window shape. Every April file was
  checked on 1.5 s frame sheets at full size and frame 0 as the cover; all 9 pass the gate at -14.0 LUFS.
  To try next: per-word caption highlight, a second character for scale gags.
