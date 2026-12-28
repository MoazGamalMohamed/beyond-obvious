# Problem session 11 (Lectures 21 and 22): the check of every answer

    python check.py              prints every answer next to its formula, about 30 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy. The files model.py, flow.py (Lecture 21) and crystal.py (Lecture 22) are used by check.py.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, the tube | energies of the end of a tube for every flux, with twelve random ends | the material, the end |
| 2, the bridge | Schroedinger equation of two edge channels with a bridge of finite length | speeds, strength and length |
| 3, two sheets | positions of the packets, and a strip of the two sheets | strength of the bridge |
| 4, eight signs | counts all 256 patterns; follows the packets in 24 random crystals | the crystal |
| 5, the contour | a crystal cut into a plate: energies of its face over the whole zone | the energy, the two flipped signs |
| 6, the resistance | Boltzmann equation for 360 directions with a round impurity | radius of the impurity |
| 7, the star | all terms up to the third power that the symmetries allow | the symmetries, the energy |

## What you should see

| Check | Program | Formula |
|---|---|---|
| lines that cross the middle, odd and even material | 1 always; 0 or 2 | odd; even |
| share that goes forward, same and opposite direction | 1 and 0 | 1 and 0 |
| width of the gap, speeds 4 to 1, bridge 10 meV | 16 meV | 16 meV |
| bridge that closes the gap, m = 0.6 | 0.6 | m |
| strong patterns | 128 of 256 | one half |
| signs and packets agree | 24 of 24 | all |
| crossings of the four sides | 1, 1, 1, 1 | 1, 1, 1, 1 |
| ratio of the resistances, small impurity | 0.2503 | 1/4 |
| the same with kF R = 4 | 0.95 | close to 1 |
| terms with sigma_z | kx^3 - 3 kx ky^2 | the same |
| farthest and nearest momentum at 0.25 eV, Bi2Te3 | 0.980 and 0.819 per nm | 0.980 and 0.82 per nm |

The written problems and solutions are in the notes of Lectures 21 and 22: https://fisabilalilm.com/topology/
