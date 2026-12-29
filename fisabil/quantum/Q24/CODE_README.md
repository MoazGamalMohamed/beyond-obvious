# Lecture 24: Repairing a state without knowing it, the three-qubit codes (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about three minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/code.py | three qubits and two helpers with all 32 amplitudes: spread the state, make errors (flips, rotations, phase flips), measure the helpers, repair, compare with the start | probabilities, angles, number of shots |
| sim/rounds.py | 3 to 9 qubits, round after round, with helpers that make errors too; a decoder that keeps the smallest number of errors for every set of flipped qubits; the nine-qubit chip of 2015 | p, number of rounds, errors of the chip |
| sim/measured.json | the measured numbers: J. Kelly et al., arXiv:1411.7403, and Google Quantum AI, arXiv:2102.06132 | none, this is data |
| notes/figs.py | the data figures: theorems as lines, programs and measurements as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

No formula of the lecture enters a simulated point.

## What you should see

| Check | Simulation | Theorem | Measured |
|---|---|---|---|
| bit flips, p = 0.1, state lost | 0.0276 | 3p^2 - 2p^3 = 0.028 | |
| phase flips, p = 0.1, code against X | 0.243 | (1 - (1 - 2p)^3)/2 = 0.244 | |
| one qubit turned by 20 degrees: syndrome 10 | 0.027 | sin^2(10 degrees) = 0.030 | |
| the same, state lost after the repair | below 1e-14 | 0 | |
| crossing of the curves n = 3, 5, 7, 9 | near p = 0.10 | 0.103 (Wang, Harrington, Preskill 2003) | |
| chip, eight rounds, five and nine qubits | 5.0 % and 1.4 % | | 7.26 % and 2.3 % |

The last row has no fitted number. The program is a little better than the chip because leakage, relaxation of the helpers and crosstalk are left out.

Symbols: p probability of an error on one qubit, p_L probability that the state is lost, theta angle of a rotation, q = sin^2(theta/2), n number of qubits that hold the state, T number of rounds, s1 and s2 results of the helpers.
