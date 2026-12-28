# Lecture 23: How often a quantum gate fails, and how we measure it (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, a few minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/one.py | one qubit, gate by gate: the same gate again and again, random gates from the 24 Clifford gates, five kinds of error, three detectors; the error from its definition with 200 000 states | angles, T1, T2, errors of the detector, lengths of the sequences |
| sim/two.py | two qubits: all 11 520 Clifford gates built from quarter turns and controlled Z, noise on every pulse; sequences without and with a controlled Z between the random gates | T1, T2, times of the gates, extra phase |
| sim/replay.py | the trapped-ion experiment: the two numbers from its counts, then 600 invented experiments shot by shot | gate error, reading error, number of runs |
| sim/measured.json | the counts and points of the two experiments: M. C. Smith et al., arXiv:2412.04421, and R. Barends et al., arXiv:1402.4848 | none, this is data |
| notes/figs.py | the data figures: theorems as lines, programs and measurements as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

No decay formula enters a simulated point: states are followed gate by gate, results are drawn at random. The formula P(m) = A f^m + C0 is only fitted to the points afterwards, as in a laboratory.

## What you should see

| Check | Simulation | Theorem or definition | Measured |
|---|---|---|---|
| one qubit, five kinds of error: r from random gates | 0.0018 to 0.0050 | the same within 1 % | |
| the same error with three detectors | 0.0048 to 0.0049 | 0.0049 | |
| controlled Z, random errors only | 0.0035 | 0.0036 | |
| controlled Z with a systematic phase of 0.07 radian | 0.0053 | 0.0043 | |
| trapped ion, gate error | (1.5 +- 0.4) x 10^-7 | | (1.5 +- 0.4) x 10^-7 |

The fourth row is a real limit of the method: a systematic error adds up with the errors of the random gates around it.

Symbols: r gate error, F = 1 - r fidelity, m number of gates, P probability of the expected result, f ratio by which the Bloch vector gets shorter per gate, A and C0 constants of preparation and reading, a reading error, theta angle of one gate error, T1 relaxation time, T2 coherence time.
