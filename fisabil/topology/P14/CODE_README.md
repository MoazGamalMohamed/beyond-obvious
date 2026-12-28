# Problem session 14 (Lectures 27 and 28): the check of every answer

    python check.py              prints every answer next to its formula, about 30 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, level repulsion | random matrices of three symmetries added to two levels, average change of the distance | the distance rho, the step |
| 2, spins in a field | full spectrum of nine spins on a ring, ratio of neighboring spacings | strength and direction of the fields |
| 3, even numbers | Chern number of random sheets from the states on a mesh | singlet or triplet pairs |
| 4, Dirac cones | all masses that satisfy the conditions, found as the null space of a matrix | the number of cones |
| 5, glide reflection | random chains with glide and time reversal, search for the smallest gap | number of orbitals, range of the hopping |
| 6, corner charge | electron density of a hexagonal plate with 91 cells | hopping inside the cell, symmetric disorder |
| 7, the card | Chern number on a mesh, rotation eigenvalues at three points | the power n |

## What you should see

| Check | Program | Formula |
|---|---|---|
| repulsion times 2 rho / delta^2 for n = 2, 3, 5 | 1.00, 2.00, 3.99 | 1, 2, 4 |
| ratio of spacings: field in a plane, field in space, no field | 0.525, 0.592, 0.675 | 0.531, 0.600, 0.674 |
| Chern numbers of 300 singlet sheets | all even | even |
| rule of the four points for 300 triplet sheets | right in 300 | right |
| cones that remain for 1 to 6 cones | 1, 0, 1, 0, 1, 0 | the same |
| crystals with a gap after 6 levels, and after 8 | 0 of 24, 24 of 24 | none, possible |
| charge at one corner, 2 and 3 electrons missing | 0.33, 0.50 | 1/3, 1/2 |
| Chern numbers of three bands with the card 1, i, 1 | 1, 5, -3 | 1 modulo 4 |

The ratios of the spacings lie about one percent from the values of very large random matrices because nine spins have only 512 levels. With symmetric disorder the plates keep the same number of missing electrons.

The written problems and solutions are in the notes of Lectures 27 and 28: https://fisabilalilm.com/topology/
