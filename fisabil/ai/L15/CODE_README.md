# Lecture 15: convolution (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/edge.py | the walk of a patch, three maps of a seven, the moved picture, the ring of twelve points | the patches in `kinds`, n |
| sim/find.py | a five hidden in noise, found by a neuron that carries its picture; against the theory | rho, N |
| sim/walk.py | 64 walking neurons with the highest answer of each: slopes, training, test, moved digits | F, K, eta, steps |
| sim/price.py | digits cut in halves, digits upside down | gaps |
| sim/problems.py | numbers of the solved problems | |
| sim/data.py | the three sets, split by people | how many for validation |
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
| slopes against the definition | largest difference 4e-10 | 0 |
| parameters | 8458 | 64 (121 + 1) + 10 (64 + 1) |
| test error | 1.5 % | |
| answers changed by moving the digit, 6000 tries | 0 | 0 |

Times depend on the computer (ours: four cores, 90 s for the training).
