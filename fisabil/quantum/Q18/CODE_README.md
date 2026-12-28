# Lecture 18: What does it take to open a real lock? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about four minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/mult.py | the multiplication gate on 2n+3 qubits from turns, H, X, CNOT and Toffoli; order finding with random errors after the gates | the numbers and bases of the test, the error probabilities, the number of runs |
| sim/garbage.py | the bits that stay behind for every x, and the probabilities of the outcomes with and without them | the list of (a, N, t) |
| sim/cost.py | qubits and Toffoli gates against the size n; the chance that no gate fails; the parts of the published machine | the bits n, the error p, the gates G |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the turns, the circuits and the written lecture | |

sim/mult.py knows only gates: the remainder a y mod N is used after the run, to compare. Borrowed numbers, each cited in the notes: 2.5 n Toffoli gates for one addition with the remainder (Gidney, arXiv:2505.15917), the parts of the machine (same paper), the older and newer estimates.

## What you should see

| Check | Simulation | Theorem |
|---|---|---|
| wrong amplitude after the multiplication gate, N = 15, 21, 35, every y | below 3e-14 | 0 |
| gates in one multiplication, n = 4, 5, 6 | 548, 935, 1470 | 4n^3 + 14n^2 + 17n |
| N = 21, 9 counting qubits, with uncomputation: largest difference of P(m) | 5e-15 | 0 |
| the same with leftover bits: P(m) for every m | 1/512 | 2^-t |
| no error in 1000 gates, p = 0.001 | 0.368 | 0.368 |
| N = 15, outcomes on the peaks for p = 0, 0.001, 0.003, 0.01 | 1.00, 0.85, 0.66, 0.51 | above (1-p)^G; random numbers give 0.50 |

Symbols: N number to factor, n its bits, a base, y number in the first register, b number in the adding register, c known number that is added, q control qubit, t counting qubits, m outcome, p error probability of a gate, G number of gates.
