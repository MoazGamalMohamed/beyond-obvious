# Lecture 22: How long a qubit keeps its state (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, a few minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/decay.py | Schrodinger's equation of a qubit coupled to 2000 modes, or to 4; 20 000 qubits, each watched by a detector | coupling g, number and range of the modes, T1 |
| sim/echo.py | phase of a qubit whose frequency is shifted by 120 defects flipping at random, with N half turns | size of the noise, sensitivity, rates of the defects |
| sim/errors.py | 40 000 Bell pairs, one qubit of each pair decays and loses its phase; Bell measurement | T1, T2 |
| sim/paper2011.json | the measured points, read from the figures of Bylander et al., Nature Physics 7, 565 (2011), arXiv:1101.4707 | none, this is data |
| notes/figs.py | the data figures: theorems as lines, programs and measurements as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The closed formulas (exponential decay, golden rule, filter integral, error probabilities) never enter a point of the simulation; they are computed separately and drawn beside the points.

## What you should see

| Check | Simulation | Theorem | Measured 2011 |
|---|---|---|---|
| T1 with g = 2.91 kHz and 250 modes per MHz | 11.99 us | 12.0 us | |
| after 12 us: P_1, coherence | 0.371, 0.604 | 0.368, 0.607 | |
| time to 1/e without half turns | 0.28 us | 0.28 us | 0.27 us |
| with N = 1, 10, 48, 250 | 1.22, 3.3, 6.6, 12.9 us | 1.23, 3.4, 6.7, 12.5 us | 1.42, 3.2, 6.4, 12.5 us |
| probabilities of I, X, Y, Z errors | largest difference 0.003 | | |

No number in the comparison with the experiment is fitted: T1, the size of the noise and the sensitivity to flux are taken from the paper.

Symbols: T1 relaxation time, T2 coherence time, g coupling to one mode, D modes per unit of frequency, delta error of the frequency, sigma its standard deviation, phi error of the phase, N number of half turns, S(f) strength of the noise at the frequency f, p_I, p_X, p_Y, p_Z error probabilities.
