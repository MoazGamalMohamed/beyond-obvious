# Lecture 4: two levels are enough (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 2 minutes
    python run_all.py out quick      small samples, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/split.py | the Schroedinger equation of an atom with two components in the magnet of Stern and Gerlach, by split steps; behind the magnet 1000 atoms are thrown and counted | F = force on the arrow, T1 and T2 = begin and end of the magnet, the number of atoms |
| sim/turn.py | a wave with two components on two paths, a field on one of them; the two are added | k0 = momentum, L = length of the field, w = its strength, n = its direction |
| sim/cup.py | the path of rotations along the arm or along a ribbon, written with four numbers; the undoing of two turns; 2000 random changes of the path of one turn | size of the grid, size of the random changes |
| sim/gaps.py | random energy tables with 8 states, their levels, the touching points of a family with three knobs | n = number of states, kind = 3 complex, 2 real, 1 with a conserved quantity |
| sim/dots.py | two electrons in a wire, H = mu_B B.g1.s1 + mu_B B.g2.s2 + s1.J.s2; search for places with no gap; the integer of every point | J0 in meV, B0 in tesla, the direction of the axis u, the size of the random changes of the wire |
| sim/touch.py | the circuit of 2014 with its knobs on a sphere: the Schroedinger equation during a slow turn, the lag m_y and its sum C; two points of opposite sign that meet | T = time of the ramp, h_r, h_0 |
| sim/walk.py | walks of random rotations (tables of 3 x 3), done once and twice, all angles times one knob | number of rotations, range of the knob |
| notes/figs.py | the ten figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The programs start from the Schroedinger equation, from energy tables or from rotation matrices only. The formulas of the notes appear in the comparison, never in the calculation.
In split.py and turn.py hbar and the mass are 1. dots.py uses meV and tesla. touch.py uses the frequencies and times of the experiment.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| part of the atoms that goes up, largest distance from (1 + cos beta)/2 | 0.023 (1000 atoms: expected error 0.016) | 0 |
| overlap of the two waves of the neutron after one turn, after two | -0.998, +0.984 | -1, +1 |
| intensity behind the two paths, arrows in all directions, largest distance from (1 + cos(alpha/2))/2 | 0.008 | 0 |
| field times length for two turns, wavelength 1.82 angstrom | 149 G cm | measured 1975: 144 +- 8 G cm |
| one turn, 2000 random changes: the last q | -1 in every case | -1 |
| chance of a gap below e, power of e: complex, real, conserved quantity | 2.92, 1.99, 1.03 | 3, 2, 1 |
| touching points with three closed knobs, sum of their integers | 36, 0 | 0 |
| integers of the two points of the wire, sum | +1, +1, +2 | equal signs |
| wires with exactly two points | 59 of 60 | more than 99 percent in the paper |
| C inside and outside, ramp of 600 ns | 0.962, 0.036 | 1, 0 for a ramp without end |
| the same, ramp of 9.6 microseconds | 0.9999, 0.0001 | 1, 0 |
| chance of a random rotation to lie near no turn, near a half turn, power of e | 2.99, 0.99 | 3, 1 |
| walks of 12 rotations that come home after two rounds | 986 of 1000, error 3e-14 | |
