# Lecture 15: the quantum Fourier transform (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/qft.py | the circuit gate by gate, compared with the direct sum; random functions with a step r; small turns left out | the number of qubits n, the steps r, the smallest turn 1/2^m |
| sim/ions.py | three ions: an ion is turned, measured, and the outcome decides the next pulse | the states, the chance LOST that an ion loses its phase, the preparation fidelities, the number of runs |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the circuits and the written lecture | |

The programs do not contain the formulas of the lecture. The errors of the ions are the published ones: the phase is lost for 5 % of the first and 13 % of the third ion; 9 % for the second ion is our own value between them. The measured values are read from Fig. 3 of Chiaverini et al., Science 308, 997 (2005), to about 0.01.

## What you should see

| Check | Simulation | Formula or experiment |
|---|---|---|
| circuit against direct sum, n = 1 to 10, largest difference | 2e-14 | 0 |
| number of gates | 1, 3, 6, ... 55 | n(n + 1)/2 |
| outcome on the number nearest to a peak, n = 12, steps 20 to 59 | 0.775 | integral of (sin(pi u)/(pi u))^2 from -1/2 to 1/2 = 0.774 |
| the same with small steps too | 0.80 | never less than 4/pi^2 = 0.405 |
| the same with 50 of 78 gates (m = 5), with 23 gates (m = 2) | 0.764, 0.23 | |
| ions, step 1: P(0) with errors | 0.853 | measured 0.87 |
| ions, step 3: P(3) + P(5) without errors | 0.42 (statistical error 0.01) | 0.427; measured 0.30 |

Symbols: n qubits, N = 2^n, x input, y outcome, r step (period), x0 start, A number of inputs in the row, 1/2^m smallest turn that is kept.
