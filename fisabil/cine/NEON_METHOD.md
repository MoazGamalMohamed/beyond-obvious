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

## 7. Episode 1 — lightning hits your car (v7)

Timeline (s): hook 0–4.9 (driver's view, bolt lands on the hood at 0.8; cut outside, current wraps the car;
cut to his face; "get out or stay in?", 300 million volts) · instinct 4.9–10.5 (ghost reaches for the car,
close on the hand, red path, "fatal mistake") · why 10.5–18.1 (wide second strike, head-on view with current
running down both sides, Faraday cage) · myth 18.1–22.3 (not the tyres) · right way 22.3–32.1 (pull over +
hazards, close windows, hands off metal, wait 30 min after last thunder) · out 32.1–36.7.

Facts used: a bolt is about 300 million volts and about five times hotter than the Sun's surface; a
hard-topped metal vehicle protects because current flows through the metal shell to the ground, not because
of rubber tyres; do not touch metal parts; wait 30 minutes after the last thunder (NWS).

Narration draft (Egyptian, single narrator Mohammed; NOT voiced yet):
1. صاعقة ضربت عربيتك وانت جوّاها.
2. تلتميت مليون فولت. تخرج ولا تفضل جوّه؟
3. غريزتك بتقول اخرج واجري.
4. ودي الغلطة اللي ممكن تموّتك.
5. لو لمست المعدن ورجلك على الأرض، الكهربا هتعدّي من جسمك.
6. خليك جوّه. الكهربا بتمشي على جسم العربية من برّه وتنزل الأرض.
7. ده اسمه قفص فاراداي.
8. ومش الكاوتش اللي بيحميك. المعدن هو اللي بيحميك.
9. الصح: اركن وشغّل الانتظار، اقفل الشبابيك، وابعد إيدك عن أي معدن.
10. واستنى نص ساعة بعد آخر رعد.
11. تابعنا. المرة الجاية: ليه الصاعقة بتختار أطول حاجة؟

## 8. Voice

Do not voice from this thread. The Fi Sabil sound is owned by the thread "Build viral sample per channel"
(branch `claude/project-thread-xrdc6n`): locked two-voice gate; as of Dec 12 it is testing conversion of
moaz's own reading into the locked voice. That thread checks every word against his reading, voices the
lines and returns wavs with word timings. Rules it gave: Egyptian only, short lines, no pause over 1.0 s
between lines, no «يا لهوي», vowel marks on look-alike verbs. When the audio arrives: set each scene's start
time in the timeline to the line timings, lower the music under the voice (duck about 8 dB), render again.

## 9. Files

- `fisabil/cine/neon.py` — the engine and episode 1.
- `fisabil/cine/NEON_METHOD.md` — this file.
- Deliverables: `/mnt/project-files/studio/fisabil_cine/physics_of_danger_v7_neon.mp4` (+ `_frames.png`).
- Older attempts (`mg.py`, `poll_story.py`, `cine_sample.py`, stills folders) are kept only as history.
