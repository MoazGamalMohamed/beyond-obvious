# Problem session 10 (Lectures 19 and 20): the check of every answer

    python check.py              prints every answer next to its formula, about 80 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy. The files sheet.py, road.py (Lecture 19), well.py and device.py (Lecture 20) are used by check.py.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, the ring | matrix of three atoms with two spins, also with hills and different bridges | flux, alpha, hills, bridges |
| 2, six terms | a random ring; the repulsion is solved for three electrons in all 20 states | the terms, their strength |
| 3, the magnet | Schroedinger equation on the whole sheet of Kane and Mele | length and angle of the magnet |
| 4, sheets | random scattering matrices; then one to three sheets with a rough edge | number of sheets, roughness |
| 5, the ruler | eight-band calculation of the well at every thickness | the two crystals, thickness |
| 6, the strip | Schroedinger equation of the strip at every width | width |
| 7, the wires | strip with six wires, then with a seventh that carries no current | place of the wire |

## What you should see

| Check | Program | Formula |
|---|---|---|
| levels of the ring without flux | -1.960, 0.636, 1.324, each twice | the same |
| fluxes with pairs, even and uneven ring | 0, 1/2, 1 | 0, 1/2, 1 |
| splitting of the pairs | below 1e-14 for hill, i sigma_x, repulsion; 0.33, 0.51, 0.56 for the other three | zero for an even number of minus signs |
| share that crosses 6 and 18 cells | 0.421 and 0.0101 | 0.420 and 0.0099 |
| 18 cells, magnet at 30 degrees | 0.176 | 0.181 |
| T for two and three pairs | 0.02 to 2.00 and 1.02 to 2.92 | 0 to 2 and 1 to 3 |
| rough piece of 40 cells, 1, 2, 3 sheets | 1.00, 0.002, 0.998 | 1, 0, 1 |
| thickness where the gap closes | 6.08 nm | 6.21 nm (straight line) |
| width that halves the gap | 17.6 nm | xi ln 2 = 17.6 nm |
| two meters with the seventh wire | 0.855 and 0.570 | 6/7 and 4/7 |

The written problems and solutions are in the notes of Lectures 19 and 20: https://fisabilalilm.com/topology/
