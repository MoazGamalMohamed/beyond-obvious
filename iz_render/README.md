# Idiom Zoo render on free GitHub runners

Copy of the local Idiom Zoo engine (`iz_engine.py`, `iz_render.py`, every `iz_pack_*.py`), the render kit
(`kit/core.py`, `kit/draw.py`, `kit/idiomzoo.py`) and the Fredoka fonts (SIL OFL 1.1), so the song videos render
exactly as they do locally. The audio is finished locally first (Whisper pick, alignment, mastering); each episode's
inputs then go in `jobs/<ID>/` (`master.flac` = lossless copy of master.wav, `aligned.json`, `config.json`) and
`.github/workflows/render_iz_cpu.yml` renders one episode per job and returns `video-<ID>` as an artifact.
