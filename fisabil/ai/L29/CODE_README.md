# Lecture 29: step by step, what does the writing give? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about an hour on four cores
    python run_all.py out stored     no training: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card and no data: the questions are drawn at random. For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/gpt.py | the model of Lecture 23, the transformer (GPT-2 architecture) | V, T, d, h, L |
| sim/cups.py | the game: five cups, a ball, K swaps; the text of the step-by-step version and of the direct-answer version; training; writing | N (cups), K |
| sim/direct.py | trains one of the two versions and tests it on 20 000 new questions, position by position | kind, layers L, seed, training steps |
| sim/theory.py | every formula of the notes, checked without any network: the law of an unfollowed swap, the round formula against transfer matrices and against drawn chains, votes, the commutator series for 3, 4 and 5 cups (solvable or not) | k, ε |
| sim/votes.py | a careless model (step error ε = 0.2) and the direct-answer version: n attempts vote (majority voting, self-consistency) | ε, k, list of n |
| sim/learn.py | a careless teacher is imitated; then rounds: keep the attempts whose LAST place is right, learn them, again | k, ε0, M (questions per round), rounds |
| sim/short.py | the same for chains of k = 32 steps, but the verifier lifts the cup early: after 4, 8, 16, 32 places (curriculum learning) | ladder, each |
| sim/touch.py | the steps changed by hand: one written place is changed; or the past swaps are wiped out (faithfulness) | t |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| the step-by-step version, one layer, 24 swaps | no error (one layer is enough, notes, theorem 5) | 1.0000 at all 24 places |
| the direct-answer versions, one to four layers | follow a few swaps, then 1/5 | last place with P ≥ 0.95: 3, 5, 5, 5; P(24) = 0.19 to 0.20 |
| one swap that is not followed | (P − 1/5) multiplied by 1/2 | equal to 1e-16 (transfer matrix) |
| step error among the kept attempts | ε(1−λ^(k−1))/(1+4λ^k), λ = 1 − 5ε/4 | formula against exact matrices 3e-15; network: every round on the curve, no fitted number |
| rounds, k = 8 | ε falls like its square | 0.20, 0.12, 0.041, 0.0037, 1e-4 |
| rounds, k = 16 | slow, then sudden | 0.20 … 0.055 in six rounds, then 0.017, 0.0015, 1e-4 |
| rounds, k = 32 | nothing (λ^32 = 1e-4) | 0.20 in every round |
| 321 votes, k = 8, ε = 0.2 | 0.987 (from the five chances alone) | 0.988; the direct-answer version stays at 0.34 |
| one written place changed by hand | the end follows the written text | 100 % in 5000 questions |
