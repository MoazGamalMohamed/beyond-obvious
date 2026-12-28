# Lecture 1: one photon, two paths (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/chip.py | wave equation of light in two channels side by side; where they come close half of the light crosses; a slower stretch gives the phase; a two-state marker keeps a trace of the way; then photons one by one | hopping J, number of sites N, width S0 and wave number K0 of the packet; places BS1, BS2, ARM, MARK and length W of the parts |
| sim/mach_zehnder.py | the rules of the board: H, the phase gate, the mixture, the counting | number of photons, phases |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

chip.py is not told the matrix H, the rule for adding arrows or the fringe formula. It knows only the wave equation; the formulas of the notes appear at the end, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| probability of exit 0 for 17 phases, largest distance from the formula | below 5 x 10^-3 | cos^2(phi/2) |
| the same with the exact phase of the slower stretch, sum of arcsin(u_j/2J) | below 5 x 10^-4 | cos^2(phi/2) |
| light that leaves the two exits together | 1 within 2 x 10^-14 | 1 |
| visibility V and knowledge of the path D for nine marker angles, V^2 + D^2 | 1 within 3 x 10^-3 | 1 |
| share of 12000 single clicks in exit 0 | follows the curve within the counting error | sqrt(P(0) P(1)/n) |
