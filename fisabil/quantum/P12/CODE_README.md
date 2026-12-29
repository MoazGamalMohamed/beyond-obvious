# Problem session 12: ten solved problems, tested by computer (code)

    python run_all.py out        about ten seconds on four cores: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy (2.0 or newer), matplotlib.

The programs do not use the laws of the solutions (2 theta^3, 4 x 3 q^2, 35 p^3, the normal distribution, k d^2 / n, the crossing of the two times, 4.5 + sqrt(m)/2, one half of P + C). These laws appear only in figs.py, as lines, and in the first column of the table. Problem 5 starts from the numbers printed in two papers, and problem 8 from two assumed times, as the solutions do.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. a rotation the board does not see | turn() | nine qubits, 512 amplitudes; all checks are measured after the rotation | the angles |
| 2. a readout that fails | readout() | ten million joint measurements with random readout errors | the error q, the number of readouts |
| 3. read the correction | cnot() | three measurements on three qubits, all four possible corrections | the three results |
| 4. distillation twice | distil() | all 32768 patterns of errors on fifteen states | the first error p |
| 5. which machine is better? | machines() | qubits x days and qubits x rounds from the numbers of two papers | qubits, time, length of a round |
| 6. an event on twenty copies | event() | errors at random, four million times for every number of copies | p, how often, how many copies are hit |
| 7. one code or twelve boards | codes() | builds the checks and counts the independent ones | l, m and the polynomials |
| 8. when does the root win? | race() | looks for the smallest problem the quantum machine wins | the two times of a step |
| 9. one wave | wave() | all 1.8 million solutions, the state with one wave, its score | p, n, r, the seed |
| 10. entangled or not? | boxes() | twelve qubits: superposition and mixture, measured in Z and in X | n |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. rotation of the protected state for 3 and 6 degrees | 0.0165, 0.132 | 0.0165, 0.132 |
| 2. joint result wrong: 1 readout, 3 readouts, 3 readouts with q = 0.03 | 0.04, 0.0012, 0.01 | 0.0389, 0.00118, 0.0105 |
| 3. fidelity with X and Z, and without | 1, 0 | 1, 0 |
| 4. error after one and two distillations; states used | 3.5e-5, 1.5e-12, 260 | 3.61e-5, 1.65e-12, 262 |
| 5. ratio in qubit-days (atoms are dearer), in qubit-rounds (atoms are cheaper) | 2.2, 450 | 2.22, 451 |
| 6. number of copies | 37 | 37 |
| 7. qubits of twelve boards, of the one code | 3444, 288 | 3444, 288 |
| 8. hours, years (square root); seconds, seconds (fourth root) | 2.5, 285, 2, 200 | 2.5, 285, 2.04, 201 |
| 9. mean score | 6.17 | 6.17 |
| 10. mean product of X: superposition, mixture; fidelity of the mixture | 1, 0, 0.5 | 1, -0.0074, 0.5 |

Where the two columns differ, the reason is known. Problem 2: 4q counts the case of two wrong checks twice, and 3q^2 leaves out the case of three wrong readouts. Problem 4: 35p^3 is the first term of a series; the program adds all patterns of errors. Problem 9 agrees because the solution also counts the small part that the square of the waves adds. Problem 10: the mean of 20000 random signs is not exactly zero; its spread is 0.007.

Problem 10 uses twelve qubits instead of 120, because 120 qubits have more amplitudes than any computer can hold; the results do not depend on the number. Problem 8 is an estimate: the 30 ms of one quantum step are an assumption, no machine that corrects its errors at this size exists yet.

The figure answers.pdf shows four of the tests: (a) problem 1, (b) problem 6, (c) problem 8, (d) problem 9. In (a) to (c) the lines are formulas and the points are the program.
