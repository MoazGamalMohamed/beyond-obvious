# Lecture 5: from the atom to the crystal (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 2 minutes
    python run_all.py out quick      small samples, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/pendulum.py | Newton's equation for a row of equal pendulums joined by weak springs | W0 = angular frequency of one pendulum, c = strength of a spring, N = number of pendulums |
| sim/wells.py | the Schroedinger equation of an electron in rows and rings of equal wells; the shift by one atom applied to the states of a ring; the row seen by light as in photoemission | U = depth of a well, a = distance of the atoms, N = number of atoms |
| sim/push.py | a caesium atom in a standing wave of light under a constant push, by split steps | U = depth of the light in recoil energies, ACC = acceleration, lam = wavelength, M = mass |
| sim/fill.py | forty atoms on a ring, n electrons in the n cheapest states, a push switched on gently; the Schroedinger equation for every electron | N = number of atoms, F = push, U in wells.py |
| sim/roads.py | materials with two orbitals on every atom, H(k) = d(k).sigma; the computer pulls the atoms apart and may never close the gap; closed gaps on straight roads; the map | Rs = the bridges, size of the samples, N = grid on the torus |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The programs start from Newton's equation, from the Schroedinger equation or from tables of random numbers only. The formulas of the notes appear in the comparison, never in the calculation.
In wells.py and fill.py hbar and the mass are 1 and lengths are in half widths of a well. push.py takes the numbers of the experiment in SI units.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| angular frequencies of two pendulums, per second | 3.1416, 3.4452 | 3.1416, 3.4452 |
| frequencies of sixteen pendulums, largest relative error | 9e-7 | 0 |
| levels of one atom | -2.391, -0.782 | -2.391, -0.782 (z tan z) |
| levels of 20 atoms, largest distance from E_0 - 2 t cos(pi m/(N+1)) | 0.10 t | 0 when only next neighbours count |
| the same for 10 atoms at a = 2.5, 3, 3.5, 4 | 0.25, 0.09, 0.03, 0.01 t | goes to 0 |
| width of the strip for 20 atoms | 3.97 t | less than 4 t |
| ring of 12 atoms: N k a / 2 pi, distance from a whole number | 1e-15 | 0 |
| period in Paris | 8.29 ms | measured 1996: 8.2 ms |
| period of the speed in the simulation, unit h/(F a) | 1.0000 | 1 |
| speed against the slope of the band, part of the largest speed | 0.004 | 0 |
| largest current for filling 1/4, 1/2, 3/4, 1 | 0.715, 1, 0.715, 0.002 | 0.707, 1, 0.707, 0 |
| materials with Q = 0 that reach the single atoms | 176 of 176 | all |
| materials with Q not 0 that reach the single atoms | 0 of 124 | none |
| straight road between different Q: a place without a gap | 475 of 475 | always |
| straight road between equal Q: a place without a gap | 264 of 325 | allowed; another road exists |
| map: largest gap between neighbours that differ in Q | 0.04 | 0 between them |
