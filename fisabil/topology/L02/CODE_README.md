# Lecture 2: the vortex (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 20 minutes on 4 cores
    python run_all.py out quick      small samples, about 3 minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib, numba. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/xy.py | arrows on a square lattice, E = -J sum cos(theta_i - theta_j), by Monte Carlo (Wolff clusters, over-relaxation, Metropolis) | sizes Ls and temperatures Ts in the part 'mc'; size and sweeps in 'corr'; start and end temperature in 'warm' |
| sim/vortex.py | one vortex by relaxation; the flow equations of Kosterlitz; one vortex in a superconductor (Ginzburg-Landau with its field) | disc radii Rs; core energy in y(T); list of kappa = lambda/xi_0 |
| sim/sheet.py | square superconductor in a rising field, time-dependent Ginzburg-Landau with the field made by the currents | kap (lambda/xi_0), side S, final field H1, duration T, roughness of the rim e |
| notes/figs.py | the data figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The programs start from the energy or the equation of motion only. The formulas of the notes appear in the comparison, never in the calculation.
In the program J, k_B and the lattice constant a are 1, so T stands for k_B T/J.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| energy of one vortex against ln R, slope | 3.159 | pi = 3.142 |
| the same for a double vortex | 12.62 | 4 pi = 12.57 |
| energy per arrow, T = 0.2 | -1.8972 | -2 + T/2 + T^2/16 = -1.8975 |
| stiffness, T = 0.2 | 0.9476 | 1 - T/4 - T^2/32 = 0.9488 |
| exponent eta of the agreement at T = 0.70: slope of G(r), and from the stiffness of the same run | 0.143 | T/(2 pi J_s) = 0.144 |
| stiffness meets the line 2T/pi, L = 8, 16, 32, 64, 128 | 0.961, 0.936, 0.924, 0.915, 0.908 | tends to T_c = 0.893 for L to infinity |
| flow of Kosterlitz: K on the largest length at the transition | 0.6366 | 2/pi = 0.6366 |
| flux of the vortex in a superconductor | 1.0000 h/2e | h/2e |
| energy of that vortex for lambda/xi_0 = 50, unit Phi_0^2/(4 pi mu_0 lambda^2) | 4.414 | ln 50 + 0.497 = 4.409 |
| field from the rim inwards, largest difference | 0.006 | cosh((x - D/2)/lambda)/cosh(D/2 lambda) |
| vortices in the square: turns of the phase against dark cores | equal in 593 of 600 pictures | in the other 7 one vortex is just crossing the rim |
