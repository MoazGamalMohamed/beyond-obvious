# Invitation Shorts FS-E106 to FS-E149 (January 19 to April 29, 2027)

One complete idea per Short, one light invitation to the full lecture or film at the end. Air dates: `../PLAN.md`.

- `scripts/eAAA_BBB.py`: the lines (id = short * 100 + line; spoken text with vowels, shown text). `mk.py SET` writes what the voice reads and what the listeners expect.
- `scripts/rec.sh SET TAKES [IDS]`: voice and listening check. `q.sh` and `rq.sh` work through a list of recordings and films, one heavy job at a time.
- `scripts/ck.py SET`: best takes, trimmed lines, word times, clock. `ckd.py SET N`: the same for the detective Shorts.
- `src/k.js` (kit) + `src/eN.js` (one file per lecture Short), `detective/dk.js` + `detective/vN.js`.
- `scripts/go.sh N`: film, sound (`autocue.py`: every page change and jump of the picture gets its sound) and loudness. `godet.sh N` for the detective Shorts.
- `scripts/texts.py OUT FIRST LAST`: posting texts with sources.
