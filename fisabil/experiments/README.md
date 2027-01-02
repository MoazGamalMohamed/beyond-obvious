# «ماذا قال الجهاز؟» (What did the instrument say?)
One real experiment per film, standard Arabic. `X01/`: the gold foil experiment (Geiger & Marsden 1913). `X02/`: the resistance of mercury disappears (Kamerlingh Onnes 1911).
`script.txt` holds the text and the source of every number, `scenes/` the pictures, `en.txt` the English captions, `sound.json` the music.
`engine/`: `core.js` (canvas, text, 3D helpers), `app.js` (the 1913 instrument after Fig. 1), `build.sh`, `shot.js` (stills), `render.js` (film in pieces of 10 s), `X01/check.py` (independent simulation against the measured table).
`still.js` (finds pictures that stand still), `fin.sh` (voice chosen: sound, film, captions, cover, texts, checks in one go), `publish.py` and `playlist.py` (YouTube).
Voice, clock, mix and captions come from `fisabil/papers/engine` on branch claude/project-thread-0bsr3w.
Nothing goes public before moaz approves.
