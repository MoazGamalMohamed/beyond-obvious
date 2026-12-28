# Lecture 27: how language models grow: scaling laws (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            from the 22 training logs kept in results/runs (a few minutes on four cores)
    python run_all.py out full       the 22 trainings themselves first, one after another (about a day on four cores), then the same analysis

Needed: Python 3 with numpy, scipy, torch, matplotlib. No graphics card. `full` also needs pyarrow and the internet once
(the first file of Arabic Wikipedia, about 0.3 GB). For the PDF also XeLaTeX. The trainings can instead run on GitHub, one computer each:
`python sim/jobs.py` writes `fisabil/ai/sim_job.json` for the `ai_sim` workflow, and the logs come back as artifacts.

## What each file does, and what to change

| file | what it does | what you can change |
|---|---|---|
| sim/get.py, sim/text.py | bring the Wikipedia file and turn it into one line of 38 signs (36 letters, space, full stop) | nothing |
| sim/gpt.py | the transformer of Lectures 23 and 24 (the same file) | nothing |
| sim/jobs.py | the list of trainings: for each budget C and shape (L, d, h), D = C / (6 N + 6 L T d) letters, steps = D / 4096; a training is kept with at least 500 steps and no letter read twice | SHAPES, BUDGETS, the batch B |
| sim/train.py | one training from random initial weights (AdamW, learning rate 1e-3, warm-up 300 steps, cosine to a tenth, weight decay 0.1); keeps the test loss on 25 600 unseen letters and the two tests (ة agreement, copying a random string) | the learning rate, `warm`, the tests |
| sim/fit.py | approach 2: a parabola in log10 N through the six trainings of each budget, its vertex N_opt; straight lines log N_opt and log D_opt against log C; jackknife errors | which budgets enter |
| sim/law.py | counts the operations with torch's own counter; approach 3: the surface L = E + A/N^alpha + B/D^beta through all finished trainings (Huber loss on log L, 243 starting points, bootstrap); weighted and local slopes; the surface without the smallest budget; the tests of every training | delta of the Huber loss, the starting grid, nboot |
| sim/pack.py | what the boards and the notes need, and the checks below | nothing |
| notes/figs.py | the three figures: isoFLOP curves, frontier (a, b), abilities (a, b) | colours, sizes |
| notes/notes.tex | the written notes with the theorems and their proofs, problems and solutions | |
| results/runs/*.json | the logs of the 22 trainings, 19 finished and 3 stopped before their last step (from GitHub, one computer each) | |

## The checks (sim/pack.py stops if one fails)

* a + b = 1 to 3e-15 (lemma 2); the vertex formula against the parabola: 0.
* Torch's counter: forward = 2 N_mat + 4 L T d per letter exactly, backward = 2 x forward exactly; the rule (6 N + 6 L T d) D is 1.5 to 4.8 % below the full count.
* The surface minimized numerically on D = C / 6N at 40 budgets from 1e14 to 1e24: the slope equals beta / (alpha + beta) to 4e-9 (theorem 4).
* At the optimum the two shrinking terms stand in the ratio beta / alpha, to 2e-8 (lemma 5); 2^(1/gamma) recomputed.
* The two methods agree: 0.745 and 0.731 with all budgets; 0.582 and 0.582 without C = 1e14.
* Limits: E below every measured test loss, and every test loss below log2 38 = 5.25 bits; Llama 3: 6 N D = 3.79e25 against the reported 3.8e25.

## What the numbers say (stored run)

* Vertices: N_opt = 4.7e5, 1.3e6, 2.6e6 weights at C = 1e14, 3e14, 1e15; letters per weight 76, 30, 24. A factor 2 off the vertex costs at most 0.038 bit.
* Approach 2 on all three budgets: a = 0.745; approach 3 on all 19 finished trainings: a = 0.731 (alpha 0.18, beta 0.49).
* Without the smallest budget (its largest model trained 529 steps, 300 of them warm-up): a = 0.58 in both methods, alpha = 0.34.
* Halving the loss above E multiplies the compute by about 200 (all budgets) or 35 (without the smallest).
* Spearman rank correlation of the ة agreement with -L: 0.86, with N: 0.04. Copying: 0.71 and 0.52.

The methods are those of Kaplan et al. 2020 and Hoffmann et al. 2022 (approaches 2 and 3); the explanation of the small-budget exponent follows
Porian et al. 2024 and Pearce and Song 2024. Text: Arabic Wikipedia, dump of 1 November 2023, CC BY-SA.
