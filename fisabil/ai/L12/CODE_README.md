# Lecture 12: backpropagation (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about five minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/back.py | a network with any number of layers, its loss, and all its slopes from one walk back | BEND, sizes |
| sim/hand.py | the lamp of the stairs with one wrong weight: nine slopes, one step | W, b, X, y, eta |
| sim/order.py | a row times ten tables, from the left and from the right | n, K |
| sim/digits.py | 25450 slopes against the definition, time, 1000 steps on 60000 digits | sizes, the step .3 |
| sim/price.py | time of all slopes over time of the loss, 8 thousand to 1.8 million parameters | n |
| sim/fade.py | the size of delta in ten hidden layers, sigma and rectifier | scale of the weights |
| sim/problems.py | problems 1, 3, 5, 7, 8 of the notes | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the four figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| nine slopes by hand | 1, 1, -1, -1, 1, -1, 2, 1, 1 | the definition, within 2e-10 |
| loss after one step of .05 | .083 | from .5 |
| all 25450 slopes against the definition | largest difference 9e-11 | 0 (largest slope .07) |
| a row times ten tables of 1000 | 1e7 against 9e9 multiplications | same row within 3e-15 |
| all slopes over the loss | about 2 to 3 in time | 3 when only multiplications are counted |
| 1000 steps | 3.1 % error on new digits | starts at 89 % |
| forgetting the gates g' | check fails (.40 of 1.3), loss still falls in 196 of 200 | why the check is needed |

Times depend on the computer (ours: four cores, 42 s for the thousand steps).
