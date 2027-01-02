# Lecture 4: the bead that climbs by itself (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about four minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/hoop.py | a bead on a hoop that turns about its vertical diameter, in two ways: Newton's law in space with a very stiff wire; the equation for the angle. Then 19 places of rest and 19 small oscillations, from Newton's law alone | G, radius R, mass m, stiffness K |
| notes/figs.py | the four data figures: lines are formulas, points are simulations | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Newton's program is told no angle equation, no centrifugal term and no Lagrangian. It calculates the force of the wire and its work. The formulas appear only in the comparison at the end.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| the same motion in two ways, 3 s, 1.5 x critical speed | less than 2 x 10^-3 rad apart | theta'' = (Omega^2 cos(theta) - g/R) sin(theta) |
| change of T + U and work of the wire | equal to 5 x 10^-6 J, out of 2 x 10^-2 J | W = change of m Omega^2 R^2 sin^2(theta) |
| angle of rest at twice the critical speed | 75.5 degrees | cos(theta) = g / (R Omega^2) |
| small oscillation at 0.8 of the critical speed | 6.00 rad/s | sqrt(Omega_c^2 - Omega^2) |
| small oscillation at twice the critical speed | 19.4 rad/s | Omega sqrt(1 - Omega_c^4 / Omega^4) |
