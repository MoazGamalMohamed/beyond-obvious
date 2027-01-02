# Invitation Shorts (Fi Sabil al-Ilm)
Self-contained vertical Shorts taken from a finished lecture or film. Each explains one complete idea, then invites once, lightly, to the full video.

- `lines.json` every spoken line (101-112 = FS-E101, 201-213 = FS-E102): id, voice, vowelled text, shown text, manner
- `src/` FS-E101 (topology, lecture 1): `goat.js` shots, `cap.js` captions and big words. Needs `film/` = fisabil/topology/engine/film with W = 1080, H = 1920 in lib.js, and the fonts in `out/`
- `detective/v1.js` FS-E102: runs on the detective engine (fisabil/anime, branch claude/project-thread-wp3isv) with W = 1080, H = 1920 in engine.js and the caption call in kit.js sent to `window.capv`
- Voice: fisabil/topology/engine/voice (say.py, listen.sh), then `mk1.py` / `mk2.sh` build the clocks
- Sound: `mixs.py` with `cue1.py` / `cue2.py`; music by Kevin MacLeod (incompetech.com), CC BY 4.0
- Picture: `b.sh goat 1`, `render.js`; the detective one with render3.js of its engine
- `texts.md` title, description, tags, first comment of each

- FS-E103 (quantum, lecture 1) `src/path.js`, FS-E104 (AI, lecture 2) `src/lemon.js`, FS-E105 (detective film 2) `detective/v2.js`: lines in `lines_e103_105.py` (301.., 401.., 501..), clocks `mkb.py` / `mk5.sh`, `sheet.sh` = stills of every line, `join.sh` = final file + loudness

Rules: one idea with its answer, never a trailer; the first picture is already the riddle; captions without vowel marks; the invitation names the full video and never says «بكرة»; goes out after the full video is public.
