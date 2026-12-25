# Topological matter: a course in Arabic (32 lectures)

One idea carries the course: a whole number attached to a closed shape cannot change unless something first shrinks to zero.
The full map (order, timing, proofs, simulations, papers) is the course document. This folder holds what every lecture is made from.

    L01/script.txt      the spoken text, one line per row:  id | pause after it (s) | text with full vowels
    L01/en.txt          English captions, one row per spoken line
    L01/scenes/*.js     the board pages and the 3D scenes: every picture is a function of the time alone
    L01/sim/*.py        the simulations (hallbar.py, winding.py, ring.py) and pack.py, which puts their results in one small file for the pictures
    L01/notes/          the written lecture in LaTeX, its figures (figs.py, sketch.tex), six problems with solutions
    L01/cards.py        the cut-out passages of the papers
    L01/sound.json      where music and bells are heard
    L01/page.txt        what the website says about the lecture; L01/publish.txt = the texts of the video page
    engine/             the tools below; board.js = writing and drawing on the board, kit.js = the parts every page shares (logic chain, complex plane, goat, electrons),
                        parts.js = drawings used by several lectures (hand, magnet scanner, coil, battery, lattice, thinking clock), card.js = a cutting from a paper with
                        the words we speak about marked, play.js = turns the list of pages into the film (what is on screen at time t).
                        engine/film = the 3D kit: lib.js (camera, mist, light), meadow.js (ground, hills, sky), wheat.js (a field whose ears lean the way we ask), rope, goat.
                        A lecture's own scenes/kit.js only names the six links of its logic chain; scenes/main.js lists its pages

## The simulations of Lecture 1 (numpy, scipy; about 2 minutes on 4 cores)

    python3 L01/run_all.py OUT                           everything of this and the next part in one run (see L01/CODE_README.md); step by step:

    python3 L01/sim/winding.py SIM/winding.json          noise on the circle, the shifted circle, the cubic polynomial
    python3 L01/sim/ring.py SIM/ring.json                time-dependent Ginzburg-Landau equation on a ring: critical flux, growth rate, heated spot, slow ramp
    python3 L01/sim/hallbar.py gate SIM/gate.npz         Hall resistance of three disordered chips from the Schrodinger equation
    python3 L01/sim/pack.py SIM sim.json                 everything the pictures need

Each one prints the comparison with the formula that is proved in the notes.

## The notes

    python3 L01/notes/figs.py SIM NOTES ; xelatex sketch.tex ; pdfseparate sketch.pdf sketch%d.pdf ; xelatex notes.tex (twice)

## The film

    python3 engine/script.py L01/script.txt full.json                                 text for the voice and for the captions
    python3 engine/lint.py L01/script.txt                                             words the voice breaks, missing vowels: repair them before anything is recorded
    python3 engine/voice/say.py full.json TAKES 0,1,2 ; sh engine/voice/listen.sh full.json TAKES HEARD ; python3 engine/voice/picks.py full.json picks.json HEARD/best.json
                                                                                       three takes of every line, two listeners, the best take (engine/voice/README.md)
    python3 engine/lines.py full.json picks.json LINES                                 trims the takes, sets the level, finds the time of every word
    python3 engine/tl.py full.json tl.json LINES/lines.json                            the clock of the lecture
    sh engine/b.sh L01                                                                 writings and formulas become outlines, the scenes one page
    node engine/shot.js OUT.jpg "102:.3,106:w4,111:e"                                  a sheet of pictures at chosen moments (line 102 at 30 %, 4th word of 106, end of 111)
    node engine/render.js PIECES 1                                                     draws all pictures, 10 s a piece; start it three times to use the whole machine
    python3 engine/mix.py L01 tl.json LINES MUSIC sound.wav ; sh engine/join.sh PIECES sound.wav lecture.mp4
    python3 engine/srt.py full.json tl.json ar.srt ; python3 engine/srt.py full.json tl.json en.srt L01/en.txt

    node engine/layout.js .5 0 END ; node engine/over.js 1.5 0 END                     walks through the lecture and reports writing on writing, writing outside the safe area, lines that run through words
    node engine/poster.js cover.jpg                                                    the cover picture (lectures 1 and 2)

A cue in a scene is a line and a moment in it, never a number of seconds, so the pictures follow the voice when a line is recorded again.

## Publishing

    python3 engine/chapters.py tl.json L01/publish.txt > FOLDER/L01_publish.txt        title, description and chapter times in Arabic and English
    python3 engine/publish.py up L01 2027-01-04T18:00:00Z FOLDER ; ... captions ; ... check     upload with cover, texts and captions, private until the date. Only after the lecture has been approved
    python3 engine/webpage.py L01 FOLDER                                               page.json for the website: titles, results, chapters, files, references, transcript (from L01/page.txt and the notes)

## Credits

Voice: VoxCPM2 (Apache 2.0). Music: Kevin MacLeod, "Long Note Two", "Gymnopedie No. 1", "Dreams Become Real", "Meditation Impromptu 02", "Frost Waltz", "Echoes of Time v2" (incompetech.com, CC BY 4.0).
Short passages of papers are quoted with their source; figure 3d of arXiv:2611.34069 is CC BY 4.0.
