# Lecture 4: the moment of measurement (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about ten minutes on four cores
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib, pillow. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/square.py | the probability is supposed to be the length of the amplitude to the power p; a search for a beam splitter that keeps the sum of the two probabilities equal to 1 for every state | powers POWERS, number of random starts STARTS, number of states in states() |
| sim/zeno.py | Schrödinger equation of an ion that a radio field turns from 0 to 1, together with the photons that come by; a photon turns back when the ion is in 0 and passes when it is in 1 | time T of the full turn, wave number K0 and width S0 of the photon, height V and length D of the barrier, numbers of photons NS |
| sim/packets.py | Schrödinger equation of a silver atom in the magnet of Stern and Gerlach; in the second run the force is reversed | width S0, strength and duration of the force F1, TAU1 (once) and F2, TAU2 (reversed), probability UP2 of up at the start |
| sim/pulses.py | the numbers of Boulder for laser pulses that last 2.4 ms and slowly move ions from 1 to 0 | T, length of a pulse TP, time PUMP of the optical pumping, strength of the drive |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

square.py is not told that the matrix has to be unitary, nor that p = 2 is special. zeno.py contains no measurement, no projection and no law of the lecture: ion and light are solved together, a photon that has left is summed over all its places, and the square of the amplitude is used once, at the end, to read the probability. packets.py reads x, y and z of the spin from the wave. The formulas of the notes appear at the end of the programs, for the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| smallest error of a beam splitter for the power p = 1, 1.95, 2, 2.05, 4 | 0.34, 0.018, below 10^-12, 0.018, 0.61 | 0 only for p = 2 |
| the matrix found for p = 2 | unitary up to 6 x 10^-13 | unitary |
| P(1) after N = 1, 2, 4, 8, 16, 32, 64 photons | 1.0000, 0.5003, 0.3751, 0.2347, 0.1335, 0.0717, 0.0374 | [1 - cos(pi/N)^N]/2, largest distance 3.4 x 10^-4 |
| the same with light that turns back for both states of the ion | 1 for every N | 1 |
| jumps of a single ion during 420 photons, 16 photons for each full turn | 4 | 420 sin^2(pi/32) = 4.0 on average |
| horizontal part of the Bloch vector while the two packets fly apart | 0.96, 0.50 (t = 2), 0.06 (t = 3), 0 | 0.96 exp[-d^2/(8 s^2) - s^2 k^2/2], equal within 10^-4 |
| the same when the force is reversed | back to 0.96 | 0.96 |
| numbers of Boulder with pulses that take time (N = 4, 16, 64) | 0.352, 0.096, 0.006 | calculation of the authors: 0.351, 0.095, 0.006; laboratory: 0.335, 0.103, -0.006 (uncertainty 0.02) |

In the formula of the packets s is the width at the start, k the difference of the two wave numbers, and d the distance of the two packets after the free flight has been taken away.
