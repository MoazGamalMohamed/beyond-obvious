# Problem session 12 (Lectures 23 and 24): the check of every answer

    python check.py              prints every answer next to its formula, about 30 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy. The files crystal.py (Lecture 23), balance.py and jet.py (Lecture 24) are used by check.py.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, source or sink | flux of the curvature out of a box; search for the smallest gap from random places | the matrix, the perturbation |
| 2, double source | the same, with random perturbations with and without the quarter turn | size of the perturbation |
| 3, the orbit | levels of a whole plate in a magnetic field, counted at one energy | thickness, field, energy |
| 4, no battery | speeds of all occupied states of the crystal in a magnetic field | the two Fermi levels |
| 5, two electrons | states counted on a mesh; pump and leak followed in time | the fields, the times |
| 6, two meters | voltage on the plate from the conservation of charge | anisotropy u, resistivity |
| 7, the pion | sum over all pairs of photons in a large box | number of colors |

## What you should see

| Check | Program | Formula |
|---|---|---|
| charge of the first point | -1 | -1 |
| its place after the perturbation, 1/nm | (-0.05, -0.1, -0.05) | the same |
| charge of the double point, and of its two parts | 2; 1 and 1 | 2; 1 and 1 |
| levels that pass the energy for one more cell of 1/B | 0.0201 | 0.0201 (0.0223 with sharp corners) |
| current at rest; with two Fermi levels, over the formula | 0; 1.00 | 0; 1 |
| first Landau level at 1 T | 18.1 meV | 18 meV |
| share of the electrons that has moved | 2.28e-5 | 2.3e-5 |
| conductivity with the field over without | 2.24 | 2.25 (weak field) |
| readings for u = 5 and half the resistivity | 1.71 and 0.185 | 1.72 and 0.185 |
| width of the pion for three colors | 7.81 eV | 7.76 eV |

The written problems and solutions are in the notes of Lectures 23 and 24: https://fisabilalilm.com/topology/
