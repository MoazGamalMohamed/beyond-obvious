# Lecture 3: every gate is a rotation (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about ten minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib, pillow. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/neutron.py | Schrödinger equation of a neutron with two components (magnetic moment along the field B, and against it) in two dimensions, through one crystal with three plates; a magnet stands on one of the two ways | wave numbers KX and G, width S0 of the packet, places P1, P2, P3 of the plates, strength W of the lattice, magnet M1, M2, EDGE; in the last part the strengths U of the field and the start directions of the moment (cb) |
| sim/chips.py | wave equation of light in two channels side by side: a preparation, a gate of three meetings and two slower stretches, a question; 12 gates, 24 states | hopping J, number of sites N, width S0 and wave number K0 of the packet, length W and distance STEP of the parts; in the last part the number of states M and of gates C |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

neutron.py is not told the half angle, nor that the moment turns, nor that the state changes its sign after one turn. It reads the direction of the moment from the wave behind the magnet, and the share of the neutrons in the first detector from the wave behind the crystal. chips.py is not told that a gate is a rotation: it compares 24 points before the gate with the same 24 points behind it, and least squares looks for the matrix between them, with mirror images allowed. The formulas of the notes appear at the end of both programs, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| strength of the field at which the moment is back in its first direction | turn of 360 degrees | 360 degrees |
| strength of the field at which the count of the first detector is back | turn of 719.8 degrees | 720 degrees |
| share P in the first detector for 25 strengths of the field, unpolarized neutrons | largest distance from the formula 0.04 | (1 + cos(delta/2))/2 |
| the same for 12 start directions of the moment, drawn by lot | largest distance 0.06 | the same formula for every direction |
| length of the moment behind the magnet | 0.94 to 1.00 | 1 |
| determinant of the matrix found for each of 12 gates | +1 for all 12 (no mirror image) | +1 |
| farthest point from the place that the rotation gives | 7 x 10^-4 | 0 |
| largest change of a distance between two points | 1.3 x 10^-3 | 0 |
| angle of the rotation found from the points, against the product of matrices | equal within 0.6 degrees | |

The few per cent in the first simulation have a physical reason: a short packet contains a spread of speeds. Slow parts stay longer in the field and turn further than fast parts, and this takes a little of the contrast. A wider packet (S0) makes the difference smaller.
