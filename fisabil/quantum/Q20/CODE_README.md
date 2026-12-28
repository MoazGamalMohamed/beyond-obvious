# Lecture 20: Amplitude amplification, quantum counting, quantum walks (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, less than one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/amplify.py | an algorithm A made from random gates and its amplification, gate after gate; counting the keys with phase estimation; opening drawers at random | qubits, wanted success p, steps, N, M, the numbers T |
| sim/walk.py | the quantum walk and the random walk on a line; the quantum walk with lost phases | steps, start of the direction, probability q, number of runs |
| sim/maze.py | Schrodinger's equation on every room of the maze; random walkers | height n of a tree, time, strength g of the hopping, number of walkers |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the circuits, the three steps, the maze, and the written lecture | |

The closed formulas (rotation law, bound of the counting, width of the walk, line of columns) are not used in sim/; they are only drawn beside the points.

## What you should see

| Check | Simulation | Theorem |
|---|---|---|
| p = 0.0112, probability after 7 steps | 0.9996 | sin^2(15 theta), difference below 1e-13 |
| N = 1024, M = 100, T = 64: outcomes 6, 58, 57, 7 | 0.224, 0.224, 0.183, 0.183 | the same; together 0.81, at least 8/pi^2 |
| T = 256: error in 81 % of the runs | counting 0.76 key, random drawers 24 | below 12.0; 24.9 |
| three steps from place 0, direction 0 | 1/8, 1/8, 5/8, 1/8 | the same |
| width after 100 steps | quantum 54.1, random 10.0 | 54.1, 10 |
| width with the direction measured in every step | 10.1 | 10 |
| maze n = 8 (1022 rooms), exit | 0.587 at time 10.1 | line of columns, difference below 1e-13 |
| maze n = 12 (16382 rooms), exit | 0.504; random walkers 5e-5 within 48 steps | walkers below 48/8191 = 6e-3 |

Symbols: A algorithm, p its probability of success, theta its angle, k steps, P_k probability of success, N drawers, M keys, T tries, m outcome, x place, n steps of the walk or height of a tree, W width, q probability of losing the phase in one step, tau time.
