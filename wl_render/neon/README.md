# What If Lab — NEON engine

The current What If Lab daily-shorts look (midnight-blue neon, Watt the faceless bulb character, Inter
Display captions, synthesized score, clean-audio gate). Approved by moaz 2026-12-12 as the WL bar for all
new shorts. This engine replaces the old POP engine in `../engine/` for WL-229 onward.

## Layout
- `kit/wl_kit.py` — everything every episode shares: look, text, camera/stage, Watt, voice, word
  timings, synth score + mix, render, and the blocking audio gate wrapper.
- `kit/neon.py` — low-level neon drawing primitives.
- `kit/wl_make.py` — the one command per episode.
- `kit/audio_qa_micro.py` — the blocking audio gate (ships with the kit; numpy only).
- `kit/models/` — Kokoro `kokoro-v1.0.onnx` + `voices-v1.0.bin` (NOT committed; only needed to
  (re)generate narration — see below). Download from the kokoro-onnx GitHub release.
- `fonts/` — the three Inter Display weights the kit draws with (Black, ExtraBold, Bold).
- `episodes/<ID>_<slug>.py` — one bespoke scene file per episode.
- `episodes/vo/<ID>_<slug>/` — that episode's pre-generated narration: `am_michael.wav`,
  `.json` (line spans), `.words.json` (whisper word times). Committed so renders are deterministic
  and the runner needs no voice model.

## Build an episode (local)
```
cd wl_render/neon
# 1. narration first (needs kit/models/; set WL_MODELS if elsewhere). Writes episodes/vo/<ID>_<slug>/.
python3 kit/wl_make.py episodes/WL-NNN_slug.py voice
# 2. write the scene file against the word times, then look at the contact sheet:
python3 kit/wl_make.py episodes/WL-NNN_slug.py sheet
# 3. full render + audio gate (exit 1 = do not publish):
python3 kit/wl_make.py episodes/WL-NNN_slug.py
```
Output: `kit/out/<ID>_<slug>.mp4` + `.lines.json` (for the gate and the poster) + `.sheet.png`.

## Render on GitHub Actions (free, no voice model)
Narration is committed per episode, so the runner only draws + scores + gates. Dispatch
`Render What If Lab NEON shorts (CPU, free)` with e.g. `episodes: WL-229,WL-230`. Each episode comes
back as artifact `video-<ID>`. Download the mp4 into `../../videos/` and add the schedule entry.

## Audio gate (clean mix, phone-speaker safe)
`audio_qa_micro.py` enforces: −15.5…−12.5 LUFS, true peak ≤ −1.0 dBTP, voice on top, tonal accents,
and no sub-100 Hz rumble or broadband hiss in non-voice time. The kit high-passes the music and SFX
below 110 Hz and applies a −2.0 dBTP true-peak guard so every episode clears the gate with margin.

## Voice / pace
Kokoro `am_michael`, `SPEC["speed"]` ≈ 0.95–1.0 to land 160–175 wpm (the voice step prints it; never
time-stretch). The last spoken line is always the follow nudge; set `SPEC["next_tease"]` and the kit
draws the FOLLOW + UP NEXT end card automatically.
