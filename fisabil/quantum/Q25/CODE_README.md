# Lecture 25: Shor's nine-qubit code and the stabilizers (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about three minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/codes.py | the codes of nine (Shor), seven (Steane) and five qubits, with all their amplitudes. A code is only its list of checks: the program finds the two code states by itself, makes the errors, measures every check on the state, repairs, and compares with the start | the list CODES, the probabilities P, the errors |
| sim/measured.json | the measured numbers: L. Egan et al., arXiv:2009.11482 | none, this is data |
| notes/figs.py | the data figures: theorems as lines, programs and measurements as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

No formula of the lecture enters a simulated point.

## What you should see

| Check | Simulation | Theorem |
|---|---|---|
| one qubit of the nine: any rotation, a relaxation, or a lost qubit replaced by a random one: state lost | below 1e-14 | 0 |
| different lists of results for the 27 single errors | 21, and "nothing" makes 22 | 9 + 9 + 3 + 1 |
| pairs of errors that are repaired, codes of nine, seven, five | 207 of 324, 42 of 189, 0 of 90 | |
| state lost for small p, codes of nine, seven, five | 13 p^2, 16.3 p^2, 10 p^2 | from the pairs that are not repaired |
| state lost at p = 0.01, code of nine | 0.0017 | 13 p^2 = 0.0013 (10 000 to 20 000 shots) |

Symbols: p probability of an error on one qubit (X, Y or Z, each p/3), p_L probability that the state is lost, g probability that a qubit in 1 falls to 0, d distance of the code.
