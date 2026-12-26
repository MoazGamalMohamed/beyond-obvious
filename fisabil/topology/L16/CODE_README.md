# Lecture 16: the Haldane model (code)

One command makes every number, every figure and the written notes, in a few minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/fountain.py | the full equation (p + eA)^2 / 2M + V with plane waves: a honeycomb of hollows and a field that rises in the middle of every cell, falls round the atoms and is zero on the whole | V0 = depth of the hollows, W = difference of the two hollows, beta = strength of the field |
| sim/haldane.py | the sheet of the other four programs: Lecture 15's bridges, the first atom raised by m, the shortcuts with their arrows | nothing here; every program chooses m, the shortcut's strength and phi |
| sim/map.py | the whole number of the lower band for every setting of (phi, m), the border by bisection, the sum over the border | S = strength of the shortcut, the grids |
| sim/push.py | Hall's experiment on a tube, in real time: who crossed from border to border while one flux quantum entered? | S, NX and NY = size of the tube, T = time of the push |
| sim/street.py | energies of a strip, a packet on a sheet with four corners and a bite, the share that comes back from a hole, two sheets side by side | S, the size of the hole |
| sim/shake.py | one period of the shaking in short steps, to and fro and round in both senses; one cone in turning light with the numbers of the Hamburg experiment | OM = photon energy of the shaking, the radius of the circle |
| notes/figs.py | the nine figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: b the length of a bridge, t its strength (the hop is -t), t' the strength of a shortcut (s in the programs), phi the turn of the clock on a shortcut along its arrow (the hop is -t' exp(i phi)),
m half the difference between the two atoms, a_1 and a_2 the two steps of the lattice, k_1 = k.a_1 and k_2 = k.a_2, K and K' the two tips, m_K and m_K' the masses there, C the Chern number of the lower band, F its curvature,
B_1 the strength of the fountain, beta = e B_1 b^2 / hbar, epsilon = hbar^2 / 2 M b^2 the unit of energy of the full equation, theta the angle of one trip round the tube (2 pi for one flux quantum), F/omega = hbar delta k the radius of the
circle of the momentum when the sheet is shaken, W = hbar v delta k the length of the turning arrow, eta = + 1 for a push that turns counter-clockwise.
Units inside the programs: b = t = hbar = 1. Real numbers in graphene: b = 0.142 nm, t = 3 eV.

The formulas of the notes appear in the comparison, never in the calculation. fountain.py starts from the full equation and knows no jump. map.py adds phases round tiles and does not know where the tips are. push.py and street.py solve
Schroedinger's equation in time on the lattice, and count. shake.py walks through the period moment by moment and knows no average.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| angle of a bridge in the fountain, largest value over beta | 2e-16 | 0 |
| angle of a shortcut over beta, along the way and from the flux | -0.358, -0.358 | equal |
| gap at the tips without a field, in units of epsilon | 5e-11 | 0 |
| mass at K for beta = 1, in units of epsilon | -0.220 | -0.218 |
| whole number with the field up in the middle of the cells; field turned over | -1; +1 | -1; +1 |
| the fountain that rises at the first atoms and falls at the second, largest gap at the tips | 2e-8 | 0 |
| settings that disagree with the map, out of 2986 away from its border | 0 | 0 |
| place of the border at 76 places, largest difference in units of t' | 0.008 | 0 |
| sum of the curvature on the border without the tile at the closed tip | 0.5000 | 1/2 |
| smallest t'/t for which the bands overlap in energy | 0.3333 | 1/3 |
| electrons that crossed the tube in one turn, in the three cases | 1.000, 0.000, -1.000 | 1, 0, -1 |
| streets on the upper border; on the seam between C = +1 and C = -1 | 1; 2 | 1; 2 |
| share that comes back on Haldane's street, largest value | 2e-18 | 0 |
| share that comes back where two streets run in opposite directions, smallest hole; larger holes | 0.85; 1.00 | |
| value of m at which each tip closes when the sheet is shaken round, over m_0 | -1.00, 1.00 | -1, 1 |
| mass of the shaken sheet over the formula at b delta k = 0.4 and 1.6 | 0.996, 0.966 | 1, for fast shaking |
| one cone in turning light, largest difference from the formula, in units of hbar omega | 3e-7 | 0 |

Formula for the tiles: Fukui, Hatsugai, Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005). The model: Haldane, Phys. Rev. Lett. 61, 2015 (1988).
