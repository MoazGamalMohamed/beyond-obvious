# Problem session 13 (Lectures 25 and 26): the check of every answer

    python check.py              prints every answer next to its formula, about 30 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, the pair | lowest level of a matrix of pair states, in vacuum and above a filled Fermi sea | the attraction N0 V |
| 2, the lone electron | a wave packet on a superconducting chain, followed in time | the ratio of epsilon to Delta |
| 3, two dots | full matrix of the four states; phases followed in time | the levels mu1, mu2 |
| 4, the junction | equation of a junction with friction and a radio wave, solved in time | share of pairs and single electrons, visitors |
| 5, hydrogen | rotation on a mesh of the sphere, exchange as a permutation | the temperature |
| 6, the braid | every word of exchanges on the matrices of four Majorana modes | length of the words |
| 7, the copies | all 2^15 patterns of bad copies | the error p |

## What you should see

| Check | Program | Formula |
|---|---|---|
| binding energy in vacuum for N0 V = 0.8 and 1.2, in units of w | 0 and 0.026 | 0 and 0.026 |
| binding energy in the metal for N0 V = 0.5 | 0.0373 | 0.0373 |
| charge at epsilon = Delta, in units of -e | 0.700 | 0.707 |
| speed at epsilon = Delta, in units of the Fermi speed | 0.700 | 0.707 |
| difference between odd and even, micro-eV | 1.416 | 1.416 |
| time for one radian, ns | 0.465 | 0.465 |
| steps with pairs; with single electrons | 1, 2, 3, 4; 2, 4 | the same |
| allowed states for J = 0, 1, 2, 3 | 1, 9, 5, 21 | the same |
| heat of three quarters of a kilogram, kJ | 527 | 527 |
| longest of the shortest braids, one sense; both senses | 4; 2 | 4; 2 |
| patterns that pass with 1, 2, 3 bad copies | 0, 0, 35 | 0, 0, 35 |
| error after one round and after two, from 1e-2 | 3.6e-5, 1.6e-12 | the same |
| largest error that the round still lowers | 0.1415 | 0.1415 |

The charge and the speed of the packet lie one percent below the formula because the packet holds many momenta.

The written problems and solutions are in the notes of Lectures 25 and 26: https://fisabilalilm.com/topology/
