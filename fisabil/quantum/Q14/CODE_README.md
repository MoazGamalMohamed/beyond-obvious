# Lecture 14: the hidden secret (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/bv.py | the guessing game: all amplitudes gate by gate, one use of the function; failed gates and wrong readings for six bits | the errors e2 and er, the number of games shots |
| sim/simon.py | random functions with a hidden number s, given as tables: the quantum computer, an ordinary computer, and outcomes with flipped bits | the number of bits n, the number of functions, the flip probability e |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the circuits and the written lecture | |

The programs do not contain the formulas of the lecture. The errors e2 = 0.0135 and er = 0.0259 are published averages of one of the two chips of the experiment. The program has no loss of coherence, so it wins more often than the real chip (0.75).

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| probability of the right number without errors, n = 1 to 12 | 1 up to 1e-14 | 1 |
| an ordinary player with one use, six bits | 0.031 | 1/32 = 0.031 |
| six bits with errors, average over all 64 numbers | 0.84 | between (1 - e2)^w (1 - er)^6 = 0.79 and 0.85, w ones in s: the chance that nothing fails |
| uses of the quantum computer, n = 10 | 10.8 (statistical error 0.2) | sum over j of 1/(1 - 2^-j) = 10.60 |
| uses of an ordinary computer, n = 20 | 1255 (statistical error 40) | sqrt(pi N/2) = 1283 |
| example with s = 110 | 0.25 for 000, 001, 110, 111, and 0 for the others | 2/N if s.y = 0, otherwise 0 |

Symbols: s secret number, x input, f function, y outcome, n bits, N = 2^n, k uses, s.y sum of the products of the bits without carry, e flip probability of a bit of the outcome, |s| number of ones in s.
