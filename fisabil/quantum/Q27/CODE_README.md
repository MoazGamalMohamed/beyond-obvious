# Lecture 27: the threshold (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about four minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, pymatching and matplotlib (`pip install numpy pymatching matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/threshold.py | the surface code from its drawing alone. Parts: chains (every crossing chain counted), perfect (random flips, perfect readout), rounds (wrong readouts too), circuit (every gate, preparation, readout and waiting qubit fails), check (the pairs of PyMatching against all possible pairings), show (examples for the drawings) | the sides d, the lists of p, the number of tries, the rounds, the order of the gates |
| sim/measured.json | the measured numbers: Google Quantum AI, arXiv:2207.06431 and arXiv:2408.13687 | none, this is data |
| notes/figs.py | the data figures: the bounds and the rule as dashed lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

No formula of the lecture enters a simulated point: the program throws failures, joins the ends, and looks whether the state is still there.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| shortest chains on the board of seven | 296 | at most d 3^(n-1) = 5103 |
| crossing of the curves, perfect readout | p = 0.10 | proof: at least 1/36; larger boards in the literature: 0.103 |
| crossing, readout wrong with the same p | p = 0.03 | proof: at least 1/100; literature: 0.029 |
| crossing, every part of the circuit fails with p | p = 0.010 | no proof here |
| Lambda at p = 0.004, from d = 3, 5, 7 to d + 2 | 2.2, 2.3, 2.4 | rule p_th / p = 2.5 |
| single failures of the circuit, d = 3, 5, 9 | 2418, 13 230, 85 014, each at most two marks | needed for joining the ends in pairs |
| PyMatching against all pairings | 300 of 300 equal | equal |

Symbols: d side of the board and distance of the code, n qubits in a chain, p probability of a failure, p_L probability that the state is lost, eps_d error of the logical qubit in one round, p_th threshold, Lambda = eps_d / eps_(d+2) error suppression factor.
