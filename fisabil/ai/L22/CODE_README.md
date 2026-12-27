# Lecture 22: the transformer block (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about fifteen minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card, no data to download. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/net.py | the transformer block, written from the formulas; every piece can be taken away | level, add, m |
| sim/facts.py | 4000 facts written by lot: only looking, or looking and thinking | E, Q, A, d, m |
| sim/tower.py | towers that replace, add, add and level: size of the arrow, message of the error, learning | d, h, m, floors, lessons |
| sim/repeat.py | a name met once: one floor, two floors, and a link that is cut | N, n, S, d, lessons |
| sim/checks.py | the theorems against numbers that do not use them, a two-floor network written by hand, numbers of the solved problems | |
| sim/more.py | the slope of GELU, a feed-forward part written by hand that copies, the notebook equation | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| 500 facts written by hand in 500 cells | error 4e-15 | 0 |
| message through 48 floors, rho = 0.1, adding | 0.87 to 1.29 | between 0.006 and 97 |
| D1 + D4 = D2 + D3 in 3000 one-floor networks | no exception | equal |
| slope of GELU at -1 | -0.083 | -0.083 (formula) |
| a feed-forward part of 2d cells written by hand that copies | error 4e-16 | 0 |
| two floors written by hand, all signs strangers | 100 % | 100 % |
| two floors that learned: strangers, known signs | 79 %, 97 % | far above 11 % |
| one floor | 12 % | 11 % (a guess) |
| GPT-2 small, weights | 124 439 808 | 124 million |
