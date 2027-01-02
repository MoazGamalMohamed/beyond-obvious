# Lecture 2: the fastest ramp (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/slide.py | search for the fastest ramp from the time of each straight piece; race by Newton's law; four balls on one cycloid | G, place of the end (A, B) |
| sim/light.py | the wave equation between air and water, direction of the beam from its phase | speeds C1, C2, points per wavelength N |
| sim/lowest.py | the action of a mass on a spring with 400 random variations; lengths of ways on a sphere | mass m, frequency om |
| notes/figs.py | the five data figures: lines are formulas, points are simulations | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The search is told neither the Euler-Lagrange equation nor the cycloid. The wave program is told neither rays nor the law of refraction. The action of the spring is added up from its definition. The formulas of the notes appear only in the comparison at the end.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| fastest ramp found, largest distance from the cycloid | 9 x 10^-4 m (60 pieces) | x = r (theta - sin theta), y = r (1 - cos theta) |
| its time | 0.687 s | theta_1 sqrt(r/g) = 0.687 s |
| race: line, arc, cycloid | 0.806 s, 0.703 s, 0.687 s | line: sqrt(2 (x_1^2 + y_1^2)/(g y_1)) = 0.806 s |
| four balls on one cycloid | 0.703 s each | pi sqrt(r/g) = 0.703 s |
| beam in water, 21, 35, 50 degrees in air | 15.5, 26.2, 35.5 degrees | 15.4, 25.8, 35.1 degrees |
| spring: the single hump stops raising S | at 0.501 of an oscillation | 1/2 |
| sphere: arc of 120 degrees pushed aside by 0.2 | 2.094 -> 2.120 | longer below 180 degrees |
| sphere: arc of 240 degrees pushed aside by 0.2 | 4.189 -> 4.171 | shorter above 180 degrees |
