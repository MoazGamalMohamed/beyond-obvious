# Problem session 15 (Lectures 29 and 30): the check of every answer

    python check.py              prints every answer next to its formula, about one minute
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, round bus | exact energies of four electrons that repel one another on a torus | number of flux quanta, number of electrons |
| 2, missing electron | random places that follow the square of the wave function, density around one electron | the exponent, number of electrons |
| 3, two kinds of drops | charges that arrive at random moments, noise of the current | share of the electrons in the current |
| 4, composite fermion | a particle followed step by step in the whole field and in the field that remains | density, field |
| 5, cluster of quasiholes | density of 26 electrons around n quasiholes, the missing charge gives the angle | the number n |
| 6, code on a cube | independent conditions on three surfaces, all energies of the cube | the surface |
| 7, surface code | random flips repaired with the smallest number of changes | probability of a flip, width |

## What you should see

| Check | Program | Formula |
|---|---|---|
| states with zero energy for 12 and 13 flux quanta | 3, 13 | 3, 13 |
| exponent of the pair density, full level and one third | 1.99, 5.73 | 2, 6 |
| electrons missing around one electron | 1.02, 0.96 | 1, 1 |
| slope of the noise with half of the current by electrons | 0.668 | 2/3 |
| radius in the remaining field and in the whole field | 0.16, 0.008 micrometers | the same |
| charge missing around 1 to 5 quasiholes | 0.22, 0.43, 0.63, 0.82, 0.97 | 0.2, 0.4, 0.6, 0.8, 1 |
| ground states on surfaces with 0, 1, 2 holes | 1, 4, 16 | 1, 4, 16 |
| errors for widths 3, 5, 7 at a flip probability of 0.02 | 6.6, 2.0, 0.59 times 10^-3 | equal factors |

The exponent at one third lies below 6 because the fit needs distances at which the next term of the density is already felt. The model of problem 7 has perfect measurements and only one kind of error, so its numbers are not those of a real device.

The written problems and solutions are in the notes of Lectures 29 and 30: https://fisabilalilm.com/topology/
