# Problem session 8 (Lectures 15 and 16): the check of every answer

    python check.py              prints every answer next to its formula, about 3 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more from the jumps between the atoms, by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, the two tips meet | search for zero energy over the whole Brillouin zone while one bridge grows; turns of the sum of the bridges round each zero | strength t3 |
| 2, room temperature | levels of a wide strip of the honeycomb with the field in the phases of the jumps, and of a strip for an ordinary mass | field, effective mass |
| 3, the barrier | amplitude carried from atom to atom through 100 nm; the same for a honeycomb four times finer | energy, height, width |
| 4, two sheets | levels of two sheets, four atoms a cell, in a field; part that passes a wall straight ahead | field, hopping between the sheets |
| 5, the phase diagram | gap at each tip and Berry phases on 60 x 60 tiles, every 5 degrees | m, t', phi |
| 6, light | Schroedinger equation through one full round of the light, state at the tip | field, photon energy |
| 7, the strip | energies of a strip of the Haldane model, distance between the two edge levels | t', width |

## What you should see

| Check | Program | Formula |
|---|---|---|
| tips at t3 = 1.5 t | k1 = 82.8 degrees and -82.8 degrees | cos k1 = (t3/t)^2 / 2 - 1 |
| gap beyond t3 = 2 t | 0.4 t at 2.2 t | 2 (t3 - 2 t) |
| first step at 45 T, graphene and GaAs | 0.236 eV and 0.078 eV | 0.236 eV and 0.078 eV |
| angle of complete passage | 53.5 degrees; 54.9 degrees on the finer honeycomb | 55.3 degrees (cone) |
| levels of two sheets at 2 T, unit h-bar omega_c | 0, 0, 1.38, 2.36, 3.29 | 0, 0, 1.41, 2.45, 3.46 (low energy) |
| angles where the gap closes | 35.3, 144.7, 215.3, 324.7 degrees | sin phi = +-1/sqrt 3 |
| gap from light, 0.191 eV and 2.6e7 V/m | 0.0709 eV | 0.0709 eV |
| length over which the edge levels separate | 2.7 bridges | 2.9 bridges |

The levels of two sheets lie a little below the formula, because the formula holds for energies far below the hopping between the sheets.

The written problems and solutions are in the notes of Lectures 15 and 16: https://fisabilalilm.com/topology/
