# Lecture 16: Foucault's pendulum (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/foucault.py, 1 | a free puck on a smooth turning disk, straight from outside and with the two forces on the disk | time of one turn, speed |
| sim/foucault.py, 2 | 13 pendulums on a turning ball and one in Paris: gravity to the centre and a wire of fixed length, axes that do not turn | wire, latitudes, swing |
| sim/foucault.py, 3 | the star drawn on the floor at the pole | swings per turn |
| sim/foucault.py, 4 | an arrow carried over a ball, around circles and around crooked loops whose area is counted with random points | latitudes, loops |
| sim/foucault.py, 5 | air drawn to a low pressure, north and south; a storm and a kitchen sink | size, speed, latitude |
| sim/foucault.py, 6 | the quiet tank of 1962 | width, hole, latitude |
| sim/foucault.py, 7 | action of a neutron on two ways between mirrors that move with the Earth | area, wavelength |
| sim/foucault.py, 8 | a pendulum on a floor at rest whose swing is a thin ellipse | wire, width |
| sim/foucault.py, 9 | a ball that falls from a height | height, latitude |
| sim/foucault.py, 10 | a charge bound to a centre in a weak magnetic field | field |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: Omega speed of the turning floor, lambda latitude, omega_0 = sqrt(g/l) tone of the pendulum, l wire, alpha angle of the arrow, A area, R radius of the ball, Ro = v/(2 Omega sin(lambda) ell) Rossby number, ell length of the trip. The formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| puck, two ways of computing | the same within 2e-11 m |
| Paris, one turn of the Earth | 271.3 degrees; 360 sin(lambda) gives 271.1 |
| arrow around the latitude of Paris | 88.9 degrees; area of the cap 89 |
| eight crooked loops | angle = area / R^2 |
| quiet tank | one turn every 3.5 s; measured 3 to 4 s |
| neutron | 91.5 degrees; published calculation 92, measured 95 |
| ellipse of 1 cm, wire of 1 m | turns 21 times faster than the effect of the Earth in Paris |
| fall of 158.5 m in Freiberg | 27.6 mm to the east; measured 28 mm in 1831 |
