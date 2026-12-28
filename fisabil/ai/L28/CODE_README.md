# Lecture 28: the limits of the model: hallucination, calibration, alignment (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about an hour on four cores
    python run_all.py out stored     no training: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card. For the calibration test also the model of Lecture 24
(`MODEL=.../big.pt`, made by `../L24/run_all.py`) and its letters (`WIKI=folder` with `letters.npy`); without them the stored
`results/calib.json` is used. For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/gpt.py | the model of Lecture 23 (GPT-2 architecture; keys positions, embedding, layers) | V, T, d, h, L |
| sim/facts.py | 4000 invented people, 12 birth months at random, 12 000 sentences with rates λ_i ∝ i^(-1.1); the model learns them; Good-Turing N1/N against the true missing mass; error by mentions; calibration; grading with and without the threshold t | M, N, S (=1.1), steps (run_all: FACT_STEPS; the check FACT_LONG = 20000 gives facts_long.json), t0 (=0.75) |
| sim/calib.py | the Lecture 24 model on 51 200 positions of text it never saw: confidence against accuracy, ECE, at temperatures τ = 0.5 … 2 | windows, τ list |
| sim/align.py | (1) the KL-tied goal J and its Boltzmann optimum, by gradient ascent; (2) DPO from 10² … 10⁵ pairs; (3) Goodhart: answers with quality g and length ℓ, true reward r = g + 3ℓ − ℓ², reward models A (u g + w ℓ) and B (+ v ℓ²) fitted by Bradley-Terry with Newton's method, 32 runs each; the derivative law checked by finite differences | K, β, pairs n, SEEDS, the true reward, the reference slope 1.5 |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| Good-Turing N1/N against the true missing mass | equal up to Σλ²(1−λ)^(N−1) | 0.081 against 0.084 |
| error on people never mentioned | guessing, 11/12 = 0.92 | 0.90 |
| total error against sr·11/12 (Kalai et al.) | close | 0.076 against 0.075 |
| best answer threshold, binary grading | 0 (always answer) | 0 |
| ECE of the Lecture 24 model at τ = 1 | small (proper scoring rule) | 0.011; 0.17 at τ = 0.5; 0.26 at τ = 2 |
| gradient ascent on J against π_ref e^{r/β}/Z | equal; J = β ln Z | largest difference 1.3e-12 |
| DPO: correlation of β ln(π/π_ref) with r | → 1 with many pairs | 0.40, 0.45, 0.95, 0.99 for 10², 10³, 10⁴, 10⁵ |
| derivative law dE[r̂]/dλ = Var, dE[r]/dλ = Cov, λ = 1/β | exact | relative difference 3e-9 |
| reward model A: true reward | increases, then decreases | largest value 2.2, end −0.6 (below π_ref's 0.87), 32/32 runs, same for 300 and 10⁴ pairs |
| reward model B: true reward | increases to near the largest possible value | 4.28, no decrease |

The invented facts follow the arbitrary-facts model of Kalai, Nachum, Vempala & Zhang (2025, arXiv:2509.04664), made small enough to know its truth.
The facts model is trained for about a hundred passes over its text, so it is overconfident on people it never saw (confidence 0.75, accuracy 0.10);
this is why the best threshold under the penalized grading is 0.96 and not 0.75.
