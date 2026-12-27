# Lecture 10: overfitting and generalization (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about a quarter of an hour
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/
    python sim/elephant.py e.png .4  only the elephant, with its trunk moved by .4

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/elephant.py | von Neumann's elephant from four complex numbers | p, eye, the second argument |
| sim/curve.py | twelve noisy points, 1 to 12 parameters, 20000 tables, spring, early stop, more points | n, S (noise), D, f |
| sim/luck.py | a thousand students guess ten tosses | M, n |
| sim/memory.py | ten neurons on 500 digits with true labels and labels by lot, weight decay, more pictures | n, look, lam |
| sim/second.py | N random questions on 1000 digits, shortest solution, small spring | N, lam |
| sim/problems.py | problems 1, 2, 4, 5, 7, 8 of the notes | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the three figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| mean loss, 20000 tables, seen and new | within .001 of bias^2 + sigma^2 (1 -+ d/n) | Theorem 3 |
| twelve parameters on twelve points | loss 0 on the seen, .180 on new values | 0 and 2 sigma^2 = .18 |
| a student gets ten of ten | 64 % of 4000 games | 1 - (1 - 2^-10)^1000 = 62 % |
| the best student on ten new tosses | 4.96 | 5 |
| rank of 500 pictures | 500 | all answers can be learned |
| labels by lot, 10000 steps | 100 % seen, 8 % new | guessing is 10 % |
| descent from zero, k steps | equal to 1 - (1 - 2 eta h)^k within 1e-9 | Theorem 5 |
| best spring for one parameter | .0051 | sigma^2 / (n w^2) = .0052 |
| shortest solution of (3, 4) . w = 10 | (1.2, 1.6), length 2 | Theorem 6 |

The 8 % on new digits belongs to one draw of the labels. With 30 other draws (exact solutions) we found 10.0 % on the average, with a spread of .9 %.
