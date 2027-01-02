# Lecture 5: the force that we never wrote (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about two minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/force.py, 1 and 2 | a skier on a dome of ice; the ice is a stiff spring that pushes and never pulls | mass m, radius R, stiffness K, first speed v0 |
| sim/force.py, 3 | ball, cylinder and ring on a ramp, with sliding friction at the point of contact | angle al, friction mu, radius b |
| sim/force.py, 4 | a spinning skate on tilted ice; a strong force against sideways slipping | tilt al, spin w |
| sim/force.py, 5 | a steel ball on a turning table, with sliding friction | turns of the table Om, radius c |
| notes/figs.py | the three data figures: lines are formulas, points are simulations | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The programs are told no Lagrangian, no multiplier and no equation of constraint. The formulas appear only in the comparison at the end of every test.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| the skier leaves the dome | 48.2 degrees | cos(theta) = 2/3 |
| a skier who starts with 5 m/s, R = 10 m | 41.4 degrees | cos(theta) = 2/3 + v0^2 / (3 g R) |
| ice ten times stiffer | depth ten times smaller, the same force | lambda = -k f |
| 3 m on a ramp of 20 degrees: ball, cylinder, ring | 1.57 s, 1.62 s, 1.87 s | acceleration g sin(alpha) / (1 + I/(m b^2)) |
| ball with friction 0.3 begins to slip | between 44 and 48 degrees | tan(alpha) = 3.5 mu, 46.4 degrees |
| path of the skate | within 1 mm of a cycloid | x = h sin^2(wt), y = h (wt - sin(2wt)/2), h = g sin(alpha) / (2 w^2) |
| ball on a table with 45 turns a minute | 4.667 s for one round | 3.5 turns of the table, 4.667 s (measured by Lewis and Murray: 4.38 s) |
