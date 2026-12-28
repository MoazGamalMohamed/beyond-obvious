# Lecture 15: convolution (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about ten minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/edge.py | a filter at every place, three maps of a seven, the moved picture, the ring of twelve points | the patches in `kinds`, n |
| sim/find.py | a five hidden in noise, found by a filter whose weights are its picture; against the theory | rho, N |
| sim/walk.py | 64 filters and the maximum of each map: derivatives, training, test, moved digits | F, K, eta, steps |
| sim/waves.py | what the difference and the mean of two neighbours do to each wave, measured; the frequency of a row of atoms and springs from Newton's equation | n, dt |
| sim/pool.py | the same network with the mean of each map instead of its maximum, with and without a rectifier; the error on a larger page | GAIN, STEPS (environment) |
| sim/price.py | digits cut in halves, digits upside down | gaps |
| sim/problems.py | numbers of the solved problems | |
| sim/data.py | training, validation and test pictures, split by writers | how many for validation |
| sim/pack.py | one small file with what the drawings need | |
| results/shift.json | the network of Lecture 13 on moved digits, measured by the code of that lecture | |
| notes/figs.py | the five figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| moved picture against moved map | 0 | 0 |
| free weights on a ring of 12 | 12 | n |
| peak at the right place, in units of the noise | 9.8 | 8, give or take about 1 or 2 |
| amplitude of a wave after the difference of neighbours, against 2 sin(k/2) | 3e-15 | 0 |
| frequency of the row of atoms against 2 sin(k/2) | 1e-6 | 0 |
| error with the mean of the map, same page and larger page | 2.4 %, 39 % | |
| derivatives against the definition | largest difference 4e-10 | 0 |
| parameters | 8458 | 64 (121 + 1) + 10 (64 + 1) |
| test error | 1.5 % | |
| classes changed by moving the digit, 6000 tries | 0 | 0 |

Times depend on the computer (ours: four cores, 90 s for the training).
