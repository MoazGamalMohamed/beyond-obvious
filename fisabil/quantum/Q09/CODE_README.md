# Lecture 9: a secret key from qubits, BB84 (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about five minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/protocol.py | BB84 photon after photon: two amplitudes for each photon, every outcome drawn by lot with their squares; a listener who measures and sends in any direction; the one-time pad | photons N, directions ANGLES, SEED |
| sim/listener.py | a blind search for the best listener: any meeting of the photon with a memory of two qubits, then the best measurement of the memory | WEIGHTS, STARTS |
| sim/distill.py | correction of errors with parities (Cascade), k bits added into one, weak laser pulses with and without a listener who stops the single photons | GUESS, ERRORS, average photon numbers MU, transmission LOSS |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

No program contains an error rate or a trade-off: they are counted. The formulas of the notes are used in figs.py, and in one printed column of listener.py, only for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| bits left after the sifting | 0.499 | 1/2 |
| error rate Q, nobody listens | 0 | 0 |
| Q, listener who measures at 0, 10, ... 90 degrees from z | 0.249 to 0.252 | 1/4 at every angle |
| share of bits that she guesses at 40 degrees | 0.853 | 1/2 + (cos + sin)/4 = 0.852 |
| no error in 10 compared bits | 0.0560 | (3/4)^10 = 0.0563 |
| best listener of the search at Q = 0.0838 | guesses 0.7773 | 1/2 + sqrt(Q(1-Q)) = 0.7774 |
| 3000 random listeners | all below the curve | D <= 2 sqrt(Q(1-Q)) |
| parities said aloud per bit at Q = 0.011 | 0.099, no error left | at least h(Q) = 0.087 |
| two bits added, each guessed with 0.6 | 0.519 | (1 + 0.2^2)/2 = 0.520 |
| clicks of strong pulses over weak pulses | 8.0 | 0.8/0.1 = 8 |
| the same, single photons stopped | 40.9 | 40.9 |

Symbols: Q error rate, p_E = (1 + D)/2 share of the bits that the listener guesses, D her knowledge, V = 1 - 2Q visibility, h information entropy, r = 1 - 2h(Q) share of the key.
