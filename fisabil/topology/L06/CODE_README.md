# Lecture 6: the Berry phase (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 2 minutes
    python run_all.py out quick      small samples, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/cat.py | Newton's equation for twelve equal masses, joined by springs whose rest lengths change: a cat in free fall that twists its back and moves its legs | IN, EX = radius of a half with the legs in and out, K, C = strength and damping of the muscles, N = masses in a half |
| sim/carry.py | an arrow carried over a ball in small steps; the area of a road counted with random points; a pendulum of 67 m in the frame of the stars | L = length of the pendulum, lam = latitudes, number and shape of the roads |
| sim/slow.py | the Schroedinger equation of two levels while the energy arrow d goes round loops: leaving the level, forty random loops, two speeds, the echo of Zurich, conventions chosen by dice, a neutron in a steady field | th = angle of the cone, S = turns of the state arrow in one round, m = number of loops, dz = noise of the gap |
| sim/ab.py | the Schroedinger equation of a wave on a lattice, a wall with two slits, a magnet inside the wall that no hop can reach | LAM = wavelength, GAP, SL = distance and width of the slits, RM = radius of the magnet, fl = values of the flux |
| sim/ringphase.py | the crystal of Lecture 5: a slow push round the ring of k_y for every k_x; two chains with exchanged bridges | b = strength of the bridges, t1, t2 = bridges of the chain, duration of the push |
| notes/figs.py | the six figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The programs start from Newton's equation or from the Schroedinger equation. The formulas of the notes appear in the comparison, never in the calculation. No Coriolis force is written in carry.py. No phase formula is used in slow.py and ab.py; the product of overlaps in slow.py and ringphase.py is a second, separate way to the same phase.
Units: in slow.py and ringphase.py hbar = 1 and d is an energy; in slow.py |d| is about 1/2, so that the gap is about 1. In ab.py lengths are steps of the lattice and the flux is given in units of h/e, for a positive charge e.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| cat, two loops with a twist of 180 degrees and shares 1/4 and 3/4 | 179.58 degrees | 180 (area of the loop) |
| the same loop three times as slowly (one loop) | 89.98 degrees | 90 |
| cat, the same way back | 0.000 degrees | 0 |
| cat, thirty random loops, largest distance from the area | 0.003 degrees | 0 |
| largest angular momentum of the cat on the way | 2e-13 | 0 |
| arrow on a ball, twenty-four roads, largest distance from the counted area | 0.007 | 0 |
| Foucault after one day at 15, 30, 48.85, 65, 90 degrees | -93.2, -179.9, -270.9, -326.0, -359.7 | -93.2, -180, -271.1, -326.3, -360 (-360 sin latitude) |
| probability of leaving for s = 2, 16, 160 | 0.249, 3.1e-3, 2.94e-5 | 0.250, 3.1e-3, 2.95e-5 |
| forty loops, both levels, largest distance from half the area | 0.025 | 0 |
| road part at one speed and at half the speed | 2.744, 2.763 | 2.783 for a very slow round |
| conventions by dice: open road, closed loop | six different numbers, 2.782 six times | any, 2.783 |
| neutron in a steady field at 20, 60, 90, 130 degrees, total phase | +-3.142 | pi or -pi, the same |
| echo of Zurich, largest distance from twice the area | 0.011 | 0 |
| contrast with the flip, without the flip | 0.98 to 1.00, 0.03 to 0.16 | 1, 0 |
| shift of the fringes for flux 1/4, 1/2, 1 (unit h/e) | -0.245, -0.482, -1.000 | -0.25, -0.5, -1 |
| the same field with another vector potential, largest change of the count | 1e-5 of the brightest fringe | 0 |
| largest probability found on the magnet | 0 | 0 |
| turns of the phase of the k_y ring while k_x goes round, b = 1 and b = 0.45 | 1.000, 0.000 | Q = 1, 0 |
| difference of the phases of the two chains | 0.997 pi | pi (measured 2013: 0.97(2) pi) |
