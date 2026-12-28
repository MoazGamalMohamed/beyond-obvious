# Lecture 19: How do we search without a pattern? Grover's search (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/grover.py | Grover's search on all 2^n amplitudes, gate after gate; the classical search with random numbers; the search with random errors | n, the marked numbers, the steps, the error probabilities, the number of runs |
| sim/limit.py | free search for the best start and the best measurement with one use; the distance of the two runs with Grover's steps and with random gates | N, k, the number of random starts |
| sim/cost.py | years for a key search, machines that share the work | key bits, time of one use, wanted years |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the amplitudes, the circuit, the plane of the two axes, and the written lecture | |

The closed formula sin^2((2k+1) theta) is not used in sim/grover.py or sim/limit.py; it is only drawn beside the points. Borrowed numbers, each cited in the notes: the measured probabilities of Figgatt et al. (2017).

## What you should see

| Check | Simulation | Theorem |
|---|---|---|
| N = 8, one key, after 0, 1, 2, 3, 4 steps | 0.125, 0.781, 0.945, 0.330, 0.012 | the same |
| N = 8, two keys, one step | 1.000 | 1 |
| N = 1024: largest difference of P_k from the theorem | 1e-13 | 0 |
| N = 1024: best number of steps | 25 | 24.6, rounded 25 |
| one use, best start and measurement found by a free search, N = 4, 8, 16 | 1.0000, 0.78125, 0.47266 | sin^2(3 theta) |
| sum of squared distances after 4 uses, N = 64 | Grover 59.1, random gates 15.3 | below 4k^2 = 64 |
| N = 64, 6 steps, error p = 0, 0.01, 0.03 | 0.997, 0.77, 0.45 | |
| key of 128 bits, one use in a microsecond | 4.6e5 years, 2.1e9 machines for ten years | pi^2 N tau^2 / (16 T^2) |

Symbols: N drawers, n qubits, M keys, x wanted drawer, m mean of the amplitudes, k steps, theta angle of the start, P_k probability of success, p error probability on one qubit in one step, S machines.
