# Problem session 2 (Lectures 3 and 4): the check of every answer

    python check.py              prints every answer next to its formula, about 90 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy. The third check uses move.py of Lecture 3 (its folder is next to this one in the archive).

Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, coverings of the sphere | adds up the solid angles of small triangles of moments; repeats it after a random rotation and after reversing every moment | winding number and edge angle of each pattern |
| 2, size of a skyrmion | relaxes the whole profile at every field, without the fixed shape of the solution | the field B/B_D |
| 3, direction of motion | solves the Landau-Lifshitz-Gilbert equation for every moment of a lattice and measures the velocity | the damping coefficient alpha |
| 4, helix in a field | relaxes a row of 120 moments per turn and finds the length of the period of lowest average energy | the field B/B_D |
| 5, two levels | diagonalises the matrix; lets random states move downhill on the Bloch sphere | the vector d |
| 6, neutron in a field | sends 200000 neutrons with random speeds through the field and counts those that arrive | length of the magnet, spread of speeds |
| 7, a double touching point | adds up solid angles on balls around each point and around both | the added number c |

## What you should see

| Check | Program | Formula |
|---|---|---|
| coverings of the four patterns | -1, -2, 1, -0.5 | half the winding number times the difference of heights |
| field at which the energy of the skyrmion vanishes | 0.80 B_D | relaxed profile, no closed formula; the rule E_D + 2 E_b = 0 holds below 1e-3 |
| angle between velocity and force | within 0.1 degree of the formula for alpha from 0.05 to 1.3 | tan(angle) = 4 pi Q / (alpha G) |
| field at which the helix disappears | 0.616 B_D | pi^2/16 = 0.617 |
| levels of the matrix | 6 and -4 | 1 + 5 and 1 - 5 |
| field for two turns of the neutron | 75 G | 4 pi v / (gamma l) |
| contrast after N turns | on the curve | exp(-(pi N sigma)^2 / 2) |
| numbers of the two points and of both | 1, 1 and 2 | the sum is conserved |

The written problems and solutions are in the notes of Lectures 3 and 4: https://fisabilalilm.com/topology/
