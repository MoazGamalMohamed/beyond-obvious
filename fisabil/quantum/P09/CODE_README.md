# Problem session 9: ten solved problems, tested by computer (code)

    python run_all.py out        a few seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

The programs do not use the laws of the solutions (the binomial sum, the cosine of half the angle, 3p^2 times the number of cycles, the rule of counting different letters, the code distance, the numbers 13, 16 and 10). These laws appear only in figs.py, as lines, and in the first column of the table.

A code is given only by its list of stabilizers. The class Code finds the two code states by itself (what every stabilizer leaves unchanged), keeps all amplitudes, puts in the errors, measures the stabilizers on the state, takes the smallest error that explains the outcomes, repairs, and compares with the start.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. five instead of three | five() | every pattern of flips is tried on the state; the lost patterns are added with their probabilities | the lengths (3, 5), p |
| 2. copies? | copies() | 100 000 measurements of two qubits, drawn from the amplitudes | the amplitudes |
| 3. four helpers | rowof() | all 32 patterns of flips of five qubits: which give the outcomes of the problem, and how likely are they | p = 0.01 |
| 4. forty degrees | forty() | the middle qubit is turned, the helpers are measured, the state is repaired | the angle |
| 5. how often? | rounds() | flips at random times, a repair at the end of every cycle | 60 microseconds, the length of a cycle |
| 6. syndrome | count() | Y on qubit 8 of Shor's code: the eight stabilizers measured on 512 amplitudes | the error, the qubit |
| 7. two errors | pairs() | the four pairs of the problem, then all 324 | the pairs |
| 8. code of five | fivecode() | do the first two stabilizers commute (32 x 32 matrices); which single error gives 1110 | the list FIVE |
| 9. lost ions | lost() | the density matrix of the lost ions for four different stored states: is it always the same? | the lost places |
| 10. which code? | choose() | the codes of nine, seven and five: every pattern of one, two and three errors is tried | p = 0.002 |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. state lost with five qubits, p = 0.1 and 0.01 | 0.0086, 9.9e-6 | 0.00856, 9.85e-6 |
| 2. the two outcomes differ: code, copies | 0, 0.5 | 0, 0.497 |
| 3. ratio of the probabilities; share of wrong repairs | 99, 0.01 | 99, 0.01 |
| 4. outcomes 00 and 11; state lost | 0.883, 0.117, 0 | 0.883, 0.117, 0 |
| 5. lost in six microseconds: cycle of 1, of 3, no code | 0.005, 0.015, 0.09 | 0.0048, 0.0131, 0.0905 |
| 6. syndrome of Y on qubit 8 | 00001101 | 00001101 |
| 7. X1X4, X1X2, Z1X9, Z1Z4 repaired? | 1, 0, 1, 0 | 1, 0, 1, 0 (all pairs: 207 of 324) |
| 8. the error behind 1110 | Y on qubit 3 | Y on qubit 3 |
| 9. recovered after losing 1 2, 1 2 3, 1 2 4; triples of 84 | 1, 0, 1, 54 | 1, 0, 1, 54 |
| 10. lost in a million: nine, seven, five | 52, 65, 40 | 51.7, 64.9, 39.8 |

In problem 5 our solution adds small probabilities and drops their products, so it is a little too large; the difference grows with the length of the cycle. In problem 1 we rounded in the video to 9 in a thousand and 1 in a hundred thousand.

The figure answers.pdf shows four of the tests, the formula as a line and the program as points: (a) problem 1, (b) problem 4, (c) problem 5, (d) problem 10.
