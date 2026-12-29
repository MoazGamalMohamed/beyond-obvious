# Lecture 30: when is a quantum computer truly ahead? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib (`pip install numpy scipy matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/advantage.py, speckle | the probabilities of all strings of random circuits, one small pattern before and after a single error | size of the grid, cycles |
| sim/advantage.py, depth | how many cycles it takes until the probabilities look like speckle | sizes, cycles |
| sim/advantage.py, noise | fidelity, score and (1-e)^G with random errors after every two-qubit gate | e, cycles, number of runs |
| sim/advantage.py, shots | the spread of the score when only M strings are read | F, M |
| sim/advantage.py, cut | twelve qubits cut into two halves; all the paths, and a part of them | place of the cut, cycles, fraction f |
| sim/advantage.py, paths | one amplitude from all its paths, with almost no memory | cycles |
| sim/advantage.py, wall | seconds and bytes of the whole table with every new qubit (depends on your computer) | n |
| sim/measured.json | the measured numbers used in the film, each with its paper (see sim/pages.py) | none, this is data |
| notes/figs.py | the data figures: theory as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The program multiplies gates and never uses the formulas it is compared with.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| strings with x > 1, x > 4 (16 qubits) | 0.3685, 0.0180 | exp(-1) = 0.3679, exp(-4) = 0.0183 |
| mean of x^2, of x^3 | 1.996, 5.97 | 2, 6 |
| score after one error in the middle, over the score without it | 0.04 | 0 |
| 12 qubits, e = 0.01, G = 51 | fidelity 0.608, score 0.621 | (1 - e)^G = 0.599 |
| spread of the score, F = 0.05, M = 10000 | 0.0113 | sqrt((1 + 2F - F^2) / M) = 0.0105 |
| a quarter of 512 paths | fidelity 0.251 | 0.25 |
| all 512 paths against the whole table | difference 6e-17 | 0 |

Symbols: n qubits, N = 2^n strings, p probability of a string, x = N p, d cycles, G two-qubit gates, e error of a two-qubit gate, F score, M strings read, K cut gates, f fraction of the paths.
