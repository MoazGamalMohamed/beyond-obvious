# Lecture 10: circuits that erase nothing (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about two minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/erase.py | a bead in water, held by light in two wells (Langevin equation): the heat of an erasure, and of the same process without erasure | wall WALL and tilt TILT in units of kT, durations TIMES, number of beads BEADS |
| sim/gates.py | every reversible operation on three bits that gates on two bits reach, with and without the Toffoli gate; the shortest circuit of each | the lists of gates |
| sim/clean.py | the last carry of a sum on ten qubits, and interference before and after the computation runs backwards | number of digits N, the angles |
| sim/spins.py | a Toffoli gate with one microwave pulse on three electrons in silicon (Schrödinger equation, no rotating frame) | frequencies F, exchange J, TURNS, STEPS |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

No program contains ln 2, the number of affine operations, the visibility or a truth table: they come out. The formulas are used in figs.py and in one column of clean.py, only for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| heat of an erasure, long duration, in kT | 0.68 +- 0.01 | at least ln 2 = 0.693, reached for slow work |
| the same process without erasure | 0.01 +- 0.01 | 0 |
| operations on three bits from gates on two bits | 1344 | 8 x 168 = 1344 |
| of these, the ones that write a AND b | 0 | 0 |
| with the Toffoli gate | 40320 | 8! = 40320 |
| last carry of a + b, three digits each | 64 of 64 right | 64 |
| visibility with the bits left over | 0 in 136 of 136 cases | 0 |
| visibility after the computation runs backwards | 1 in 136 of 136 cases | 1 |
| bits brought back only by 60 degrees of 180 | 0.500 | sin(60/2) = 0.500 |
| five gates minus the Toffoli gate | 0 | 0 |
| truth table of the pulse on three electrons, average right share | 0.9986 | 1 for a slow pulse |

Symbols: Q heat, k Boltzmann constant, T temperature, tau duration, V fringe visibility, delta the angle by which the leftover bit is brought back.
