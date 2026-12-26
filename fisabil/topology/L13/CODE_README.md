# Lecture 13: the Hall resistance is a whole number (code)

One command makes every number, every figure and the written notes, in a few minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/push.py | a crystal with one full band is pushed to the right: Schroedinger's equation in time for every seat of the band | T, SO = the two bridges; KNOBS = settings of delta; FORCE = the push times one house, over t; N = seats on a side |
| sim/zeros.py | one electron on a closed sheet with one flux quantum, for 144 pairs of angles: where is the wave absent? Chern numbers of the first three steps | S = places on a side; M = pairs of angles on a side |
| sim/twist.py | dirty sheets glued to a doughnut with a flux in each hole: Hall conductance at every pair of angles; four electrons that repel each other | SIZES = sides of the sheets; HILLS = height of the dirt (rms) over hbar w_c; PER = places for one flux quantum; u = repulsion between neighbours |
| sim/four.py | one crystal, 44 settings of the knob, four ways to count | the list K of settings; n in tknn, tiles and strip = fineness |
| notes/figs.py | the six figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: charge -e, crystal of square houses of side a, d(k) = (-2 t_so sin k_x a, 2 t_so sin k_y a, delta/2 + 2t (cos k_x a + cos k_y a)), delta the knob, F the push to the right,
Delta the gap, T_B = h/(F a) one turn, C the Chern number, B field out of the sheet, l = sqrt(hbar/eB) magnetic length, alpha and beta the two angles, w_c = eB/m (w in the programs), S side of a sheet.

The formulas of the notes appear in the comparison, never in the calculation. push.py knows Schroedinger's equation in time and nothing of curvature or Chern numbers. zeros.py finds the zeros tile by tile
and knows nothing of the plane waves of Landau's ladder. twist.py sums over the states of a dirty sheet; for the electrons that repel each other it uses only overlaps of the state of all electrons.
In four.py none of the four programs uses the result of another.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| houses climbed in one turn, delta = 4t, pushes 0.025, 0.05, 0.1 of the gap | 0.9999 | 1 |
| houses climbed in one turn, delta = -4t | -0.9999 | -1 |
| houses climbed in one turn, delta = 12t (same gap) | -3e-5 | 0 |
| speed of every one of 1024 electrons minus the anomalous velocity, rms, in units of F a^2/hbar | 1.3e-3 | 0 |
| mean speed times 2 pi in the same units | 0.9999 | 1 |
| place of the zero of the lowest step for 144 pairs of angles, largest distance from the formula, over the side | 4e-5 | 0 |
| zeros in one house, first three steps | 1, 3, 3 | sum of the turns 1 |
| Chern number of the first three steps | 1.0000 | 1 |
| Hall conductance of dirty sheets, mean over the angles, over e^2/h (worst of the smallest sheets) | 1 within 4e-6 | 1 |
| change of the conductance with the angles, sides 2.5 to 15 magnetic lengths | 0.29 to 3e-8, falls as exp(-S/0.8 l) | exponential |
| four electrons with repulsion 0, 1, 3 (two sheets each) | 1.000000 | 1 |
| four ways to count, 44 settings of the knob, largest difference | push 2e-2 (gap t), Kubo 2e-8, tiles 2e-16, edge 0 | -1, 0, +1 |

Source of the crystal: C.-R. Yi et al., Phys. Rev. Research 5, L032016 (2023), simplest form. Formula for the tiles: Fukui, Hatsugai, Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005).
