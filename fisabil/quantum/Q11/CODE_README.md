# Lecture 11: a few gates are enough (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/words.py | every rotation that H, S and T make, listed by the number of T gates, and the distance from 400 random rotations to the nearest one | the gates H, S, T; the number of T gates in levels() |
| sim/angle.py | the angle of "an eighth of a turn about z, then about x"; its repetitions on the circle; doubling the angle in whole numbers | the two turns |
| sim/kitaev.py | the commutator of two small rotations, its errors, and the Solovay-Kitaev construction level after level | the angles d, the length of the first list, the levels |
| sim/anyop.py | random operations taken apart into rotations of one qubit and CNOT; the smallest number of CNOT for two qubits; how errors of gates add up | numbers of qubits and of random operations |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

No program contains the count 24 (3 x 2^t - 2), the law of three T gates per halving of the error, or the angle of the commutator: they come out. The formulas are used in figs.py only, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| rotations with at most 11 gates T | 147408 | 24 (3 x 2^11 - 2) = 147408 |
| states reached from the state 0 with at most 8 gates T | 3066 | 12 x 2^8 - 6 = 3066 |
| T gates that halve the average error (t from 6 to 21) | 3.0 | 3 |
| angle of the rotation that never returns | 62.799 degrees | 2 arccos(cos^2(pi/8)) = 62.799 |
| commutator of two rotations by 0.1 rad | 0.00999 rad | 0.00999 (about d^2 = 0.01) |
| its error, if each rotation is wrong by 0.01 rad | 0.0011 rad | of the order d^3 = 0.001 |
| error after four levels, T gates | 1.0e-4, 4031 | five times the gates at each level; smallest possible number 38 |
| rotations between two states for 1, 2, 3 qubits | 1, 6, 28 | N (N - 1) / 2 with N = 2^n |
| product of the 1192 gates minus the operation on 3 qubits | 3e-15 | 0 |
| distance left with 0, 1, 2, 3 CNOT on two qubits | above 1, about 1, above 0.1, below 1e-11 | zero from 3 on |

Symbols: t number of T gates, N(t) number of rotations, epsilon error (angle of the rotation that is left, in radians), d angle of the two rotations of the commutator, Theta angle of the commutator, M number of gates.
