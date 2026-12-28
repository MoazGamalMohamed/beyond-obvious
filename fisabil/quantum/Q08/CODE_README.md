# Lecture 8: no copying, quantum teleportation (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, a few minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/copy.py | two blind searches from random numbers: the best copying machine (any unitary on the qubit, an empty qubit and a helper qubit), and the best measurement followed by a written answer | number of searches RUNS, random changes STEPS |
| sim/teleport.py | the Schrödinger equation of three electron spins in silicon: a Bell pair, the Bell measurement, and the state of the third electron for each outcome. No rotating frame. | frequencies F, interaction J, strength of the microwaves RABI, time steps STEPS |
| notes/figs.py | the data figures: formula as lines, simulation as points, published fidelities | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

copy.py does not know the no-cloning theorem or any limit: it keeps a random change when the fidelity did not fall. teleport.py is not told the corrections: it compares the Bloch vector of electron 3 with the one that was put in electron 1 and finds the rotation between them. The formulas of the notes are used in figs.py, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| best measurement, 400 searches | average fidelity 0.6667 | 2/3 |
| best copying machine, 400 searches | average fidelity 0.8333 | 5/6 (Bužek and Hillery 1996) |
| the same machine on 20000 new states | 0.8327 to 0.8342 | 5/6 for every state |
| probability of each of the four outcomes | 0.236 to 0.264 | 1/4, whatever the state |
| rotation of qubit 3 for the outcome 01, 10, 11, against 00 | 179.98, 179.84, 179.90 degrees about x, z, y | 180 degrees: X, Z, and X then Z |
| average fidelity after the correction, 200 new states | 0.9997 | 1 |
| length of the Bloch vector of qubit 3 before the message, averaged over the outcomes | at most 0.03 | 0 |
| average fidelity with a pair of the entanglement C | differs from the formula by at most 0.01 | (2 + C)/3 |

The outcome is written ab: a is the outcome of qubit 1, b of qubit 2. The correction is X^b and then Z^a.
The small differences come from the pulses themselves: the field also acts a little on the other electrons.
