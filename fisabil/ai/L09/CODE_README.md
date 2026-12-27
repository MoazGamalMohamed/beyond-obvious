# Lecture 9: classification and probability (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, under a minute after the pictures are there
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/flights.py | the 23 shuttle flights: straight line, logistic curve by descent and by Newton's method, 95 % likelihood range, flights drawn again by lot, the seven damaged flights alone | F, D (your own table), eta |
| sim/losses.py | best p for three losses, a coin, steps of a confident wrong neuron with two losses, two bells counted | starts, eta, bells |
| sim/digits.py | ten neurons with softmax on 60000 digits, calibration, noise pictures | eta, size of the batch, rounds |
| sim/leave.py | problems 2, 3 and 8 of the notes | numbers of the test |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the three figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| curve of the 23 flights, Fahrenheit | 15.0429 - .2322 T | the published fit of this table |
| descent and Newton's method | the same parameters within 1e-5 | |
| p at 31 F | .9996, range .80 to 1 | |
| best p for "yes" seven times of ten | log .70, square .70, distance 1 | .7, .7, 1 (Theorem) |
| steps from s = -8 to p > .9, eta = 1 | log 19, square 1542 | square about exp(8) / 2 = 1490 |
| two bells of width 1 at 0 and 2, 3 : 1 | share of the first class within .0035 of the curve | w = 2, b = -3.10 |
| slopes against finite differences | 1e-11 | 0 |
| start of the ten neurons | loss 2.3026 | ln 10 |
| after 20 rounds, 10000 new digits | loss .136, 96.3 % right | |
