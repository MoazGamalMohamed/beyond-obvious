# «فيزياء الخطر» (Physics of Danger) — method, so anyone can repeat the job

Third production line of the Arabic channel في سبيل العلم. Vertical shorts (1080x1920, 30 fps, 30–40 s) that
explain the real physics of a dangerous situation and what to do. This file is the whole method. The engine is
one file, `fisabil/cine/neon.py`, on branch `claude/project-thread-1tvy7r`.

## 1. What the owner (moaz) approved, and what he rejected

Approved look (Dec 12 2026, "way better"): dark charcoal background, a white FACELESS character (round head,
two dot eyes, bell body, stick legs), glowing neon line art, one big keyword caption on top. Everything is
drawn and animated frame by frame. Reference style: "Your Mind Explained Daily" type TikToks.

Rejected, do not repeat:
- v1 photo stills with parallax: "too static".
- v2 cartoon car with type overlays, no person: "a joke".
- v3 cute AI kid, jokey captions, hissy music: "feels comedy", "noisy".
- v4 realistic AI man stills: "so static, so unprofessional".
Lesson: AI-generated pictures that are panned and zoomed never pass. Faces with features never pass. Draw flat
vector shapes and make them really move. Tone is serious. Emotion is shown by the character acting (tremble,
ducking, eyes widening), not written as text.

His standing rules: free tools only; start with a hook in the first second; go straight to unusual
information; one visual that carries the explanation; cinematic views and actions; music serious and clean
(no noise); no real accident footage or gore; safety advice only from official sources.

## 2. Setup (about one minute)

```
apt-get install -y libegl1 libgl1 ffmpeg libraqm0
pip install skia-python numpy pillow
python -c "from PIL import features; assert features.check('raqm')"   # Arabic shaping must be on
```
Fonts: `fisabil/assets/fonts/Tajawal-{Bold,ExtraBold,Black}.ttf` (OFL).

## 3. Commands

```
cd fisabil/cine
python neon.py render OUT.mp4      # whole film + music, about 3.5 min on 4 CPU cores, no GPU
python neon.py frame 8.3 OUT.png   # one frame at 8.3 s (use this constantly while animating)
python neon.py sheet OUT.png       # 12-frame contact sheet for a quick review
```
Always look at the sheet and at 3–4 single frames before sending anything. Check: no text over art, nothing
cut off, the cloud never crosses the caption, the character is fully visible.

## 4. How the engine is built

- `frame(t)` draws one frame for time `t` on a Skia canvas and returns RGB. `render()` pipes frames to ffmpeg.
- Neon look: `stroke()` draws every line four times (wide blur, tight blur, solid line, white core).
  `dash`+`phase` makes current run along a path; `trim` makes a line draw itself.
- Arabic text is shaped by Pillow (raqm) into an image with glow (`text_img`), then drawn by Skia (`text`).
  `caption()` is the top keyword line: pops in with overshoot, drops out fast. Top caption y=345, second
  information line y=1560 (below the ground line G=1300). Keep both clear of the art.
- `character(x, y, s, t, walk, look, fear, arm, ghost…)`: the rig. Feet at (x, y). `walk` = step cycle,
  `fear` trembles and widens the eyes, `arm=(x,y)` reaches a hand to a point, `ghost=True` = imagined copy.
- `car(…)`: neon side view. Options: `spin` wheels, `charge` (cyan current racing over the shell and into the
  ground), `hazard`, `glass` (window closing), `safe` (green cabin), `hands`, `tire_hl`, `occupant`, `duck`.
- `cloud`, `rain`, `bolt`, `ground` (road dashes + slow telephone poles for depth), `xmark`, `check`.
- Camera: in `frame()`, per scene, set `zoom, px, py`. Use hard cuts to close-ups (face after the strike, hand
  reaching the metal, cabin for the steps) and slow pushes in between. `shake` on impacts. The cloud fades
  automatically when zoom > 1.3 so it cannot cover the caption.
- `score()`: music made with numpy, only harmonic tones (no noise): dark A-minor bed, heartbeat that speeds
  up, impact hits on the strike and on the "fatal mistake", then a steady plucked pulse and a lift to major
  for the answer. Mixed to -15 LUFS.

## 5. Recipe for a new episode

1. Pick a danger where instinct is wrong and one picture explains the physics (power line on car, rip
   current, oil fire and water, lightning in open field…). Check the facts and the advice on an official
   source (for lightning: US National Weather Service lightning safety).
2. Write 6 beats: HOOK (the danger happens in the first second) → INSTINCT (what people do, shown as the
   ghost) → FATAL MISTAKE (red path, red X) → WHY (the physics, one animated picture) → MYTH if there is one →
   THE RIGHT WAY (3–4 steps with ticks) → OUT (calm ending, brand, tease of next episode).
3. Copy the timeline block (`A0…END`, `STEPS`) and the per-scene branches in `frame()`; draw any new object as
   a Skia path the same way `car_path()` does. Reuse `character()` unchanged so the mascot stays identical.
4. Captions: 2–4 words, serious, Egyptian Arabic. One colour meaning each: yellow = energy/question,
   red = danger, cyan = physics, green = safe.
5. Render, review the sheet, fix, render again.

## 6. Viral checklist (must all be yes)

- Frame 0 already shows the scene and the caption (no fade-in, no intro, no logo).
- The danger happens before 1 s; an unusual number or fact is on screen before 3 s.
- A question the viewer wants answered is open by 3 s ("get out or stay in?").
- A camera cut or a new action at least every 2–3 s; nothing holds still.
- One clear picture explains the physics (here: current running around the shell).
- Practical value the viewer can use (the steps).
- Ends with a follow line tied to a reason and an open loop to the next episode.

## 6b. Shots and angles (owner asked for "more angles, like an animation", Dec 12)

Reference level he named: Kk.3D "The Boesmansgat tragedy" (TikTok, 941K likes): a real story told in 3D
scenes, a gold title on frame 0, a tiny figure in a big dark space lit by one light beam, a new view every
few seconds. We cannot play TikTok past the first seconds from the cloud (login and birthday wall; never
enter one), so this is read from the opening frames and the page data.

What we take from it, inside the neon style:
- Every beat gets its own VIEW, not just a zoom on the same side view. Views built so far:
  `pov()` driver's eyes (windshield, wipers, road rushing at the viewer, hands on the wheel, the two dot eyes
  in the rear-view mirror), `car()` side view, `front_car()` head-on view, plus hard-cut close-ups.
- Light as a subject: headlight beams, glow pools, the flash, coloured light for meaning.
- Depth: three layers that move at different speeds (hills, poles, road).
- For each new episode plan at least 5 different views before animating, and never hold one view more than
  about 3 s. A new view is a new drawing function that takes `(c, t, …)`; draw it in screen space like `pov()`
  or in world space like `front_car()`.

## 7. Episode 1 — lightning hits your car (v8, with voice)

Timeline (s), set from the narration: hook 0–5.95 (driver's view, bolt at 0.8; outside; his face; question +
300 million volts) · instinct 5.95–15.8 (ghost reaches, red hit at RED_T = 8.7, then a push-in while the path
metal → body → ground is explained) · why 15.8–22.5 (second strike, head-on view, Faraday cage) · myth
22.5–26.7 · right way 26.7–34.65 (4 steps) · out 34.65–39.9.

Facts used: a bolt is about 300 million volts and about five times hotter than the Sun's surface; a
hard-topped metal vehicle protects because current flows through the metal shell to the ground, not because
of rubber tyres; do not touch metal parts; wait 30 minutes after the last thunder (US National Weather Service).

Narration as voiced (Mohammed, files in `fisabil/cine/voice/F9001/`, `FS-F9001_lines.json` has the exact text,
`FS-F9001_words.json` the word times). The sound pipeline changed some words so they pass its checks
(«البرق» for «الصاعقة», «مخك بيقولك اطلع واجري», «الحديد», «اقفل الشباك»). On-screen captions were changed
to match what is spoken. Line 6 «ده اسمه قفص فاراداي» is the one line the checker could not verify (foreign
name); the name is shown big on screen at that moment.

## 8. Voice: how it is done and how to retime

- Never voice from this thread. Send the script to the thread "Build viral sample per channel" (branch
  `claude/project-thread-xrdc6n`, existing locked voice Mohammed; one voice only, owner's choice Dec 12). It
  checks every word, voices, verifies and returns one wav per line + word times + final text. Expect it to
  reword lines; accept its wording and change the captions.
- Its rules: Egyptian only, short lines, no pause over 1.0 s between lines, no «يا لهوي», vowel marks on
  look-alike verbs.
- Retiming: put the wavs in `voice/<code>/`, then in `neon.py` set `VO = [(line, start_time), …]` and the scene
  starts `B0…END` so each scene begins about 0.1–0.3 s before its line and the gap after a line is 0.3–0.45 s.
  Tie visual hits to words (strike on «ضرب», red hit on «الغلطة», each step tick at its phrase; `_word_t`
  reads a word's time). `score()` mixes the voice over the music and ducks the music under speech; output
  is -15 LUFS.
- Music rule from the owner: it must grab attention. The score has a bass pulse from frame 0, tonal risers
  into both hits, a cold four-note figure in the tension part, and a lift to major for the answer.

## 9. Files

- `fisabil/cine/neon.py` — the engine and episode 1.
- `fisabil/cine/NEON_METHOD.md` — this file.
- Deliverables: `/mnt/project-files/studio/fisabil_cine/physics_of_danger_v13_voiced.mp4` (+ `_frames.png`).
- Older attempts (`mg.py`, `poll_story.py`, `cine_sample.py`, stills folders) are kept only as history.

## 10. Long films (16:9) — January 2027 "Physics of Danger" films
- Owner's rule (Dec 12): films already built stay as they are; NEW cinematic films are built for January in this neon look, ONE narrator.
- One file per film: `neon_j01.py` (film 1, "your car fell into the water", 37 lines, 1:49). It imports `neon.py` (rig, car, strokes, text) and `neon_film.py` (16:9 setup: W,H=1920x1080, G=880, `cam`, `cap`, `big`, `sky`).
- Script first (`films/J01_car_in_water.md`), sent to the sound thread; it returns `voice_J01_gate/` (FS-F9002_NN.wav, `_words.json`, `_lines.json`). Captions follow `_lines.json`.
- Timing: `load()` lays the lines end to end (0.28 s gap, +0.27 s at chapter starts). `shot(c, i, u, d, t)` draws ONE shot per line (u = seconds into the shot); cuts inside a line use `wt(i, word, default)` = the word's start time. Never use fixed seconds.
- Rule kept: a new view every line, no view over 3 s (long lines cut on a word), 2-frame light flash on each cut, numbers count up on the word that says them.
- Set pieces to reuse: `carat` (car anywhere, tilted, water inside), `water`, `bubbles`, `splash`, `xsec` (car cross-section with pressure arrows), `cube`, `buckle`, `bigwin` + `cracks`, `phone`, `hammer`, `ring` (clock), `arrow`.
- Score: `mix()` = one pedal note per chapter, eighth-note bass, a tick-tock clock all the way, heartbeat under water, risers into the hits, voice ducking, -14 LUFS.
- Commands: `python neon_j01.py sheet VO_DIR out.png [first last]` to check frames, `render VO_DIR OUT.mp4` (about 11 min locally).

## 11. All films built before the voice (Dec 12, owner: "get everything ready")
- Every film now works WITHOUT a voice package: `neon_j01.load(vo, pre, script, section)` falls back to SCRIPT TIMING
  (0.31 s per word + 0.22 s per punctuation mark + 0.3 s) when `VO_DIR` is `-`. `render - OUT.mp4` gives a full
  picture-and-music version; when the voice package arrives, `render VO_DIR OUT.mp4` retimes every shot to the real
  word times (cuts are keyed with `wt()`, never fixed seconds). Nothing else changes.
- Per-film entry: `K.cli(sys.argv, shot, cfg, PRE, SCRIPT, SECTION, tag)`; `cfg()` returns the score settings for
  `mix()` (pedal roots per chapter, clock / quiet / bright ranges, hits, chimes, risers, all keyed to line times `K.T`).
- Films (one file each, script in `films/`, voice id = PRE):
  | file | film | slot | PRE |
  |---|---|---|---|
  | neon_j01.py | car in water | Jan 15 | FS-F9002 |
  | neon_j02.py | rip current | Jan 22 | FS-F9003 |
  | neon_j03.py | fallen power line / step voltage | Jan 29 | FS-F9004 |
  | neon_j04.py | grease fire | Feb 5 | FS-F9005 |
  | neon_j05.py | gas leak | Feb 12 | FS-F9006 |
  | neon_j06.py | elevator falling | Feb 19 | FS-F9007 |
  | neon_j07.py | brake failure downhill | Feb 26 | FS-F9008 |
  | neon_j08.py | child in a hot car (greenhouse) | Mar 5 | FS-F9009 |
  | neon_j09.py | carbon monoxide / gas water heater | Mar 12 | FS-F9010 |
  | neon_j10.py | pressure cooker (boiling point vs pressure) | Mar 19 | FS-F9011 |
  | neon_j11.py | choking (residual air + diaphragm) | Mar 26 | FS-F9012 |
- Checking rule: render a sheet of every line (`sheet - out.png a b`) and look at it before rendering. The recurring
  faults were: captions (y = 112) crossed by art or a zoomed camera, things cropped at the frame edge, labels on top of
  each other, a character drawn twice, and tiny props. Fix them all before the render.
- Arabic text rules found on the way: no tatweel («لـ», «بـ») — Tajawal draws it badly, rephrase; decimals with "."
  («٢.٥»); a degree sign must come FIRST in the string ("°" + ar_num(35)) so it shows as ٣٥° right-to-left; a "+"
  likewise goes last ("°" + ar_num(10) + "+") to show +١٠°; arrows like "↓" are missing from the font, draw them.
- Output: picture versions in `studio/fisabil_cine/january_films/` (J02, J03) and `films_feb_mar/` (J04-J11),
  named `*_picture_v1.mp4`. The voiced versions replace them (delete the picture file when the voiced one exists).

## 12. Act out every line (owner, Dec 12 22:35Z: "not like a presentation")
Rule: every shot shows the RIGHT person doing the RIGHT action on the RIGHT object for its line. A caption plus an
icon is not enough when the line describes an action (e.g. "flip the infant" must show the flip).
- `rig.py` is the posable person: `figure(c, hip, s, t, facing, lean, hands=(far, near), feet=..., gaze, fear, red,
  arm_len, leg_len, parts)`. Hands/feet are screen targets (two-bone IK). `point(hip, s, facing, lean, lx, ly)` gives
  body landmarks (THROAT, MOUTH, EAR, CHEST, BELLY, UPPER_BACK). `parts="back"/"front"` wraps an arm round someone
  or over a worktop. Close-ups: `forearm(c, elbow, wrist, s, cup)`, `palm()`, infant `infant_hold()`.
- Scale the person to the set (door ~2 m): kitchen worktop CS 2.0 (person stands behind the worktop, legs hidden),
  rooms 1.2-1.6, street next to a car 0.9. Small hand actions (knob, valve, belt button) = forearm close-up.
- Check every film with `sheet - OUT.png a b` (frames at 0.3 and 0.85 of each line): head not under the caption,
  nothing covering a face, hand really on the object.
- Camera: `cam(c, z, cx, cy)` - a LARGER cy moves the scene UP on screen.
- Captions above y 400 get a dark band (`cap()` in neon_film.py), so art behind them stays readable.
- End card (all films): `K.endcard(c, u, i, y, a)` = red «اشترك» pill + bell + «المعلومة الجاية ممكن تنقذ حد بتحبه»
  (owner Dec 12 23:01Z: invite people to subscribe, no «فيزياء الخطر» title). Teaser subline at y 1045.
- Spelling: «شرق / شرقت» (choking), never شردق.
- GitHub: `neon_films.yml` renders the films named on a `films: j08 j11` line in neon_films_run.txt (no line = all
  ten picture films). J01 has its voice package (project files voice_J01_gate) and renders locally.
