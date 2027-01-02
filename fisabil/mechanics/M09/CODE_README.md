# Lecture 9: two bodies become one (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/orbits.py, 1 pair | two bodies with a force between them and Newton's law; beside it one body of the reduced mass | masses m1, m2, first places and velocities |
| sim/orbits.py, 2 earth | the real Earth, day by day, from sim/data/earth2027.txt | the table (JPL Horizons, Sun to Earth) |
| sim/orbits.py, 3 valley | the distance as a ball in U_eff; the same with the sign turned round | taken from part 1 |
| sim/orbits.py, 4 shape | orbits for five first speeds, then a changed law of gravity | first speeds, power |
| sim/orbits.py, 5 planets | the third law for the eight planets; two orbits with one long axis | table EL |
| sim/orbits.py, 6 star | the period of 51 Pegasi from 153 measurements, then the mass of the planet | mass of the star Ms, range of periods fr |
| notes/figs.py | the six data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: m1, m2 the masses, M their sum, mu the reduced mass, r the distance, phi the angle, l (ell) the angular momentum, e the eccentricity, a half the long axis, tau the time of one turn. The program knows only forces and Newton's law; the formulas of the lecture are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| centre of mass | leaves a straight line by less than 1e-14 |
| arrow between the bodies beside one body of mass mu | 5e-10 |
| ball in U_eff beside the two bodies | 7e-10; with the wrong sign the body falls to the centre |
| r beside r0/(1 + e cos phi) | below 1e-8 for e = 0, 0.32, 0.69, 1, 1.56 |
| pull 1/r^2.1 | 382 degrees from nearest point to nearest point; 379.5 for a nearly round orbit |
| planets | slope of the line 1.4999 |
| same long axis, e = 0, 0.5, 0.9 | the same time of one turn |
| 51 Pegasi | 4.2308 days, 57 m/s, 0.053 astronomical units, at least 0.49 of the mass of Jupiter |

Data: NASA/JPL Horizons (public); ELODIE velocities of 51 Pegasi, Naef et al., Astron. Astrophys. 414, 351 (2004), from the NASA Exoplanet Archive.
