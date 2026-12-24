# «كان مستحيلًا»: frontier-science films (Fi Sabil al-Ilm, standard Arabic, 16:9)
Demo episode: attosecond light, "the runaway electron". Everything is drawn in code (three.js in headless Chromium, no GPU) and every effect is synthesised.

**Rebuild** (work folder is `/tmp/w`; paths are written into the scripts):
1. `python lines_e1.py` writes the lines. Record with `sayb.py`, listen with `gop2.py` and `leak.py` (see fisabil/anime/ep1 and /mnt/project-files/tools_fs). Reference voices and the chosen takes are kept outside git: /mnt/project-files/studio/fisabil_frontier/voice.
2. `python tools/lines.py` trims, levels and times every word; `python tools/tl.py` puts lines and shots on the clock (`timeline.json`).
3. Simulations: `sim/tdse2d.py`, `sim/export.py` (electron in a laser field, 2-D Schroedinger equation), `sim/cloud.py` (exact hydrogen 1s+2p, 140,000 points), `sim/letters.py` (Arabic letters to stone), `wall.mjs` (falling and breaking wall, Rapier physics).
4. `./sheetm.sh 1.6 4.4 ...` gives a contact sheet of any seconds; `node render.js FROM TO` writes frames (three workers side by side: about 25 minutes for 75 s).
5. `python tools/mix.py` makes effects, music, ducking and the final sound.

`src/lib.js` renderer and film look; `src/chars.js` the camera robot, the electron, the nucleus; `src/s1..s4.js` the fifteen shots (each a pure function of time); `src/main.js` captions, labels, timeline.

Music: Kevin MacLeod (incompetech.com) "Voxel Revolution", "Inspired", CC BY 4.0; Mixkit "Vastness".
