# Lecture 10: the orbit that turns (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/turning.py, 1 circle | Newton's law with the pull 1/r^2: is the tip of the velocity on a circle? does the arrow e stay? then the pull 1/r^2.1 | first speed, power |
| sim/turning.py, 2 sphere | orbits of one energy lifted to the sphere | eccentricities |
| sim/turning.py, 3 power | angle from nearest point to nearest point for the pulls 1/r^p | list p, first speeds |
| sim/turning.py, 4 planets | Sun and eight planets for 200 years, with Newton alone and with the first correction of general relativity; each planet alone; each planet as a ring | bodies, masses RATIO, sim/data/start1900.csv |
| sim/turning.py, 5 einstein | free fall in Schwarzschild's space-time from the metric alone; the star S2; the double pulsar | r_s/r0, e, mass and period of S2 |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: GM of the Sun, mu the reduced mass (m for a light body), l (ell) the angular momentum, e the eccentricity and the arrow of that length, r0 = ell^2/(GM mu^2) the distance of the bottom of the valley, a half the long axis, p the power of the force, varpi the direction of the nearest point, r_s = 2GM/c^2 the Schwarzschild radius. The programs know only forces (or the metric) and first places; the formulas of the lecture are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| tip of the velocity | leaves a circle by about 1e-11; radius GM mu/ell, centre at e times the radius |
| arrow e | moves by less than 1e-10 in one round |
| four orbits of one energy on the sphere | in planes through the centre to 1e-11 |
| pulls 1/r^p, nearly round orbit | 2 pi/sqrt(3 - p) to 0.06 degrees |
| Mercury, NASA/JPL 1900 to 2100 | 575.3 arcseconds in a century |
| our Sun and planets, Newton alone | 532.3 |
| our Sun and planets with 1PN | 575.3; our Mercury stays within 3000 km of the one of NASA/JPL for 200 years |
| Jupiter alone | 154 (formula for a far ring: 155) |
| Mercury in Schwarzschild's space-time | 43.0 arcseconds in a century |
| S2 | 12.1 arcminutes in a round, nearest distance 119 au, 7.7e3 km/s |

Data: NASA/JPL Horizons (public), 1 January 1900 and Mercury every 44 days; masses from DE440; orbit of S2 from GRAVITY Collaboration, Astron. Astrophys. 636, L5 (2020).
