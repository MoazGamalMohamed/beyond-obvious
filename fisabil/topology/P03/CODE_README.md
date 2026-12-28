# Problem session 3 (Lectures 5 and 6): the check of every answer

    python check.py              prints every answer next to its formula, about 20 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.

Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, width of the band and mass | finds all levels of finite rows, squares and cubes; pushes a wave packet with a steady force and measures its acceleration | size of the lattice, force F |
| 2, one different atom | sends a wave packet towards the atom and adds up what lies behind it at the end | energy difference u, step angle ka |
| 3, atoms in a row of light | solves the Schroedinger equation in the light and the force, without any band | mass, distance of the wells, acceleration |
| 4, two ways between two insulators | adds up solid angles of small triangles of the vector d; finds the smallest gap along both ways | strength b |
| 5, a cat that bends its back | 24 point masses whose total angular momentum is kept at zero in every small step | tilt beta, ratio kappa of the two moments of inertia |
| 6, the pendulum of Foucault | Newton's law on a turning Earth; a vector that is carried round a circle of latitude in small steps | latitude |
| 7, phase without approximation | solves the Schroedinger equation for one full round | speed of rotation, angle theta of the cone |

## What you should see

| Check | Program | Formula |
|---|---|---|
| width of the band, in units of t | grows towards 4, 8 and 12 with the size of the lattice | 4 t, 8 t, 12 t |
| acceleration divided by force (units with mass 1/2) | 1.99 | 2 |
| part of the wave that crosses | within 3e-3 of the formula at 20 points | 1 / (1 + (u / (2 t sin ka))^2) |
| time of a round and farthest distance | 8.3 ms and 4.0 micrometre; half of both for twice the force | h/(F a) and width/F |
| smallest gap on the two ways | 0 and 1 | the shifted momentum keeps the length of every vector |
| turn of the cat for kappa = 3/2, beta = 49.8 degrees | 180 degrees | 2 pi (1 - cos(beta) / (cos(beta)^2 + kappa sin(beta)^2)) |
| turn of the pendulum in a day | on the curve at five latitudes | 360 degrees times the sine of the latitude |
| phase beyond the first two terms | approaches the third term as the round becomes slower | -(pi/2) (hbar omega / gap) sin(theta)^2 |

The written problems and solutions are in the notes of Lectures 5 and 6: https://fisabilalilm.com/topology/
