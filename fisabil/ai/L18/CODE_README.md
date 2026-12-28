# Lecture 18: a recurrent network, and why it forgets (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about twenty-five minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card, no data to download. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/cells.py | the two networks written out: plain, and with a gate; Adam; gradient clipping to length 1 | d, where the gate starts (`shut`), size of W at the start |
| sim/recall.py | the first letter, T letters without meaning, the question | T, steps, number of first letters K |
| sim/latch.py | one recurrent neuron: fixed points, derivative, largest constant input, life with noise, the hysteresis loop | w, size of the noise |
| sim/slope.py | length of dL/dh(t) along the text, with a check against the definition | T |
| sim/gate.py | a marked number to keep; the values of the gate z | T, d |
| sim/bag.py | n digits read and said again by one hidden state of d numbers | n, d, steps |
| sim/problems.py | numbers of the solved problems, found by running, not from the formulas | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| derivative of one neuron at its stable fixed point, w = 2 | .1664 | w (1 - h h) = .1664 |
| largest constant input, w = 2 and 1.25 | .5328, .0778 | theorem 3: .5328, .0778 |
| dL/dh against the definition | equal to three digits | equal |
| first letter after 20 letters, plain | 12 % | guessing is 12.5 % |
| first letter after 100 letters, with a gate | 100 % | |
| marked number: plain, always 0, with a gate | .585, .577, .007 | |

Times are for one core.
