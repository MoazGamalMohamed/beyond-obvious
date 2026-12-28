# Problem session 16 (Lectures 31 and 32): the check of every answer

    python check.py              prints every answer next to its formula, about twenty seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, moiré pattern | draws the points of the two lattices and measures the distance between the places where they meet | angle, lattice steps |
| 2, one line | counts the energy levels below the gap of two crystals with a doubled cell in a growing field | staggered potential, mass |
| 3, far voltage | 200 000 random walkers between four contacts | number of walkers, number of contacts |
| 4, Kelvin wave | shallow water around the equator, step by step from a hill at rest | speed, width of the hill |
| 5, two planets | all frequencies of the water for three forms of the Coriolis parameter | the function f(y) |
| 6, magnon gap | all energies of a piece with 648 moments | D, size |
| 7, states at the wall | a row of 60 sites, states that are not changed by the row | hops, energy |

## What you should see

| Check | Program | Formula |
|---|---|---|
| moiré period at 0 and 1 degree, nm | 13.9, 9.9 | the same |
| slope of the gap line in the two crystals | 1, 0 | whole numbers |
| voltage between contacts 3 and 4, in units of I/G | 0.251 | 1/4 |
| time to cross 10^4 km | 48.2 days | 48.2 days |
| distance at which the height is one half | 375 km | 381 km |
| waves to the east and to the west: Earth, reversed planet, planet with f = beta abs(y) | (2,0), (0,2), (0,0) | the same |
| magnon gap for D = 0.1 J | 2.08 meV | 6 sqrt(3) D S |
| states at the wall for E = 0, 1.2, 1.7 | 2, 1, 0 | turns of the curve |

The half height differs from the formula by less than one step of the grid. The second model has electrons that do not repel one another, so it can show a fraction in the start of the line but never in its slope.

The written problems and solutions are in the notes of Lectures 31 and 32: https://fisabilalilm.com/topology/
