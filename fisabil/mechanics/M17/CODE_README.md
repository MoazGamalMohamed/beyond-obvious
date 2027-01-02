# Lecture 17: the nut that flips in space (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/nut.py, 1 | a crooked stone of 400 grains: angle between omega and ell, directions tried one by one | grains, shape |
| sim/nut.py, 2 | a nut of six masses and stiff springs, Newton's law for every mass, spun about each axis | masses, springs, push |
| sim/nut.py, 3 | time between flips against the size of the push | push |
| sim/nut.py, 4 | a heavy rod and a light rod, next to the bead on a turning hoop | masses, start |
| sim/nut.py, 5 | the same nut with soft springs that rub | springs, friction |
| sim/nut.py, 6 | a phone thrown up, with measured inertias | inertias, start |
| sim/nut.py, 7 | a rigid Earth | flattening |
| sim/nut.py, 8 | the lines of the map | inertias |
| sim/nut.py, 9 | a plate thrown up, 60 masses | tilt, spin |
| sim/nut.py, 10 | a solid and a hollow cylinder on a slope | slope, length |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: I_1 < I_2 < I_3 principal moments of inertia, omega spin of the body, ell angular momentum, T kinetic energy, sigma growth rate of a small tilt, varepsilon the first tilt, theta tilt. Euler's equations are the comparison in parts 2 and 4, and the equation that is solved in parts 3, 6, 7 and 8.

## What you should see

| Check | Result |
|---|---|
| crooked stone | 7 degrees between omega and ell; three directions where they line up |
| six masses, smallest and largest axis | tilt stays below half a degree |
| six masses, middle axis | flips at 2.51, 7.10, 11.69 s; Euler's equations 2.51, 7.09, 11.68 |
| push ten times smaller | 1.32 s longer each time; 2 ln(10)/sigma = 1.32 |
| rubbing springs | ends on the largest axis with 0.47 of the energy; I_1/I_3 = 0.45 |
| phone | from +17 to -17 rad/s within 0.6 s, as published |
| Explorer 1 | 750 turns a minute, inertia 100 times larger: one turn in 8 s, as heard |
| plate | two wobbles for every turn |
| rigid Earth | 305 days; measured 433 |
