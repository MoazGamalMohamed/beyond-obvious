# Lecture 24: training a small language model from scratch (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four and a half hours on four cores
    python run_all.py out stored     no training: problems, figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pyarrow. No graphics card. The text (Arabic Wikipedia, 260 MB) is fetched once; WIKI=folder uses a copy that is there (from Lecture 19). For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/gpt.py | the machine of Lecture 23 (GPT-2 architecture) | V, T, d, h, L |
| sim/train.py | one training: pages by lot, cross entropy, AdamW, warmup 300, cosine to 10 %, clipping at 1; snapshots of exam, start/inside, agreement, copy, writing | L d h T steps lr pages data (arguments) |
| run_all.py | the four trainings big, mid, small, little | RUNS |
| sim/tables.py | Witten-Bell counting tables k = 0..6 on the same exam pages | k, letters counted |
| sim/bench.py | the trained machines on the exam of Lecture 19 | windows |
| sim/checks.py | first loss against the second-order formula, letters seen, cost 6ND, copy chance, ladder, memorizing | |
| sim/problems.py | the numbers of the solved problems, each from its definition, with a simulation for problem 3 | |
| sim/pack.py | the numbers the board pages of the film need | |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solutions | |

## What you should see

| Check | Expected | Got |
|---|---|---|
| first loss, log2 38 + var/(2 ln 2) | 5.35 | 5.37 |
| share of text never asked, e^(-0.299) | 0.742 | 0.742 (simulated) |
| H0, H1 of the two-symbol chain | 0.918, 0.667 | 0.918, 0.667 (counted) |
| 6ND for GPT-3 against the paper | 3.14e23 | 3.15e23 |
| big machine, exam of Lecture 19 | below the best table 2.171 | 1.96 bits |
| little machine (1M letters) | exam rises after its best point | best 2.60 at step 3000, end 3.19 |
