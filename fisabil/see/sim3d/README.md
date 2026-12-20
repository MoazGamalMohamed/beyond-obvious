# «شوف بعينك» 3D what-if engine
Low-poly city in three.js (vendor/three.module.js, MIT), rendered headless frame by frame.
Setup: `npm i playwright` (or use the preinstalled one) + ffmpeg. Chromium uses software WebGL (swiftshader).
- `node render.js ep_trees.js --stills DIR 0 5 10` quick stills
- `node render.js ep_trees.js pic.mp4` (~4 min for 38 s at 30 fps), `python3 audio_trees.py a.wav`, then mux with ffmpeg
  (`-c:v copy -c:a aac -af loudnorm=I=-14:TP=-1.5`).
Episode = one ep_*.js file: shots, stages [t0,t1,shot,d0,d1,caption,fact], HUD stats. city.js = the world.
