# Problem session 6 (Lectures 11 and 12): the check of every answer

    python check.py              prints every answer next to its formula, about 15 seconds
    python check.py out.json     also writes the numbers behind the moving pictures of the film

Needed: Python 3 with numpy and scipy, and the file bar.py of Lecture 12 (folder L12/sim, part of this archive).
Every answer of the film is computed once more by a way that does not use the formula of the solution.

| Problem | What the program does | What to change |
|---|---|---|
| 1, a real layer | Newton's law for one round; random free times; all levels of an electron that hops on a closed lattice with 6 and 12 flux quanta | mass, field, density |
| 2, the gold leaf | Newton's law; 400000 free flights between random collisions | time between collisions, field, thickness |
| 3, rotation | Newton's law in a round trap, seen from a turning frame; levels of the trap from the radial Schroedinger equation | frequency, mass |
| 4, a hill | Newton's law with field and hill, slow and fast motion | curvature of the hill |
| 5, Hex | all boards with sides 1 to 4 | side of the board |
| 6, the ring | Schroedinger equation for every seat, energies added while the flux grows | number of levels, slope of the voltage |
| 7, from end to end | Schroedinger equation of a bar with six contacts and a smooth barrier (Landauer-Buettiker) | lanes, height of the barrier |

## What you should see

| Check | Program | Formula |
|---|---|---|
| one round at 10 T, mass 0.067 | 2.39e-13 s | 2 pi m / eB |
| states below the first gap, 12 flux quanta | 12 | one seat for a flux quantum |
| Hall resistance over B/ne, for omega_c tau from 0.001 to 10 | 0.998 to 1.001 | 1 |
| path in the turning frame | circle, 2 rounds in one round of the frame | angular velocity 2 Omega |
| slow turn on a hill with kappa / (m omega_c^2) = 0.24 | 0.4001 omega_c | 0.4 omega_c |
| hill with 0.26 | the electron leaves | limit 1/4 |
| boards of side 4 on which water connects | 32768 of 65536 | one half |
| energy gained with one flux quantum, 1 and 2 levels | 1.000 and 2.000 eV | n eV |
| end to end, Hall, along (2 lanes, 1 passes) | 1.000, 0.500, 0.500 h/e^2 | 1/k, 1/n, 1/k - 1/n |

The written problems and solutions are in the notes of Lectures 11 and 12: https://fisabilalilm.com/topology/
