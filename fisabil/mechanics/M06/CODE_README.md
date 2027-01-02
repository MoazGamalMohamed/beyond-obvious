# Lecture 6: what the action does not notice (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, under a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/noether.py, 1 | two pucks with a spring that rubs inside | mass m, spring k, friction c, first velocities |
| sim/noether.py, 2 | a planet in x and y | first place and velocity |
| sim/noether.py, 3 | a particle near an attracting screw; the force is a sum over small pieces of the wire | radius R, rise per radian C, depth A, width w |
| sim/noether.py, 4 | a small world: a planet of 28 masses with springs that rub, and a moon | masses Mp, Mm, spring Ks, friction Cs, first spin w0, distance a0 |
| sim/noether.py, 5 | the action of a real path that is shifted, added up from the path itself | the three shifts |
| sim/noether.py, 6 | the real Earth and Moon (numbers, no simulation) | recession of the Moon, moment of inertia |
| notes/figs.py | the three data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The programs know forces and Newton's law. Nobody tells them what is conserved.

## What you should see

| Check | Result |
|---|---|
| pucks | sum of the momenta 1.6 kg m/s, constant; energy 1.28 J to 0.65 J |
| planet | x p_y - y p_x constant to 13 digits, although x and y both appear in the energy |
| screw | angular momentum between 0.44 and 1.31, c p_z between -0.33 and 0.54, their sum 0.980 |
| small world, 60 months | the planet turns more slowly, the moon goes away, the energy falls, the sum 0.912 stays |
| shifted path | change of the action = difference of the two ends: 0, -12.0, -21.6 |
| real Earth | 3.8 cm a year for the Moon means a day longer by 2 ms in a century |
