# What If Lab — long-form render pipeline

Self-contained, 100% free/open-source. Renders a 16:9 YouTube long-form episode
from scratch: Kokoro TTS (Apache-2.0) + cairo motion graphics + an original
synthesised score + ffmpeg. No stock footage, no paid tools, no Content-ID risk.

Current episode: **"If Every Human Vanished Tonight"** (~15 min).

## Files (what to edit)
- `lf_script.py`  — THE STORY. Narration + per-beat on-screen text + scene. Edit this to change content.
- `build.py`      — knobs: `SPEED` (narrator pace), `GAP`/`CH_GAP` (pauses), `VOICE`. Assembles + encodes.
- `lf_scenes.py`  — the cairo visual library (palettes, illustrations, titles, arrow, progress bar).
- `lf_score.py`   — the original cinematic score + SFX.
- `lf_core.py`    — TTS cache, audio mix, H.264/-14 LUFS encode.
- `assets/fonts/` — Anton / Oswald / Montserrat (SIL OFL, redistributable).

## Run locally
```bash
pip install numpy soundfile pycairo onnxruntime "kokoro-onnx==0.4.9"
# download the model into ./models (see the GitHub workflow for URLs)
LF_MODELS=./models python build.py            # full render -> out/
LF_PREVIEW_BEATS=6 LF_FAST=1 python build.py   # quick test (first 6 beats)
```

## Run on GitHub (recommended)
Actions → **WL Long-form render** → Run workflow. Downloads the model, renders,
and uploads `out/` (MP4 + thumbnail + .en.srt + _upload.txt) as the `wl-longform` artifact.

Outputs: `WhatIfLab_If_Every_Human_Vanished.mp4`, `..._thumb.png`, `....en.srt`,
`..._upload.txt` (title, description with auto chapter timestamps, tags).
