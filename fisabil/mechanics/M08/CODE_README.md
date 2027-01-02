# Lecture 8: a momentum that is not mass times velocity (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about two minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/magnet.py, 1 circle | a charge in a uniform field by the Lorentz force, and again from the Lagrangian alone by stationary action, with three vector potentials | charge e, start of S, potentials POT |
| sim/magnet.py, 2 drift | the same charge with a constant force | force F, first speed |
| sim/magnet.py, 3 disk | a coil (Biot and Savart) and charged balls outside it (Faraday's law) | radius a0, length LC, turns NT, current I0, switching time |
| sim/magnet.py, 4 wave | the Schroedinger equation on a grid, two openings, a flux shut in the wall | flux, opening width WS, distance DS, wavelength LAM |
| sim/magnet.py, 5 loop | the sum of A along closed loops | shapes in loops |
| sim/magnet.py, 6 earth | protons in the field of a dipole, Lorentz force only | field B0, momenta rigs, latitudes lats |
| notes/figs.py | the five data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: e is the charge of the particle (negative for the electron), A the vector potential, B the field, p = m v + e A. Nobody tells the programs which momentum is conserved.

## What you should see

| Check | Result |
|---|---|
| circle | p_x = 1.400000 all the time, equal to the height of the centre |
| stationary action beside the Lorentz force | largest distance 5e-4 of the radius, for all three potentials |
| change of the action between two potentials | the same for five different paths |
| drift | -0.35, the formula F/(eB) says -0.35 |
| coil | 6.3 mT inside, 0.002 mT at 10 cm; momentum per charge / A = 1.0000, quick or slow |
| wave, middle of the screen | 1.000, 0.001, 1.000 for the flux 0, 1/2, 1 (unit h/e) |
| loops | sum / flux = 1, 1 around the field, 0 beside it |
| protons from above | below the limit 0 of 701 arrive, above it 436 of 451 |
