# Problem session 8: ten solved problems, tested by computer (code)

    python run_all.py out        about half a minute: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

The programs do not use the laws of the solutions (the approximate levels of the transmon, the Boltzmann factor, the time 1/(2G) and its sine, the exponential law and its standard deviation, the sum of the rates, r = t/3T2 + t/6T1, the ratio 5/8, the sum of the extra angles, the sum of the shares). These laws appear only in figs.py, as lines, and in the first column of the table.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. design | design() | all levels of the junction and the capacitor, 41 charge states; the change of the frequency with an outside charge | EC, EJ |
| 2. cooling | cold() | a qubit takes quanta from a warm field (Planck) and gives them back; the time in each level is counted | f, the temperatures |
| 3. controlled Z | gate() | two transmons with four levels each, Schrödinger's equation; the best frequency is searched, then the gate is stopped too late | the frequencies, the coupling g |
| 4. relaxation | life() | 4000 experiments with 1000 qubits, each qubit falls at random in small steps | T1, the time of the measurement |
| 5. Ramsey | ramsey() | two pulses with a waiting time between them; the frequency is found by a fit | the distance of 30 kHz, the shift of 0.5 MHz |
| 6. rates | repair() | 40 000 qubits that fall at random and whose phase takes random steps | T1, Tp (pure dephasing) |
| 7. time only | timeonly() | half a turn during relaxation: Lindblad equation, mean over 4000 random states | T1, T2, the lengths |
| 8. two detectors | bench() | random sequences of the 24 Clifford gates, up to 2000 long, read by two detectors | the gate error, the errors 0.02 and 0.10 of the detectors |
| 9. extra angle | angle() | fifty pulses; the strength of the pulse is found by trying; the mean error over random states | 3 of 100, 50 pulses |
| 10. repair list | budget() | ten million gates with three causes drawn at random | the shares 0.55, 0.24, 0.21 and the error 56e-4 of Barends et al., Nature 508, 500 (2014) |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. f01, second step minus first (GHz) | 6, -0.22 | 5.99, -0.241 |
| 2. P1/P0 at 4 K and at 20 mK; P1 at 63 mK | 0.93, 5.6e-7, 0.01 | 0.930, 5.59e-7, 0.010 |
| 3. frequency (GHz), time (ns), leakage after 1 ns too much | 5.32, 25, 0.0157 | 5.321, 25.03, 0.0158 |
| 4. T1 (microseconds), standard deviation, ones after 40 microseconds | 40, 13, 370 | 40.2, 13.0, 369.7 |
| 5. cycles per microsecond, from above and from below | 0.53, 0.47 | 0.53, 0.47 |
| 6. T2 (microseconds): now, T1 doubled, no noise | 20, 22.9, 80 | 19.8, 22.9, 79.8 |
| 7. gate error caused by time | 4.2e-4 | 4.16e-4 |
| 8. gate error; the worse detector after 300 gates | 7.8e-4, 0.75 | 7.83e-4, 0.749 |
| 9. extra angle (degrees), error, ones after 450 pulses | 0.4, 8.1e-6, 1 | 0.399, 8.08e-6, 1.000 |
| 10. errors in 10 000 gates: lifetimes doubled, only time left; needed factor | 40.6, 30.8, 3.1 | 40.2, 30.9, 3.09 |

In problem 1 the simple formulas are the first terms of a series in the square root of EC/EJ; all levels together give 0.24 instead of 0.22 GHz for the difference of the two steps. The other small differences are the scatter of the random programs. In problem 3 the first qubit is moved at once; on a real chip the pulse has a shape, and the best stopping time is found by measuring.

The figure answers.pdf shows six of the tests, the formula as a line and the program as points: (a) problem 2, (b) problem 3, (c) problem 6, (d) problem 7, (e) problem 8, (f) problem 10.
