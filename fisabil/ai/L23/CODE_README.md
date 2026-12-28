# Lecture 23: how a GPT model generates text (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about forty minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pyarrow. No graphics card. The text (Arabic Wikipedia, 260 MB) is fetched once; WIKI=folder uses a copy that is there (from Lecture 19). For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/gpt.py | the whole model, architecture of GPT-2, with the causal mask and stored keys and values | V, T, d, h, L, mask |
| sim/cheat.py | three networks learn the next letter: without the causal mask; with it; with it, but the loss at the last letter only | T, d, h, L, B, STEPS |
| sim/look.py | the trained network examined: one letter changed, probabilities after every layer, stored keys and values | the phrases |
| sim/pieces.py | byte pair encoding learned on Arabic; the pieces of GPT-2 on one sentence | number of merges |
| sim/count.py | the weights of GPT-2 and GPT-3, by formula and by the code | sizes |
| sim/checks.py | the theorems against numbers that do not use them, numbers of the solved problems | |
| sim/get.py, sim/text.py | bring the text; make it one line of 38 signs | which letters are used |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| change of the output at an earlier letter when a later letter is changed | 0 | 0 |
| loss of a text, mean loss of its training examples one by one | equal to 1e-15 | equal |
| generating with stored keys and values | same scores to 1e-16 | equal |
| loss before training, 38 signs | 5.30 to 5.39 bits | log2 38 = 5.25 and a little more |
| GPT-2 small, weights | 124 439 808 | 124 million |
| GPT-3, weights | 174 604 259 328 | 175 billion |
