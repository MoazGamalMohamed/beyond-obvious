# Lecture 13: one question is enough (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/liquid.py | the equation of motion of the density matrix of two nuclei in chloroform, with the pulses of the experiment; the line of hydrogen | J, the times T2A and T2B, the length of a pulse QUARTER, the lists of pulses F |
| sim/looks.py | the algorithm with random functions of 1 to 10 bits; an ordinary computer that looks at one value after another; functions without the promise | the number of bits n, the number of functions, the number of trials |
| sim/leftover.py | functions computed by random reversible circuits, with and without garbage bits | the bits n, the helper qubits m, the gates |
| notes/figs.py | the data figures: theorems as lines, programs as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The programs follow all amplitudes gate by gate, or solve the equation of motion. The formulas for the average of the signs, for the looks and for the garbage bits are used in figs.py only, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| P(0...0) for balanced functions, n = 1 to 10 | below 1e-30 | 0 |
| P(0...0) for constant functions | 1 up to 1e-14 | 1 |
| average number of looks, balanced function of 10 bits | 2.96 (statistical error 0.03) | 3 - 4/(N+2) = 2.996 |
| wrong after 11 equal values, 10 bits | 9.1e-4 | 9.2e-4 |
| a quarter of the values are 1 | 0.25 | (1 - 2w/N)^2 = 0.25 |
| 80 circuits with garbage bits | equal to 1e-14 | sum over the garbage of (average sign)^2 |
| the same circuits after running backwards | 1 and 0 | 1 and 0 |
| the liquid, probability of the right final state | 0.996 to 0.999 | 1 for pulses of zero length and no loss of coherence |
| place of the hydrogen line | 107 Hz (steps of 1 Hz) | J/2 = 107.5 Hz |

Symbols: f function, x input, n bits, N = 2^n, w inputs with the value 1, k looks, z reading, g garbage, J coupling, r_z Bloch vector of hydrogen, nu frequency.
