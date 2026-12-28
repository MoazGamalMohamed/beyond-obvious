# Lecture 22: the transformer block (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about fifteen minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card, no data to download. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/net.py | the transformer block, written from the formulas; every piece can be taken away | level, add, m |
| sim/facts.py | 4000 facts with random answers: attention alone, or attention and a feed-forward network | E, Q, A, d, m |
| sim/tower.py | networks without residual connections, with them, with them and layer normalization: scale of the vector, gradient, training | d, h, m, number of layers, training steps |
| sim/repeat.py | a new name: one layer, two layers, and one weight set to zero | N, n, S, d, training steps |
| sim/checks.py | the theorems against numbers that do not use them, a two-layer network written by hand, numbers of the solved problems | |
| sim/more.py | the derivative of GELU, a feed-forward network written by hand that copies its input, the residual stream as a sum | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| 500 facts written by hand in 500 hidden neurons | error 4e-15 | 0 |
| gradient through 48 layers, rho = 0.1, residual connections | 0.87 to 1.29 | between 0.006 and 97 |
| D1 + D4 = D2 + D3 in 3000 one-layer networks | no exception | equal |
| derivative of GELU at -1 | -0.083 | -0.083 (formula) |
| a feed-forward network of 2d hidden neurons written by hand that copies | error 4e-16 | 0 |
| two layers written by hand, all words new | 100 % | 100 % |
| two trained layers: new words, known words | 79 %, 97 % | far above 11 % |
| one layer | 12 % | 11 % (a random choice) |
| GPT-2 small, weights | 124 439 808 | 124 million |
