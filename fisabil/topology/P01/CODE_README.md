# Problem session 1 (Lectures 1 and 2): the check of every answer

    python check.py              prints every answer next to its formula, about 10 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.

Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, winding numbers of closed curves | adds up the small turns of the arrow over 4000 points of the curve; then with only 3 to 12 points, to show when counting fails | the list of curves; the numbers of points |
| 2, a sum of two rotations | the same count for e^{2it} + a e^{-it}, and the places where the length of the sum is smallest | the values of a |
| 3, flux in a cylinder with a thin wall | solves London's equation inside the wall with Bessel functions and gives the share of the flux quantum that is left | radius R, wall d, penetration depth lam (nm) |
| 4, largest current of the uniform state | searches the maximum of the current; lets a small ripple grow or die in the time-dependent equation and compares its rate with the formula | wave number Q |
| 5, chain of arrows | draws chains of arrows at a temperature and counts the average cosine between arrows r steps apart | K = J / k_B T, distance r |
| 6, helium film at 1.2 K | the jump of the superfluid density and the exponent at the transition in SI units | temperature |
| 7, first vortex in NbTi | flux quantum, first critical field, distance and number of vortices in SI units; energy of one vortex as an integral over field and current | lengths xi and lam, applied field |

## What you should see

| Check | Program | Formula |
|---|---|---|
| winding of e^{2it} + a e^{-it}, a = 0.99 and a = 1.01 | 2 and -1 | the arrow length vanishes only at a = 1 |
| flux in the cylinder, R = 1000 nm, d = 20 nm, lam = 60 nm | 0.726 | 1/(1 + 2 lam^2/(R d)) = 0.735 |
| largest current, at Q | 0.385 at 0.577 | 2/(3 sqrt 3) = 0.385 at 1/sqrt 3 = 0.577 |
| average cosine, K = 3, five steps | 0.348 | (I1/I0)^5 = 0.349 |
| energy of the vortex outside its core | 4.208 | ln(lam/xi) + 0.116 = 4.210 |

The formula for the cylinder holds for a wall that is thin compared with lam. For a thicker wall the program shows how the two answers separate.
The written problems and solutions are in the notes of Lectures 1 and 2: https://fisabilalilm.com/topology/
