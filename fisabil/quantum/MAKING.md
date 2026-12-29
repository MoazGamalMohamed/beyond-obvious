# How a quantum lecture is made (the way Lecture 1 was made, Dec 28 2026)

Names: `NN` = lecture, folder `QNN` (Q01, Q02, ...), delivered files `LNN_*`. All commands are run in `fisabil/quantum`.
`TMPD` = folder of the working files, `BUILD` = the built pages, `NODE_PATH` = the folder with playwright.

## 1. Text
1. `QNN/script.txt`: `id|gap after it|text with all vowels`; English names are rows `9xxx|gap|en:...` right after the Arabic definition. About 140 rows, every row shorter than 20 s.
2. Every ة inside a phrase is written `ة+` with the right case vowel; before a pause it is `ةْ`.
3. Terms first: every term of the lecture is in `terms.json` with its dictionary (`engine/terms.py`), before anything is recorded. A term that can be confused also gets its English name, spoken or on the board.
4. `python3 engine/lint.py QNN/script.txt`, then `python3 engine/script.py QNN/script.txt $TMPD/full.json`.

## 2. Voice (GitHub's free computers, 2 at a time)
1. Push `voice_cpu.json`: `{"jobs": [{"name": "qNN", "lectures": ["QNN"], "takes": 6, "keep": 3, "machines": 6}]}`; about 3.5 hours; the takes come as artifacts `qNN-0` to `qNN-5`.
2. `engine/voice/english.py` (names) and `engine/voice/taa.py` (the t of ة, measured in the sound), then `engine/voice/choose.py QNN picks.json FOLDERS ta=... en=...`.
3. `engine/lines.py $TMPD/full.json picks.json $TMPD/lines`, then `python3 engine/voice/pauses.py $TMPD/lines` (pauses at the punctuation marks), then `engine/tl.py $TMPD/full.json $TMPD/tl.json $TMPD/lines/lines.json`.

Known traps: the listeners cannot hear tanween on ة (measure it with taa.py); `كُلَّ مَرَّةٍ بِـ` swallows the ة in every take, so write the sentence in another way;
single lines can be recorded here with `HALF=1` (`engine/voice/say.py`), but never while pictures are being drawn (memory); when a line is recorded again after the
pages are filmed, change the gap after it so that the clock of the following lines stays the same, and film only its own pages again.

## 3. Pictures
1. `QNN/scenes/*.js`; the pages can be drawn before the voice exists (`tl.py` without `lines.json` invents the clock). Reuse `kit.js` (mzi, dial, vec, barV, gate, pbox) and `lab3d.js`.
2. The simulation writes `$TMPD/sim.json`; it must not contain the formula that it tests.
3. `sh engine/b.sh QNN`; stills: `COLS=3 TW=800 TH=450 node engine/shot.js OUT.jpg "=12.5,=80" 0.42`.
4. Checks: `engine/starts.js`, `ends.js`, `layout.js .5`, `over.js 1.5 FROM TO`. Take their reports seriously, and look at EVERY page at 800 pixels width or more: small contact sheets hide misplaced frames and labels on lines.
5. Look at the physics of every drawing: one photon at a time, the right device (a Hall bar is not a superconducting qubit), direction and sign. Number labels are neutral plural headings («عدد الفوتونات»), so that the grammar is right for every number.
6. `node engine/render.js FILM 1` in 4 processes (pieces of 10 s, about 20 s each, `FILM/lock` divides the work). To film a piece again, remove `pNNNN.mp4` and `lock/NNNN`.

## 4. Sound, joining, texts
1. `python3 engine/mix.py QNN $TMPD/tl.json $TMPD/lines MUSIC $OUT/mix.wav`: about -14.5 LUFS, true peak below -1.5 dB, no steady tone.
   Music: incompetech.com (CC BY), `music/royalty-free/mp3-royaltyfree/NAME.mp3`, names in `QNN/sound.json`, credit in the description.
2. `sh engine/join.sh FILM mix.wav LNN_video.mp4`; then decode the whole film once and look at pictures taken from it.
3. `engine/srt.py` (Arabic, and English with `QNN/en.txt`), `engine/poster.js` (cover), `engine/chapters.py`, `engine/codezip.sh`, `engine/webpage.py LNN FOLDER` (page.json).
4. Notes: `QNN/notes/notes.tex` with xelatex (needs texlive-lang-arabic for bidi.sty).

The chosen voice lines and the clock of every finished lecture are kept in the project folder `studio/quantum_course/_work/LNN_build.tar`; with them and this folder the film can be made again.

## After the recording: the short scripts in engine/run (used from lecture 6 on)
In this order, with BLD = the build letter or number (bldBLD.sh) and Q = the folder: `choose.sh BLD Q JOBNAME` (best take of every line), `addlines.sh BLD Q TAG` (cut only the lines not cut yet; TAG = a new digit 3 to 9 each time),
`hearlist.sh BLD Q "ids"` (free transcription of the doubtful lines), `mergelines.sh BLD Q` (all lines and the clock), `sh engine/b.sh Q`, `node engine/ends.js`, `python3 addpause.py Q/script.txt TIME:SECONDS ...` (longer pause before a page leaves too early; then the clock and the build again),
`startfilm.sh BLD`, `python3 engine/mix.py ...`, `look.sh FILM OUT.jpg FIRST LAST` (two pictures of every piece), `joincheck.sh BLD LNN`, `deliver.sh LNN Q BLD`. They expect the folders of /home/user/work.
