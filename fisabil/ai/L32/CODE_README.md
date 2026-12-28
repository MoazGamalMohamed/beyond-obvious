# Lecture 32: how a model runs on a phone (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything with the trained models kept in results/models: about an hour and a half on four cores
    python run_all.py out models     the eight models themselves first (the training of Lectures 24 and 27): about two days on four cores
    python run_all.py out stored     no computing: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, torch, matplotlib, pyarrow. No graphics card. For the PDF also XeLaTeX. The letters of Arabic Wikipedia (CC BY-SA) are downloaded once.

Notation (the same in the code, on the boards and in the notes): t the time of one letter, b the bits of a weight, N the weights read for one letter, W the memory bandwidth (bytes per second),
F the speed of the processor (operations per second), m the letters served by one reading, t = b N / (8 W m); Delta the step between two levels, e the rounding error, S the test loss (bits per letter),
g its gradient, H its Hessian, K the curvature sum in Delta S = K / (2 (2^b - 1)^2); p the distribution of the big model (teacher), q of the small one (student, draft);
f_i the share of the letters of expert i, P_i its mean probability at the router, n_eff = 1 / sum f_i^2; gamma the letters in a draft, alpha the probability of acceptance, L = 1 + alpha + ... + alpha^gamma.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/roof.py | measures W, F and the time of one layer of 16384 x 16384 weights for m = 1 to 512 letters (run it on a quiet computer) | n, the list of m |
| sim/bits.py | rounds the weights of the trained models in groups, measures the error, the variance of the outputs and the test loss; measures K once with Hessian-vector products | BITS, G (weights in a group) |
| sim/draft.py | speculative decoding with our models, the count of accepted letters, the test of the distribution of two letters, the simpler rule that fails | GAMMAS, PROMPTS, LETTERS |
| sim/teach.py | the same student trained on the letters, on the teacher's distribution, and on fresh text | D (letters of text), steps |
| sim/experts.py | the same model with one feed-forward network, with eight experts, and with eight experts without the penalty | E, lam, steps |
| sim/gpt.py, sim/common.py, sim/train.py | the model of Lecture 23, the letters and the test text, the training of Lectures 24 and 27 | |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems. No measured number is typed by hand: figs.py writes them into numbers.tex | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| mean square error of a rounded weight, 3 to 8 bits | Delta^2 / 12 | equal to within 0.1 % |
| variance of the output error, 3 to 8 bits | the sum of the variances | equal to about 1 % |
| rise of the test loss at 4 and 3 bits | K / (2 (2^b - 1)^2) with K = 7.4 +- 0.2: 0.017 and 0.076 bits | 0.018 and 0.084 |
| the same at 2 bits | 0.41, but the displacement is no longer small | 0.80: the harmonic approximation fails |
| share of accepted letters (draft of 8.1 x 10^5 weights, gamma = 4) | the common area of p and q: 0.826 | 0.820 |
| letters of one reading, gamma = 4 | the geometric series: 3.54 | 3.48 |
| distribution of two letters after a fixed beginning, 10^6 samples | that of the big model; a sample of this size differs by 0.0074 from chance alone | 0.0078 (chi-square test: p = 0.51) |
| the simpler rule | distance 0.214 from p | 0.213, and it does not shrink with more samples |
| speeds of this computer (4 cores) | none: W and F are measured | W = 6.0 x 10^10 bytes/s, F = 6.2 x 10^11 operations/s |
| time of the layer, 1 letter | at least 4 N / W = 0.0178 s | 0.0182 s |
| time of the layer, 16 letters | at least 0.0178 s (one reading for all) | 0.0345 s: 1.9 times the time for 16 times the operations |
| time of the layer, 256 and 512 letters | at least 2 N m / F = 0.221 and 0.442 s | 0.215 and 0.428 s (F itself is known to 3%) |
| gradient of the student's scores from the teacher's distribution | q - p | equal to 2 x 10^-16 |
| variance of the gradient that the letters add | 1 - sum p^2 = 0.5147 per letter (1000 random letters at every place) | 0.5144 |
| test loss of the student after 4000 steps, bits per letter | none: a measurement | 2.80 from the letters, 2.69 with new text at every step, 2.64 from the teacher's distribution on the same letters (teacher: 2.00) |
| operations per letter, dense and 8 experts | the router adds 2 x 64 x 8 x 2 = 2048 | 2.670 x 10^5 and 2.691 x 10^5 |
| effective number of experts (layers 1, 2) | between 1 and 8; the penalty pushes to 8 | 7.7, 7.7 with the penalty; 1.0, 2.3 without it |
| test loss after 6000 steps, bits per letter | none: a measurement | 2.86 dense, 2.64 experts with the penalty, 2.71 without it |
