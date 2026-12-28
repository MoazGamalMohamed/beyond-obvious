# Lecture 31: fractions without a field (code)

One command makes every number, every figure and the written notes:

    python run_all.py out

The full run takes about an hour on four cores. `python run_all.py out --short` leaves out the largest crowd and the scans over the angle.
Needed: Python 3 with numpy, scipy, numba, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/moire.py | the material: two layers of MoTe2 turned by a small angle, potential of the holes in each layer, crossing between the layers | A0, MASS, V, PHI, W |
| sim/texture.py | the lower of the two layer states at every point of the cell, the flux quanta it gives and the times it covers the sphere | angles |
| sim/bands.py | the bands of one hole: width, gap, Chern number, metric and curvature | angles, cut |
| sim/ideal.py | four holes on twelve cells of an ideal band with the shortest repulsion, and of a band that is not ideal | strength, spoil |
| sim/crowd.py, sim/runs.py | N holes of one spin that repel each other as charges do, exact solution inside the first band on a torus of 12, 21 or 27 cells | N, angle, eps |
| sim/edge.py | conductance between four contacts on an edge that carries g pairs of channels | g |
| sim/problems.py | the answers of the problems, each found in a second way | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the seven figures | colours, ranges |
| notes/notes.tex | the written lecture with thirteen proved results, eleven problems and their solutions | |

Notation is the one of the notes: theta the twist angle, a_M and A_M the period and the area of the moire cell, T the crossing energy, n (vector) the Bloch vector of the two layers, F the Berry curvature, g the metric, B(r) the factor of the ideal band,
W the width of the band, Delta the gap of the crowd, delta E the spread of its three lowest states, S(q) the structure factor, C the Chern number of the crowd, t the slope and s the start of a line n = t phi + s, g e^2/h the conductance of one direction of the spin on the edge.

The theorems of the notes appear in the comparison, never in the calculation: moire.py knows only the two layers, crowd.py only the calculated band and the repulsion, ideal.py only the condition for two holes that meet, edge.py only the current between neighbouring contacts.
The numbers of the material are not computed here. They are taken from A. P. Reddy, F. Alsallom, Y. Zhang, T. Devakul, L. Fu, Phys. Rev. B 108, 085117 (2023).
The holes are not allowed to go up into the second band. This is good when the gap between the bands is larger than the repulsion, and it is not good at 3.7 degrees.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| texture.py: flux quanta per cell, 2 to 4 degrees | 1.000 | 1 |
| texture.py: mean field at 3.7 degrees (tesla) | 161 | Phi_0 / A_M = 161 |
| bands.py: Chern number of the first band | 1 | 1 |
| bands.py: trace of the metric over the curvature, smallest value | 1.08 | at least 1 |
| ideal.py: states with zero energy, factor uniform, 15 and 221 | 3, 3, 3 | 3 |
| ideal.py: the same when the band is not ideal | 0 | |
| runs.py scan: lowest states at 1/3 and 2/3, 2 degrees | 3, 3 | at least 3 |
| runs.py chern: sum of the three Chern numbers at 1/3 and 2/3 | 1.000, 2.000 | whole number |
| runs.py chern: the same for the crystal at 3.6 degrees | 0.000 | 0 |
| runs.py flow: flux quanta until every state is back | 3 | 3 |
| edge.py: four ways of connecting, g = 3/2 | 3, 2.25, 2, 1.5 | formula (15) of the notes |
| problems.py: cover of the sphere just below and above u = 116 meV | 1, 0 | 1, 0 |
| problems.py: graphene on boron nitride, angle for 11.5 nm | 0.70 degrees | 0.7 |

First plateau without a field: H. Park and others, Nature 622, 74 (2023). Ideal band: J. Wang and others, Phys. Rev. Lett. 127, 246403 (2021). Chern number of a crowd: Q. Niu, D. J. Thouless, Y.-S. Wu, Phys. Rev. B 31, 3372 (1985).
