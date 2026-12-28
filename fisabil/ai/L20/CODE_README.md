# Lecture 20: attention (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about twenty minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card, no data to download. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/pairs.py | reads numbers of two digits, writes them in Arabic words, from one fixed-length vector (bag) or with attention (look) | D, steps, how many numbers |
| sim/look.py | the task of Lecture 18 (the letter to remember) with one attention step at the end, no gate | T, steps |
| sim/cells.py | the plain and the gated network of Lecture 18 | |
| sim/scale.py | why divide by the root of d | n, d |
| sim/many.py | how many pictures the Hopfield matrix and attention can restore | d, part of flipped signs |
| sim/problems.py | numbers of the solved problems, checks of the theorems by moving numbers | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| derivative of the weights, d = 1024, without the root | 16 times smaller than at d = 1 | |
| eight numbers on a page | 38 % with one vector, 100 % with attention | |
| letter to remember after 100 empty letters, one attention step | 100 % after 200 steps | guessing 12.5 % |
| gradient at a hidden state against theorem 3 | equal to 1e-10 | equal |
| derivative of the output with respect to the query against theorem 4 | equal to 1e-11 | equal |
| pictures found half of the time, d = 20 | 2800 | ln 2 / P = 3400 |

Times are for one core.
