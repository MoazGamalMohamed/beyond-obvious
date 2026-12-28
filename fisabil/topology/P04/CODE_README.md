# Problem session 4 (Lectures 7 and 8): the check of every answer

    python check.py              prints every answer next to its formula, about 45 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.

Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, pentagons of a ball | points on a ball that repel each other; counts the neighbours of every point | number of points |
| 2, the ant | hundreds of paths of small straight steps, pressed back on the ball after each step; adds up the circle through their ends | length of the paths |
| 3, displacement to the side | solves the Schroedinger equation with a force forward and backward; no curvature is used | delta, duration of the round |
| 4, ceiling of the gap | all levels of electrons in a magnetic field on a fine net with four wells; the number comes from counting electrons when one flux quantum is added or removed | depth of the wells |
| 5, one atom too many | all levels of 300 rows with random bridges | number of cells |
| 6, a third bridge | counts the states at zero energy of 361 open rows with random bridges | number of cells |
| 7, phase along a way | places of all electrons on a ring of 60 cells, without any momentum | the way in the plane (t1 - t2, m) |

## What you should see

| Check | Program | Formula |
|---|---|---|
| sum of (6 - corners of a cell) | 12 for 32 to 300 cells | 6 (V - E + F) = 12 |
| circle with r = 1000 km on the Earth | 25.8 km shorter than on paper | pi r^3 / (3 R^2) |
| mean displacement for delta = -1, 1, 3 | 1.000, -1.000, 0.000 cells | the Chern number |
| gap over ceiling without a crystal | 0.995 (net of finite width) | 1 |
| gap over ceiling with wells | below 1 as long as the number is 1; above 1 only after it became 0 | gap <= 2 pi hbar^2 rho / (m C) |
| middle level of a row with one atom more | below 1e-14 | 0 |
| pairs of end states | equal to the phase diagram in all rows | roots inside the unit circle |
| phase for m = 0 ... 4 | within 5e-4 pi of the curve | pi (1 - m / sqrt(1 + m^2)) |
| a round about the closing point, and beside it | 1.0000 and 0.0000 turns | 1 and 0 |

The written problems and solutions are in the notes of Lectures 7 and 8: https://fisabilalilm.com/topology/
