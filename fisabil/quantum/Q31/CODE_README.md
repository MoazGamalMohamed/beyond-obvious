# Lecture 31: how do we calculate with a protected state? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer) and matplotlib (`pip install numpy matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/surgery.py, rotate | the same rotation on all nine qubits of a board; what the squares leave of it | angles |
| sim/surgery.py, whole | H, S or T on every qubit: is the state still protected? | the gates |
| sim/surgery.py, merge | two boards of side 3 and a column between them, 21 qubits, all amplitudes: merge, then split | the two states, the seed |
| sim/surgery.py, rounds | readouts that lie, and the majority of R rounds | q, d, R |
| sim/surgery.py, cnot | the CNOT from two joint measurements and a helper | number of random states |
| sim/magic.py, gate | the T gate from one magic state and a joint measurement | number of random states |
| sim/magic.py, distil | fifteen states, one state: all 32768 error patterns | p |
| sim/magic.py, grow | the check of a magic state on seven qubits: every single error and every pair | the circuit |
| sim/bill.py | qubits and days of a machine for a 2048-bit number, from the inputs printed in the papers | IN, PAPERS |
| sim/measured.json | the measured numbers used in the film, each with its paper (see sim/pages.py) | none, this is data |
| notes/figs.py | the data figures: theory as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The programs multiply gates and project on measurements; they never use the formulas they are compared with.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| all qubits turned by 2 and by 10 degrees | 0.00488 and 0.620 degrees | 2 theta^3 = 0.00487 and 0.609 degrees |
| product of the four new squares | X1 X2, to 1e-14 | X1 X2 |
| error of the joint result, 1 and 3 rounds, q = 0.01 | 0.0387, 0.0012 | 0.0388, 0.0012 |
| CNOT from measurements, largest error | 4e-16 | 0 |
| patterns of three errors that pass the checks | 35 | 15 x 14 / 6 = 35 |
| error after distillation, p = 0.001 | 3.51e-8 | 35 p^3 = 3.5e-8 |
| magic state on seven qubits before and after the check | 1.17 p, 3.87 p^2 | first power, second power |
| qubits of the machine | 897864 | less than a million (arXiv:2505.15917) |

Symbols: theta rotation of every qubit, phi rotation of the protected state, d side of a board, q error of one readout, R rounds, p error of a state that goes in or of a gate, m results of measurements (+1 or -1).
