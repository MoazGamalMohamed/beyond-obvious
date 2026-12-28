# Lecture 2: the qubit on the surface of a sphere (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/sphere.py | wave equation of light in two channels side by side; a first meeting of the channels and a slower stretch prepare the state; a second slower stretch and a second meeting choose the direction of the measurement; a two-state marker keeps a trace; then photons one by one | hopping J, number of sites N, width S0 and wave number K0 of the packet; places C1, D1, MK, D2, C2 and length W of the parts; in the last part the number of states M, of extra directions K, of photons SHOTS, and the marker angles |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

sphere.py is not told that there is a sphere, nor the half angle, nor the rule for a tilted measurement. The three numbers x, y, z are averages of its outcomes. The directions of the extra measurements are not computed either: they are measured with the three states that answered (1,0,0), (0,1,0) and (0,0,1). The formulas of the notes appear at the end, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| length of the vector (x, y, z) for 24 states drawn by lot | 0.9996 to 1.0002 | 1 |
| the same from 2000 photons in each direction | 0.98 to 1.03, inside the counting error | 1 |
| probability of yes in 96 directions that were not used before, largest distance from the formula | below 10^-3 (wave equation), below 4 x 10^-2 (2000 photons) | (1 + r.n)/2 |
| horizontal projection of the vector when a trace with marker angle mu is left | within 6 x 10^-3 | cos(mu) times the first projection |
| height of the vector when a trace is left | unchanged within 10^-12 | unchanged |
| light that leaves the chip | 1 within 10^-13 | 1 |
