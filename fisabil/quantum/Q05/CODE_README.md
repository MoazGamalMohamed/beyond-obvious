# Lecture 5: two qubits and four amplitudes (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about three minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/pair.py | Schrödinger equation of two particles in the plane (x1, x2), each with its own beam splitter (a thin barrier) and its own phase plate: the last step of the Geneva experiment | size L and number of points N of each coordinate, wave number K0, width S and starting distance D of the packets, time step DT, duration T, list of phases (jobs, near the end) |
| sim/tables.py | random states of two qubits: the three measurements of one qubit alone, the search for the closest product state, the distribution of the concurrence C | number of states M, number of measured states n |
| sim/grow.py | memory and time of a simulation of n qubits on your computer, entangled or not | largest n (second argument of the command) |
| sim/geneva.py | the Geneva experiment of 1998 pair by pair, with the numbers of the paper | DELAY of the long path, time error JITTER, WINDOW, counts per second SINGLE, time per point TIME, visibilities RAW and NET |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

pair.py is not told the table of four amplitudes, the product rule, the matrix of a beam splitter or the law (1 + cos(phi1 + phi2))/2. It knows the Schrödinger equation of two particles that do not act on one another, the starting wave, and two phase plates. tables.py does what a laboratory does: it turns one qubit, takes the chance of 0 minus the chance of 1, and never uses the determinant for that. The formulas of the notes appear at the end of the programs, for the comparison. geneva.py does use the rule of the amplitudes: it tests the numbers of the experiment, not the rule.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| pairs with equal results for phi1 + phi2 = 0, 60, 90, 120, 180 degrees | 1.000, 0.750, 0.500, 0.250, 0.000 | [1 + cos(phi1 + phi2)]/2, largest distance 6 x 10^-4 for 39 pairs of phases |
| result 0 of each particle alone | 0.5 for all phases | 1/2 |
| two particles with nothing in common | P(00) P(11) - P(01) P(10) = 0 up to 10^-15, and each particle alone interferes | product of two states |
| length r of the Bloch vector of one qubit, 2000 random states | r^2 + C^2 = 1 up to 2 x 10^-15, equal lengths for both qubits | r^2 + C^2 = 1 |
| overlap squared with the closest product state, 300 states | difference below 2 x 10^-15 | [1 + sqrt(1 - C^2)]/2 |
| mean of C for one million random states | 0.5889 | 3 pi/16 = 0.5890 |
| histogram of C, 40 columns | chi^2 = 33 | 3 C sqrt(1 - C^2), 40 +- 9 expected |
| one more qubit | memory x 2, time of one gate x 2 (2.0 to 2.2, it depends on the computer) | 2^n amplitudes of 16 bytes |
| shares of the arrival differences -1.2, 0, +1.2 ns | 0.251, 0.500, 0.249 | 1/4, 1/2, 1/4 |
| visibility of the pairs with the accidental coincidences | 0.857 | measured in Geneva: 0.853 +- 0.009 |

C = 2 |a00 a11 - a01 a10| is the concurrence, a00, a01, a10, a11 are the four amplitudes.
