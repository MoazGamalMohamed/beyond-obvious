# Lecture 21: self-attention (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about ten minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, torch, matplotlib. No graphics card, no data to download. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/net.py | sine and cosine positions, multi-head self-attention and the network, written from the formulas | base of the frequencies |
| sim/neighbours.py | the previous and the next name: no positional encoding, one head, two heads | N, n, d, STEPS |
| sim/pronoun.py | the bag and the car: one layer, two layers | d, STEPS, layers, heads |
| sim/depth.py | layers on layers, with and without adding | L, d |
| sim/checks.py | the theorems against numbers that do not use them, numbers of the solved problems | |
| sim/more.py | one attention step with the real vectors of Lecture 17 on a word with two meanings; the score after rotating the query and the key | the sentences, d |
| sim/vectors17.json | the vectors of nineteen words from Lecture 17 (learned from Arabic Wikipedia, text CC BY-SA) | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| reordered words, reordered outputs | equal to 1e-15 | equal |
| both positions moved together after the rotation, 2000 random pairs | the score changes by less than 1e-11 | 0 |
| a head written by hand finds the word before it | 399 of 399 places | all |
| output matrices that let one head give both answers | none for 21 choices of the weights | none |
| one head: before, after | 12 %, 100 % (or the other way round) | one side only |
| two heads: before, after | 100 %, 100 % | both |
| the bag and the car | 50 % with one layer, 100 % with two | 50 %, 100 % |

Times are for one core.
