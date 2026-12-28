# Lecture 10: the Thouless pump (code)

One command makes every number, every figure and the written notes, in about three minutes:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/pump.py | the packets of a full band and their place, the walk round the well, loops beside it, the upper band, the Chern number from tiles, 300 rows with bridges, atoms and paths from dice | t1, t2, m of the first test; R = radius of the walk; w = strength of the dice; N = cells |
| sim/drive.py | Schroedinger's equation in time for a full lower band: the current, what has crossed, haste, the experiment of Walter et al. (2023) with the numbers of their table | R; T = time of one turn; dt = time step; table = bridges and energies of the experiment in hertz |
| sim/ends.py | all levels of a chain with two ends during the walk, the same in time, and a wave of light that slides one way while the electrons go the other | N = cells; p, q = wave length of the light; V = its strength |
| sim/repel.py | exact state of all electrons together on a ring of 6 or 8 atoms with repulsion U: the wells, and the electrons moved by small, wide and one-well circles | U; R1, Rm = half axes of the circle; L = atoms |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, seven problems and their solutions | |

Notation is the one of the notes: t1 bridge inside a cell, t2 bridge between cells, m energy of a first atom (-m of a second one), theta angle of the walk, r (R in the programs) its radius, k momentum, T time of one turn, U repulsion energy of two electrons on one atom.

The formulas of the notes appear in the comparison, never in the calculation. pump.py adds up places times probabilities, and the phase of the ring comes from another function. drive.py knows Schroedinger's equation and nothing of packets or curvature. ends.py writes the matrix of the chain and asks for its levels. repel.py has no bands at all.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| centre of a packet, t1 = 0.9, t2 = 0.4, m = 0.7, from the first atom | 0.4223 | 0.4223 from the phase of the ring |
| place on the circle against the closed formula, largest difference | 3e-5 | 0 |
| shift: one turn, two turns, backwards, beside the well | 1, 2, -1, 0 | the same |
| upper band, one turn | -1 | -1 |
| curvature added over 24 x 24 tiles, lower and upper band | 1, -1 | 1, -1 |
| 300 rows by dice, electrons through the walls against turns round the well | equal in 300 | equal |
| Schroedinger's equation, T = 50, 100, 200, gentle start | 1.0000 three times | 1 |
| largest current times T | 4.21, 4.19, 4.19 | one number |
| levels of the ends at 126 degrees | +-0.647 | +-0.647 |
| after one turn: electrons in the upper band, holes in the lower | 1.0000, 1.0000 | 1, 1 |
| sliding wave, p/q = 1/3, 2/3, 2/5, 3/5 | 1, -1, -2, 2 | 1, -1, -2, 2 |
| well at U = 8, rings of 6 and 8 atoms | 3.74, 3.62 | 4 for weak bridges |
| U = 6: small circle, wide circle, circle round one well | 0, 2, 1 | 0, 2, 1 |
