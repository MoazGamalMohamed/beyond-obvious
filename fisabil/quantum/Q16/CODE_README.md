# Lecture 16: phase estimation (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about two minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/pe.py | the full circuit of phase estimation gate by gate, and the version with one counting qubit; random 4 x 4 gates | the number of counting qubits, the number of random gates |
| sim/photon.py | photons one at a time, every click random; three ways to spend N passes through the plate | the photons for each digit, the visibilities `real` |
| sim/h2.py | the energy of the hydrogen molecule with one counting qubit | h1, h2, h3, the time t, the largest power kmax, the loss a and b |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the circuits and the written lecture | |

The programs do not contain the formulas of the lecture. The true phases come from a numerical diagonalisation and only judge the outcomes. Visibilities: Higgins et al., Nature 450, 393 (2007). Hamiltonian, time, powers and loss: Yamamoto et al., arXiv:2505.09133.

## What you should see

| Check | Simulation | Formula or experiment |
|---|---|---|
| one counting qubit against the full circuit, 1 to 8 digits, largest difference | 1e-15 | 0 |
| phase 5/8 with three qubits: outcome 5 | 1 | 1 |
| nearest outcome, 400 random gates: mean, smallest | 0.77, 0.41 | never less than 4/pi^2 = 0.405 |
| one of the two nearest: mean, smallest | 0.90, 0.81 | never less than 8/pi^2 = 0.811 (the smallest value found is 0.8106) |
| 3 extra qubits, worst gate | 0.025 | 2/(pi^2 2^3) = 0.025; bound 1/15 |
| 378 passes, one pass for each photon | 0.053 rad | 1/sqrt(378) = 0.051 |
| 63 passes, one photon for each digit | 0.179 rad | sqrt((64/63)^2 - 1) = 0.179 |
| 378 passes, six photons for each digit | 0.012 rad | 1.56 pi/N = 0.013 |
| hydrogen, 2180 readings with the published loss | error 0.032 hartree | smallest possible 0.027; published 0.013 (see the notes) |

Symbols: phi phase in turns, n counting qubits, p extra counting qubits, y outcome, N passes, sigma error in radians, E energy, S readings.
