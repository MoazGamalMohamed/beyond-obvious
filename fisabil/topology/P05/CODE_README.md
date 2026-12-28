# Problem session 5 (Lectures 9 and 10): the check of every answer

    python check.py              prints every answer next to its formula, about 10 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, reach of the edge state | all levels of a row of 40 cells; adds the probability cell by cell | the two bridges |
| 2, from end to end | Schroedinger equation for an electron that starts at the left end | number of cells, bridges in meV |
| 3, two states at one end | all levels of a row of 60 cells with a bridge that skips a cell; 100 rows with random bridges; then a bridge between first atoms | the bridges |
| 4, charge of a third | electrons counted around a border between two orders, in a row of 1201 atoms | ratio m / Delta |
| 5, which ways pump | places of all electrons on a ring of 40 cells while the parameters go round | the ways in the plane (t1 - t2, m) |
| 6, a wave over atoms | places of all electrons on a ring while the wave moves | p, q, height of the wave |
| 7, half a round | Schroedinger equation for every electron while the right half of the row changes | duration of the half round |

## What you should see

| Check | Program | Formula |
|---|---|---|
| length of the edge state for bridges 1 and 3 | 0.910 cells | 1 / ln 3 |
| probability in the first four cells | 0.99985 | 1 - (1/9)^4 |
| arrival at the other end, 5 and 10 cells | 8.8 ps and 282 ps | h / (4 epsilon) |
| four levels of the row with the third bridge | below 1e-8 of the bridge | 0 |
| charge for m / Delta = 0.577, level occupied | -0.332 e | -arctan(Delta / m) / pi = -1/3 |
| electrons for the five ways | 0, 1, -1, 1, -1 | number of turns about the closing point |
| electrons for p/q = 1/3, 2/3, 2/5, 3/5 | 1, -1, -2, 2 | C p = 1 + s q |
| charge after half a round, both directions | +0.499 e and -0.499 e | +1/2 and -1/2 |

The written problems and solutions are in the notes of Lectures 9 and 10: https://fisabilalilm.com/topology/
