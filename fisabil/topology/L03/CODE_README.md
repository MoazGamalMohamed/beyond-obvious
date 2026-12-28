# Lecture 3: the skyrmion (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 5 minutes
    python run_all.py out quick      small samples, about 1 minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib, numba. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/magnet.py | arrows m of length 1 on a square lattice with stiffness J, screw D and field B; random starts, slow cooling (heat bath), relaxation, and the radial equation of one skyrmion | p = length of the screw L_D in lattice steps; bd = B/B_D; sheet Ny, Nx and cooling steps Ts in the part 'relax'; the seed as a third argument, for example seed7 |
| sim/electron.py | the Schroedinger equation of an electron with spin 1/2 that crosses the arrows, i hbar d psi/dt = [p^2/2m - (gap/2) m.sigma] psi, by split steps; the phase of a spin carried round a path | R, w = radius and wall of the knot, k = momentum, gap, width Ly |
| sim/move.py | the equation of Landau, Lifshitz and Gilbert for a knot pushed by a current, one layer and two opposite layers; the rest left by a mesh | pit = length of the screw, al = damping alpha, s = push, Jc = glue between the layers |
| notes/figs.py | the data figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The programs start from the energy or the equation of motion only. The formulas of the notes appear in the comparison, never in the calculation. sim/electron.py knows the arrows and no magnetic field.
In the programs J, hbar, the mass of the electron and the lattice constant a are 1. Lengths in the notes are given in L_D = 2 pi J/D, fields in B_D (b = D^2/J in the program), Q is the covering number.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| Q of 500 sheets of random arrows (edges joined), largest distance from an integer | 6e-14 | 0 |
| layers over 20 points of the ball, counted one by one | equal to Q in all 500 sheets | Q |
| Q of a vortex with an upright core | 0.500 | 1/2 |
| energy of one covering of radius 4a and 16a, only J, unit 4 pi J | 0.9897, 0.9994 | 1 - (a/R)^2/6 = 0.9896, 0.9994 |
| radius of one skyrmion at B = 0.8 B_D, unit L_D | 0.2374 (lattice) | 0.2373 (radial equation) |
| the skyrmions have the lowest energy between | 0.229 B_D and 0.802 B_D (lattice, carried to a -> 0) | 0.230 B_D and 0.801 B_D (continuum) |
| spots of the Fourier transform after cooling, distance from the middle | 0.545/a | 2 pi/L_D = 0.524/a |
| phase of a spin after one eighth of the ball | 0.782 | half the area, pi/4 = 0.785 |
| sideways momentum of the electrons, p_y L_y, unit h, for Q = -1, +1, -2, 0 | -0.999, +0.999, -1.992, -0.003 | Q |
| angle of the motion of a pushed knot, alpha = 0.3 | 68.6 degrees | arctan(4 pi/(alpha G)) = 69.7 degrees |
| two opposite layers | 0.0 degrees | 0 |
| rest left by a mesh of step a, power of a | 1.99 | 2 |

The energy at a finite lattice constant lies a little below 4 pi J because neighbouring arrows that differ by an angle cost J(1 - cos), which is less than half the square of the angle. That difference vanishes like (a/R)^2.
