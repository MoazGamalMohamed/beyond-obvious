# Lecture 29: what can today's machines do? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib (`pip install numpy scipy matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/nisq.py, budget | how often a circuit of G gates has no error | e |
| sim/nisq.py, hydrogen | the best angle at every distance, from the gates alone | the range of angles |
| sim/nisq.py, stray | the same faulty gate in the search and in phase estimation | f |
| sim/nisq.py, shots | the spread of the energy, from random outcomes | M |
| sim/nisq.py, qaoa | the cut of a ring of ten and of the Petersen graph, without and with gate errors | the graph, p, e |
| sim/nisq.py, plateau | the slope in random circuits | n, depth, number of samples |
| sim/nisq.py, mitigate | a row of six spins with gate errors, and the extrapolation to zero noise | J, B, e, the noise factors |
| sim/hydrogen.json | the numbers g of the hydrogen molecule at every distance: O'Malley 2016 (arXiv:1512.06860) | none, this is data |
| sim/measured.json | the measured numbers used in the film, each with its paper | none, this is data |
| notes/figs.py | the data figures: theory as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The searches never see the formulas they are compared with.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| hydrogen at 0.75 angstrom, lowest energy | -1.1456 hartree | the smallest eigenvalue, the same |
| energy with a stray turn f = 0.01, 0.02 | search 0.0003, 0.0014; phase estimation 0.13, 0.27 | second power of f; first power of f |
| shots of each term for 0.0016 hartree | 12,000 | (0.178 / 0.0016)^2 |
| ring of ten, p = 1 to 4 | 0.750, 0.833, 0.875, 0.900 | (2p + 1) / (2p + 2) |
| Petersen graph, p = 1 | 10.4 of 12 | 15 (1/2 + 1 / (3 sqrt 3)) |
| mean square of the slope, n = 4, 6, 8, 10 | 0.026, 0.0066, 0.0018, 0.00045 | below 1 / (2^n + 1): 0.059, 0.015, 0.0039, 0.00098 |
| six spins at t = 1, e = 0.02 | machine 0.540, exponential extrapolation 0.791, straight line 0.722 | without noise 0.796 |

Symbols: e error of a two-qubit gate, G number of gates, E energy (hartree), theta angle of the circuit, f stray turn of a gate, M shots of each term, C number of separated pairs, p layers, gamma and beta the angles of a layer, n qubits, lambda noise factor.
