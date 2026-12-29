# Problem session 11: ten solved problems, tested by computer (code)

    python run_all.py out        about twenty seconds on four cores: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

The programs do not use the laws of the solutions (1/m and 1/m^2, exp(-eG), S/sqrt(M), F = exp(-6.5), the staircase 1/4 + 1/3 + 1/2 + 1). These laws appear only in figs.py, as lines, and in the first column of the table. Problems 6, 7, 8 and 9 start from given numbers, as the solutions do: the sum 36 hartree, the two measured points, the errors of the parts of the 2019 circuit, and the time of one step.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. three gates | pair() | multiplies the three matrices, with and without the last one | the angle a = Jt |
| 2. number of steps | steps() | eight spins, 256 amplitudes: exact motion against m steps of gates | N, the wanted error |
| 3. sign of a hop | hop() | exchanges electrons one by one; and the Pauli matrices on 64 amplitudes | the occupied places |
| 4. width and length | budget() | a million runs, every gate fails at random | the error e, the qubits |
| 5. valley | valley() | energy on a fine grid of angles; part of the upper level | the Hamiltonian H |
| 6. measurements | shots() | a thousand terms, results +1 and -1, added up to one energy | the sum, M |
| 7. zero noise | zero() | two points with random errors, a million times | the points, their error |
| 8. score of 2019 | score() | every part fails at random; strings of a mixture are read and scored | the errors, the numbers of gates |
| 9. race | race() | Grover steps counted on lists up to 65536 places; an ordinary search | the speeds |
| 10. score above one | spoof() | a random circuit on 16 qubits, an ideal machine, and the best of k strings | n, m, cycles, k |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. phase of 11 and of 01, divided by Jt | 1, -1 | 1, -1 |
| 2. steps: simple, symmetric | 20480, 123 | 20814, 123 |
| 3. sign with two and with three electrons passed | 1, -1 | 1, -1 |
| 4. layers with 100 and with 200 qubits | 92, 46 | 92, 46 |
| 5. lowest energy; wrong part at 90 degrees | -1.41, 0.146 | -1.41, 0.146 |
| 6. error after 1.5 days and after 150 days | 0.001, 0.0001 | 0.00101, 0.0000993 |
| 7. value at zero noise; its error | 0.79, 0.05 | 0.789, 0.0497 |
| 8. score; score divided by its spread | 0.0015, 5 | 0.00149, 5.3 |
| 9. years, hours, minutes | 18, 23, 10 | 18.1, 23.4, 9.53 |
| 10. score of the best of four; share of weak strings | 1.08, 0.024 | 1.08, 0.0227 |

Where the two columns differ, the reason is known. Problem 2: our number continues the rule 1/m from m = 64 with a rounded error of 0.032; the true value there is 0.0324. Problem 8: the ratio has its own random error, because the spread is estimated from 400 repetitions. Problem 9 is an estimate: a step of 0.1 ms on a machine that corrects its errors is an assumption, no such machine exists yet. Problem 10: 65536 strings of one circuit follow the exponential distribution closely, not exactly; the ideal machine gets 0.98 instead of 1 for the same reason.

The figure answers.pdf shows four of the tests, the formula as a line and the program as points: (a) problem 2, (b) problem 6, (c) problem 7, (d) problem 10; the grey band in (d) marks the weak strings, x < 1/2, and the stars mark our solutions.
