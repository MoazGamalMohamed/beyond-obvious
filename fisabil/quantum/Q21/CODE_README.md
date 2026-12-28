# Lecture 21: The superconducting qubit, the transmon (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, a few minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/levels.py | energy levels of the transmon with an outside charge n_g; steps of the ladder in the current-biased junction of 1985 | E_J, E_C, I_0, C |
| sim/drive.py | Schrodinger's equation under a wave: a transmon with seven levels, an LC circuit with forty; the X pulse | strength Omega, length T |
| sim/couple.py | transmon and resonator, two transmons, with many levels in each | couplings g, resonator frequency, E_J, E_C |
| sim/paper1985.json | the measured points, read from Fig. 2(a) of Martinis, Devoret, Clarke, Phys. Rev. Lett. 55, 1543 (1985) | none, this is data |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the circuits, the levels of two transmons, the written lecture | |

The closed formulas (steps of the ladder, exponential protection, Poisson law, shift of the resonator, length of the controlled Z) never enter a point of the simulation; they are computed separately and drawn beside the points.

## What you should see

| Check | Simulation | Theorem or measurement |
|---|---|---|
| junction of 1985, current of 0-1, 1-2, 2-3 at 2.0 GHz | 30.453, 30.432, 30.412 uA, error 0.02 | measured 30.435, 30.414, 30.395 uA |
| E_J/h = 12.5, E_C/h = 0.25 GHz: f01, f12 | 4.74, 4.45 GHz | 4.75, 4.50 GHz (first order) |
| f01 = 5 GHz, E_J/E_C = 50: range of f01 with n_g | 10.5 kHz | 12.5 kHz (Koch et al. 2007) |
| the same with E_J/E_C = 1 | 6.1 GHz | the formula does not hold there |
| resonant wave, 20 MHz: largest P_1 | transmon 0.997, LC circuit 0.37 | 1, 1/e |
| X pulse of 5, 20 ns: error | 2.7e-2, 1.5e-5 | falls like T^-4 for long pulses |
| resonator, g = 120 MHz: difference between 0 and 1 | 2.03 MHz | 2.05 MHz |
| two transmons, g = 10 MHz: 11 comes back after | 36.0 ns, probability 0.9987, phase 0.494 turn | 36.4 ns, 1, 0.5 turn |

Symbols: C capacitance, L inductance, I_0 critical current, E_J Josephson energy, E_C charging energy, n_g outside charge, f01 and f12 the first two steps, Omega strength of the wave in turns per second, T length of a pulse, g coupling, f_r resonator, kappa width of its resonance, X_jk matrix element of the number of pairs divided by X_01.
