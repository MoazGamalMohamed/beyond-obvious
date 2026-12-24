# «كان مستحيلًا»: frontier-science films (Fi Sabil al-Ilm, standard Arabic, 16:9)
Episode 1: attosecond light, «الهارب» (the runaway electron), 3:28. Everything is drawn in code (three.js in headless Chromium, no GPU) and every effect is synthesised. The 75 s demo that came first is in the history of this folder (commit 289ba6e).

**Rebuild** (work folder is `/tmp/w`, code in `/tmp/w/r2`, voices in `/tmp/w/f2`; paths are written into the scripts):
1. `lines_full.json` holds the lines. Record with `sayb.py`, listen with `tools/gop.sh` (two listeners, weakest sounds of each line) and `tools/leak.py` (stray sounds after a line; `trimleak.py` cuts them). Reference voices and the chosen takes are kept outside git: /mnt/project-files/studio/fisabil_frontier/voice (`picks.txt` = line=take).
2. `python tools/lines2.py $(cat picks.txt)` trims, levels and times every word; `python tools/tl2.py` puts lines and shots on the clock (`timeline.json`).
3. Simulations: `sim/tdse2d.py`, `sim/export.py` (electron in a laser field, 2-D Schroedinger equation), `sim/cloud.py` (exact hydrogen 1s+2p, 140,000 points), `sim/letters*.py` (Arabic letters to stone), `wall.mjs` (breaking wall, Rapier physics).
4. `sh b.sh` bundles. `node shot.js OUT.jpg .5 'storm:1,2:{"a":0,"f":1.5,"e":3.4}'` tests one shot, `node film.js OUT.jpg .5 12,45,133` shows finished pictures of any second, `node perf.js 1 0 34` measures the time per frame.
5. `node work.js` draws the frames; start three side by side, each takes the next free shot (6,241 frames, about an hour on 4 cores).
6. `python tools/mix2.py` makes effects, music, ducking and the final sound.

`src/lib.js` renderer and film look (depth, mist, light rays, lens depth, motion blur, streaks); `src/nat.js` sky, sea, mountains, sand, rock, lightning, rain; `src/props.js` boat, letters, grass, drops; `src/chars.js` the camera robot, the electron, the nucleus; `src/s1..s4.js` and `src/c1..c4.js` the 34 shots (each a pure function of time); `src/main.js` captions, labels, bars. The picture is wide (840 lines between black bars) until the wall falls, then it opens to the full screen.

Music: Kevin MacLeod (incompetech.com) "Impact Prelude", "Ascending the Vale", "Rising Tide", "Echoes of Time", "Constance", "Thunderbird", "Dreams Become Real", "Inspired", "Impact Andante", CC BY 4.0; Mixkit "Vastness". Earth pictures: NASA Blue Marble / Black Marble (public domain).
