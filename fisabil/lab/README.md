# «طازة من المعمل» — Fi Sabil line 5 (research-backed funny science)

- `lab_engine.py`: bright pop look (cream grid paper, tomato/lemon/mint/grape, ink outlines), Arabic text via Pillow+raqm, stamps, stickers, captions, render + voice retime/duck (-16 LUFS).
- `lab_props.py`: drawn props (car, microbus, skyline, road, traffic light, dial, bars, mini cars, sceptic cat «الدكتورة شك», mosquito, flags).
- `lNNN_*.py`: one spec per episode (LINES captions + est. durations, SCENES one per narration line, META).
- `python l001_slow_car.py sheet OUT.png | frame T OUT.png | render OUT.mp4 [voice_dir]` (voice_dir holds FS-L001_00..09.wav; lines retime to the real narration).
- Deps: `pip install skia-python pillow numpy`, `apt-get install libegl1 libgl1 libgles2 libraqm0 ffmpeg`.
- Music: "Fluffing a Duck" by Kevin MacLeod (incompetech.com), CC BY 4.0 — credit in every description.
- Fonts: Tajawal (OFL).
