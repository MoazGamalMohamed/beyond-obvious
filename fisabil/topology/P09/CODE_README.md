# Problem session 9 (Lectures 17 and 18): the check of every answer

    python check.py              prints every answer next to its formula, about 45 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy.
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, the top and the electron | Newton's law for a spinning disc on its axis; Schroedinger equation for an electron that is pushed | mass, radius, turns a second; lambda, J, field |
| 2, a shift with a limit | an electron in a crystal of cell 0.3 nm is pushed to the momentum K | lambda, J, K |
| 3, a bar of iron | Boltzmann equation with collisions that prefer one side, plus the Berry curvature | impurities, share of skew scattering |
| 4, five magnets | sum of the Berry curvature over the occupied states; no symmetry is given to the program | direction of the moments, squeeze, spin-orbit coupling |
| 5, storeys | full matrix of the film; Chern number from the phases of the waves | ratio of the two bridges, J |
| 6, cooling | sum over electrons of all energies with the Fermi distribution | activation energy |
| 7, the wall | Schroedinger equation for a film with six wires and 32 walls | walls, width |

## What you should see

| Check | Program | Formula |
|---|---|---|
| speed of the tip of the axis | 0.0277 m/s to the side, 0 forward | 0.0278 m/s |
| speed of the electron to the side | 75.7 m/s | 76.0 m/s |
| shift at K = 1, 2, 4 per nm | 0.350, 0.441, 0.475 nm | 0.354, 0.447, 0.485 nm (only near momentum zero) |
| Hall resistivity when the resistivity doubles | x 4.00 (curvature), x 2.00 (skew scattering) | x 4, x 2 |
| signal of the five magnets, unit e^2/h | 0, 0, 0, -0.082, 0 | zero by symmetry, except the fourth |
| storeys at ratio 0.5 and 0.8, J = 0.12 | 3 and 6 | 3 and 5 (short formula, holds for thick films) |
| temperature for a leak of 1e-4 at T0 = 0.41 K | 0.0445 K | T0 / 9.2 = 0.0445 K |
| difference of the two resistances at a wall | 2.000 for all 32 walls | 2 |

The written problems and solutions are in the notes of Lectures 17 and 18: https://fisabilalilm.com/topology/
