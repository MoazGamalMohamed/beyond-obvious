# Lecture 7: Berry curvature and the Chern number (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 3 minutes
    python run_all.py out quick      small samples, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/boxes.py | corners of closed surfaces made of flat faces; every angle comes from the lengths of three sides: crooked balls and rings by dice, a goat, a cup and a cup with a handle made of cubes; an arrow carried round every corner | number of solids, size of the dents, the cubes of the animals |
| sim/tiles.py | phases of small loops on the closed surface of momentum. A state is known at the corners of the tiles only. The crystal of the article of 2023, 300 crystals with bridges by dice, coarse nets, the Schroedinger equation round every tile | delta, b, a in sheet() = knob and bridges, levels and bridges in dice(), numbers of tiles |
| sim/seam.py | 200 rules for the zero of the clock, by dice; where does a rule break down, and how do the hands turn round that place? The angle between two rules along the seam | the crystal, the number of rules |
| sim/source.py | a lamp and 300 crooked covers; the lantern of the crystal while the knob delta goes up; touching points of tables that have no special form; the Schroedinger equation while one knob moves, and the push that the other knob feels | shape of the covers, bridges, speed of the knob |
| sim/price.py | the distance between neighbouring states from their overlap; the empty disc round one electron, counted on 48 x 48 atoms; electrons in a magnetic field with a crystal by dice, 24 Landau levels | delta, number of atoms, strength of the crystal |
| sim/problems.py | the answers of the six problems, each by counting or walking, without the formula of the solution | |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The formulas of the notes appear in the comparison, never in the calculation. boxes.py measures with a ruler. tiles.py knows no derivative of a state. The push in source.py comes from the Schroedinger equation, and the program does not know the curvature. The disc in price.py is counted from the filled states in space, and the program does not know the metric there.
Units: momentum in units of 1/a, energy in units of the bridge; for the crystal of the article of 2023 the recoil energy of its laser light. In price.py lengths are in units of the side of the cell and energies in units of the spacing of the Landau levels.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| missing angles of 300 crooked balls, sum of each | 720.000 degrees | 720 |
| the same for 100 crooked rings | 0.000 degrees | 0 |
| corners of one kind less corners of the other: goat, cup, cup with a handle | 8, 8, 0 | 8, 8, 0 |
| arrow carried round a corner, largest distance from the missing angle | 3e-13 degrees | 0 |
| phase of a small tile divided by its area | 2.396 | 2.397 |
| sum of sixteen tiles for five values of delta | 360.000 or -360.000 degrees | 360 or -360 |
| 900 levels of 300 random crystals, largest distance from a whole number | 7e-15 | 0 |
| the same levels, largest distance from the integral of the curvature | 0.01 | 0 |
| coarse nets in which any two states of one tile overlap by more than one half | 357 of 357 right | all |
| Schroedinger equation round 64 tiles, two levels | 1.0000, -2.0002 | 1, -2 |
| 200 rules for the clock on each of three crystals, sum of the whirls | 1, -1, 0 every time | 1, -1, 0 |
| turns of the angle between two rules along the seam | -1.000 | -1 |
| 300 covers, lamp inside or outside | 1.000, 0.000 | 1, 0 |
| jumps of the number while the knob goes up | between -4.04 and -3.99, at 0, between 3.99 and 4.04 | -4, 0, 4 |
| sum of the sideways pushes, lowest level and the next | 1.001, -1.98 | 1, -2 |
| 150 levels, least sum of the metric for one unit of the number | 2.4 | at least 1 |
| empty disc round an electron, delta = 3 and 6, in cells | 1.220, 0.243 | 1.220, 0.243 (metric) |
| 120 crystals in a field, largest gap divided by the ceiling | 0.998 | at most 1 |
| the field alone | 1.000 | 1 |
| footballs with up to 40950 six-sided faces, number of five-sided ones | 12 every time | 12 |
| levels of a spin 1 round its touching point | 2.000, 0.000, -2.000 | 2, 0, -2 |
| d-wave crystal, delta = -3 and 5 | -2.000, 0.000 | -2, 0 |
| mean sideways slip in one Bloch period, in cells | 1.000 | 1 |
