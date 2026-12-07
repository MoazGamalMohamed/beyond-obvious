# Idiom Zoo long-form: 2.5D pipeline (look-test)

Free stack: Blender 5.x (EEVEE, headless) for the lit set + cairo for Kiki, Bruno and guest
animals + Kokoro-82M TTS + ffmpeg.

1. **Set plates** (once per location, ~3 min on 4 CPU cores):
   `xvfb-run -a blender -b -noaudio -P savanna.py` writes `layers/{sky,far,mid,ground,front}.png`
   (3840x1440 cel-shaded multiplane plates with ink outlines; vertical sensor fit so the centre
   2560 px keeps the approved framing and the extra width gives the camera room to pan).
2. **Episode**: `python look_test_ostriches.py` (needs `../models/kokoro-v1.0.onnx` +
   `voices-v1.0.bin` and `Monkeys_Spinning_Monkeys.mp3` next to it, or IZ_MODELS / IZ_MUSIC).
   Voices Kiki = af_bella 1.04, Bruno = am_fenrir 1.0. Mix: music ducked under speech, SFX capped
   below the voices, two-pass loudnorm to -14 LUFS / -1.5 dBTP.
   `IZ_STILLS="12.5,30"` renders only those frames to `stills/` for a quick visual check.
3. `kit/` = the Idiom Zoo character rigs (copied from the render kit) so this folder is self-contained.

Music: "Monkeys Spinning Monkeys" by Kevin MacLeod (incompetech.com), CC BY 4.0, credit in the description.
Facts used: ostriches lay eggs in a scrape in the ground and turn them with their beaks several times a
day, which from a distance looks like a buried head; they run at up to ~70 km/h.
