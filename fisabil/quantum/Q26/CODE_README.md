# Lecture 26: the surface code (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about five minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, networkx and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/surface.py | the surface code from its drawing alone (qubits on the corners of a chessboard): checks, state of nine qubits with all 512 amplitudes, random flips, wrong readouts, the circuit with its helpers | the sides d, the probabilities p and q, the rounds R, the gate orders GOOD and SWAP |
| sim/measured.json | the measured numbers: S. Krinner et al., arXiv:2112.03708 | none, this is data |
| notes/figs.py | the data figures: the theorem as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

No formula of the lecture enters a simulated point.

## What you should see

| Check | Simulation | Theorem |
|---|---|---|
| independent checks, d = 3, 5, 7, 9 | 8, 24, 48, 80 | d^2 - 1 |
| smallest unseen pattern that changes the state | 3, 5, 7, 9 | d |
| nine qubits, 27 single errors | all repaired | all repaired |
| state lost for small p | 18 p^2, 292 p^3, 4606 p^4 (every pattern tried) | power (d+1)/2; at most 24, 520, 10360 |
| state lost at p = 0.01, 0.02 on d = 3 | 0.00163, 0.0065 (80 000 tries) | 0.0018, 0.0072 (first term) |
| ten rounds, p = q = 0.01: each round alone / all rounds compared | 5.0, 9.9, 18.4 % / 3.4, 1.0, 0.16 % | |
| single faults in the circuit of nine qubits | 1257, none dangerous; 12 clashes with the other order | 0 for a fault-tolerant order |

Symbols: d side of the board and distance of the code, p probability that a qubit flips, q probability that a readout is wrong, p_L probability that the state is lost.
