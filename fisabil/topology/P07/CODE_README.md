# Problem session 7 (Lectures 13 and 14): the check of every answer

    python check.py              prints every answer next to its formula, about 5 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, who crosses | Schroedinger equation of all states of the filled band while a force turns their momentum once | force, delta |
| 2, the sum | phases of the states over small tiles of the torus, below every gap, for flux 1/3 and 2/5; what every band takes from every other at one momentum | flux p/q |
| 3, time reversal | curvature at k and at -k for a crystal with real hoppings and for the crystal of Lecture 13 | hoppings, delta |
| 4, change by two | Chern number and smallest gap while delta grows, with equal and with different hoppings | delta, difference of the hoppings |
| 5, half a quantum | all levels of a closed sheet of 24 x 24 cells with signs on the hoppings | side of the sheet |
| 6, three sevenths | phases of the states over small tiles, below each of the six gaps | flux p/q |
| 7, the laboratory | positions of the atoms of two layers, and a search for the places where they meet again; edges of the bands at flux 1/3 | side of the new cell, hopping |

## What you should see

| Check | Program | Formula |
|---|---|---|
| drift in one round, work on a cell 0.05 t, gap 4 t | 0.999 cells | 1 |
| the same with work 3 t | 0.97 cells, 23 % left the band | the formula fails |
| Chern numbers at flux 1/3 | 1, -2, 1 | sum 0 |
| curvature at k plus curvature at -k, real hoppings | 3e-14 of the largest | 0 |
| changes of C, hoppings 1.2 t and 0.8 t | at delta = -8, -1.6, 1.6, 8 t | -8 t, -4 (tx - ty), 4 (tx - ty), 8 t |
| largest energy at flux 1/2 | 2.8284 t | 2 sqrt(2) t |
| Chern numbers below the gaps at flux 3/7 | -2, 3, 1, -1, -3, 2 | r = 3 C + 7 s |
| nearest places where the layers meet | 24.9 nm | 25 nm |
| first gap at flux 1/3 | 1.268 t | (3 - sqrt 3) t |

The written problems and solutions are in the notes of Lectures 13 and 14: https://fisabilalilm.com/topology/
