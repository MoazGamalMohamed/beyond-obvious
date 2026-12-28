# Lecture 32: from ocean waves to the edge of research (code)

One command makes every number, every figure and the written notes:

    python run_all.py out

The run takes a few minutes. Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/ocean.py | the three equations of a thin layer of water on a turning Earth: frequencies near the equator for four shapes of f(y), Chern numbers of the three bands, and a heap of water in a closed basin | C, PROFILE, size of the basin |
| sim/gyro.py | gyroscopes that hang and are joined by springs, in a honeycomb lattice and in random places; one on the edge is shaken | W, K, size, bite |
| sim/magnon.py | 1. a honeycomb ferromagnet with the Dzyaloshinskii-Moriya coupling: thermal Hall conductivity from the curvature, and again from states that are pushed; 2. an altermagnet whose moments are tilted at random and then move | D, B0, J0, J1, J2 |
| sim/loss.py | a ring and an open row with unequal hopping, thirty random rows, contacts of a quantum Hall ring, two resonators with loss | tR, tL, arms |
| sim/problems.py | the answers of the problems, each found in a second way | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the seven figures | colours, ranges |
| notes/notes.tex | the written lecture with fifteen proved results, eleven problems and their solutions | |

Notation is the one of the notes: u, v the current to the east and to the north, h the extra height, f the Coriolis parameter, beta its slope at the equator, c the speed of the wave, L_e = sqrt(c/beta); Omega_g the frequency of one gyroscope, Omega_k the strength of a spring;
J the exchange coupling, D the Dzyaloshinskii-Moriya coupling, b the energy of the field, kappa_xy the thermal Hall conductivity, c_2 the weight, omega_1 and omega_2 the two magnons; t_R, t_L the hopping to the right and to the left, N(E) the winding number of the energy curve, V_j the voltage of contact j.

The theorems of the notes appear in the comparison, never in the calculation. The program of the ocean knows only the three equations. The pushed states know no Berry curvature. The states at the wall are counted from the matrix of the row, and the turns from the curve alone.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| ocean.py: waves that rise and fall through the gap, four shapes of f | 2, 0 | 2, 0 |
| ocean.py: speed of the crest | 0.995 c | c |
| gyro.py: gap, honeycomb | 1.95 to 2.57 | |
| gyro.py: gap, random places | 1.99 to 2.32 | |
| magnon.py: kappa_xy at k_B T = J S, without the curvature | 0.141 | 0.138 |
| magnon.py: largest distance of the two magnons from the formula | 0.008 | resolution 0.015 |
| loss.py: growth toward the wall | 0.916 | ln(t_R/t_L) = 0.916 |
| loss.py: points where the two counts agree | 235 of 235 | all |
| loss.py: ratio of neighbouring voltages | 0.5 | 1/2 |
| problems.py: thermal Hall conductivity of the hot magnet | 0.280 | 0.280 |
