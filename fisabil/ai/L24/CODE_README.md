# Lecture 24: training a small language model from scratch (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four and a half hours on four cores
    python run_all.py out stored     no training: problems, figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pyarrow. No graphics card. The text (Arabic Wikipedia, 260 MB) is fetched once; WIKI=folder uses a copy that is there (from Lecture 19). For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/gpt.py | the model of Lecture 23 (GPT-2 architecture) | V, T, d, h, L |
| sim/train.py | one training: random samples of the text, cross-entropy, AdamW, warmup 300, cosine to 10 %, clipping at 1; along the way the test loss, first letter / inside a word, agreement, copying, generated text | L d h T steps lr batch data (arguments) |
| run_all.py | the four trainings big, mid, small, little | RUNS |
| sim/tables.py | Witten-Bell counting models, k = 0..6 letters of context, on the same test text | k, letters counted |
| sim/bench.py | the trained models on the test of Lecture 19 | windows |
| sim/checks.py | first loss against the second-order formula, letters used, cost 6ND, copy chance, steps at which each counting model is passed, overfitting | |
| sim/problems.py | the numbers of the solved problems, each from its definition, with a simulation for problem 3 | |
| sim/pack.py | the numbers the board pages of the film need | |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solutions | |

## What you should see

| Check | Expected | Got |
|---|---|---|
| first loss, log2 38 + var/(2 ln 2) | 5.35 | 5.37 |
| share of the text never used, e^(-0.299) | 0.742 | 0.742 (simulated) |
| H0, H1 of the two-symbol chain | 0.918, 0.667 | 0.918, 0.667 (counted) |
| 6ND for GPT-3 against the paper | 3.14e23 | 3.15e23 |
| big model, test of Lecture 19 | below the best counting model 2.171 | 1.96 bits |
| little model (1M letters) | test loss increases after its smallest value | best 2.60 at step 3000, end 3.19 |
