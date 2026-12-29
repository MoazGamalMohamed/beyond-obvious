# Lecture 28: simulating nature (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib (`pip install numpy matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/nature.py | the Ising row in a transverse field, once from the Schroedinger equation and once from gates alone; the error against the number of steps; the smallest number of steps; the two ions of Innsbruck; the Hubbard model of two sites on four qubits; the echo of a row of eleven spins | J, B, U, the number of spins N, the time, the numbers of steps m |
| sim/measured.json | the measured numbers: Lanyon 2011 (arXiv:1109.1512), Google and Berkeley 2025 (arXiv:2510.19550), Google 2025 (arXiv:2506.10191), Quantinuum 2025 (arXiv:2511.02125) | none, this is data |
| notes/figs.py | the data figures: theory as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The gates never see the Schroedinger equation, and the exact motion never sees the gates. The two are compared only at the end.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| CNOT, Rz(-2Jt), CNOT against exp(i J t Z1 Z2) | difference 0 | equal |
| N = 8, Jt = 1, B = J, simple step, m = 16, 32, 64 | 0.128, 0.064, 0.032 | half with every doubling, and below 9.5 / m |
| the same, symmetric step | 0.0059, 0.0015, 0.0004 | a quarter with every doubling |
| two ions, 1 to 4 steps | 61, 92, 96, 98 % | measured: 61(1) % with one step, 91(1) % with four |
| two sites, U = 4 J, energies | -0.828 J and 4.828 J | (U -+ sqrt(U^2 + 16 J^2)) / 2 |
| the same, both electrons on one site | 0.146 | (1 - U / sqrt(U^2 + 16 J^2)) / 2 |
| the echo at r = 3, 6, 9 falls to 0.8 at | 1.63, 3.55, 5.59 | a straight line, 1.5 places in the unit of time |

Symbols: N spins, J coupling of neighbours (Hubbard: hopping), B transverse field as an energy, U repulsion, t time (reduced Planck constant = 1), m steps, delta = t / m, A and C the two parts of -iH, F_r echo when the spin r places away is flipped.
