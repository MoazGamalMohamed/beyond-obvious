# Lecture 3: an equation that does not care how we measure (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about two minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/double.py | the double pendulum in three ways: the two Euler-Lagrange equations; Newton's law alone with two steel rods; another coordinate with numerical derivatives of T - U. Then two copies that start almost together | G, length l, mass m, stiffness K, START, PAIR |
| sim/lift.py | balls that fall over the ground, seen from the floor of a lift; a cloud of atoms in a laboratory and in a capsule | G, the accelerations of the lift |
| notes/figs.py | the four data figures: lines are formulas, points are simulations | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Newton's program is told neither angles nor a Lagrangian. The lift program is told nothing about inertial forces. The formulas of the notes appear only in the comparison at the end.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| double pendulum, two calculations, first 5 s | 3 x 10^-4 m apart at most | the two equations |
| largest tension in the first rod, first 5 s | about 10 weights of a ball | not needed by the equations |
| another coordinate, phi = theta_2 - theta_1 | 5 x 10^-7 rad apart | the same motion |
| two copies, 10^-3 rad apart at the start | 1 m apart after 4.4 s | chaos, Lecture 28 |
| acceleration seen inside the lift, a = 0, 2, -10 m/s^2 | -10, -12, 0 m/s^2 | -(g + a) |
| cloud of atoms after 1 s | falls 5.0 m in the laboratory, 0 in the capsule | g t^2 / 2 |
