# Lecture 17: Shor's algorithm (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/shor.py | the whole algorithm: remainders, measurement, Fourier transform, continued fraction, test, greatest common divisor | the list of numbers `S`, the counting qubits `t` |
| sim/order.py | good bases counted one by one; length of the ring; continued fractions with too few counting qubits | the range of N, the bits n |
| sim/ions.py | the experiment with five ions, gate after gate, one counting qubit used three times | the bases, the number of repetitions |
| notes/figs.py | the data figures: theorems as lines and circles, programs as points and bars | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the ring, the circuit and the written lecture | |

No program of the quantum part is told the order r. Only the length test in sim/order.py uses the two factors, to find the order of numbers with up to 32 bits. The published bars were read from Fig. 3 of Monz et al., Science 351, 1068 (2016).

## What you should see

| Check | Simulation | Theorem or experiment |
|---|---|---|
| N = 21, a = 2, 9 counting qubits: largest difference of P(m) | 5e-15 | 0 |
| 53 products below 300, 12 games each: wrong factors | 0 of 636 | 0 |
| runs of the circuit, mean | 3.1 | a constant; the safe bound gives about 40 at most |
| share of good bases, 396 products below 2000: smallest, mean | 0.50, 0.69 | equal to 1 - (4^c + 2)/(3 2^(c+d)) for every number |
| fractions read wrongly when 2^t >= N^2 | 0 | 0 |
| median order for 32 bits | 2.3e8 | against 64 multiplications in the circuit |
| five ions, a = 7: outcomes 0, 2, 4, 6 | 0.26, 0.25, 0.24, 0.24 | 1/4 each; experiment 0.24, 0.26, 0.22, 0.25 |
| eight repetitions give the order | 0.995 | 1 - 2^-8 = 0.996 |

Symbols: N number to factor, n its bits, p and q its factors, a base, x exponent, r order, t counting qubits, m outcome, s number of the eigenstate, g share of good bases.
