# Lecture 1: the number hidden in every path (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/action.py | the action S of any path from its definition; 39 random heights that move so that S falls (gradient descent) | mass M, acceleration G, duration TAU, potential energy (fall, spring) |
| sim/neutron.py | part 2: the wave equation on two roads; part 3: sum of (T - U) dt on the same roads | wavelength, Bragg angle, distance of the slabs, area between the roads |
| sim/ramps.py | Newton's law along three ramps | place of the end (A, B), G |
| notes/figs.py | the six data figures: lines are formulas, points are simulations | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The search in action.py is not told y'' = -g. The wave in neutron.py is not told the action, and the action is not told the wave. The formulas of the notes appear only in the comparison at the end.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| path found by the search, largest distance from the parabola | 5 x 10^-8 m | g t (tau - t)/2 |
| its acceleration | -10.0 m/s^2 at every point | -g |
| action of the parabola | -1.00 J s | -m g^2 tau^3/24 |
| spring, largest distance | 6 x 10^-4 m | sin(omega t)/sin(omega tau) |
| nine peaks of the wave, (S_2 - S_1)/h | -4 ... 4 within 0.01 | whole numbers |
| neutron at 30 degrees, (S_2 - S_1)/h | 4.76 | m^2 g lambda A sin(alpha)/h^2 |
| three ramps, time of descent | 0.806 s, 0.703 s, 0.687 s | integral of ds/v |
