# Problem session 7: ten solved problems, tested by computer (code)

    python run_all.py out        a few seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

The programs do not use the laws of the solutions (the sum of eighths, the law sin^2((2k+1) theta), the mean over the random numbers of steps, the bound 2k/sqrt(N), the doubling of the differences in the maze, the angle of 18 degrees). These laws appear only in figs.py, as lines and open bars, and in the first column of the table.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. open, then guess | guess() | 400 000 random games with eight drawers | 8 drawers |
| 2. sixteen drawers | sixteen() | all amplitudes, gate after gate: Hadamard on every qubit, sign changes | 16, the number of steps |
| 3. many keys | share() | one step for 1 to 31 keys in 32 drawers; then 32 empty drawers more | 32 |
| 4. unknown number of keys | unknown() | 40 000 games: a random number of steps, a measurement, a new start after every failure | 1024, the range 0 to 31, the numbers of keys |
| 5. the promise | promise() | the wanted amplitude and the amplitude of all the others are followed for 10 000 uses of the box; small lists with all amplitudes | 10^12, 10^4 |
| 6. counting | counting() | phase estimation with 4 and 7 counting qubits; the steps act on all 256 amplitudes | 256, 16 keys, the counting qubits |
| 7. the poll | poll() | 20 000 random polls of each size; for the counting circuit 40 lists with about half of 1024 drawers, and the error that 8 of 10 runs keep | the sizes, T |
| 8. the fourth step | walks() | the walk with all amplitudes; the coin by counting all 16 paths | the start, the number of steps |
| 9. the maze | maze() | the probabilities of the columns as linear equations; the quantum particle on the line of the columns | the heights |
| 10. always | sure() | 16 amplitudes; the turn of the new qubit is found by trying 4001 values | 8 drawers, 2 steps |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. three, five, six drawers, then a guess | 0.5, 0.75, 0.875 | 0.501, 0.750, 0.875 |
| 2. amplitude in units of 1/4, success, best number of steps | 2.75, 0.473, 3 | 2.75, 0.473, 3 |
| 3. a quarter, a half, three quarters; the last with empty drawers | 1, 0.5, 0, 0.844 | 1, 0.5, 0, 0.844 |
| 4. success of one attempt, mean number of steps | 0.595 and 26.05 | 0.594 and 26.06 |
| 5. success of the company, uses for (almost) certain success | 4e-4 and 7.85e5 | 4e-4 and 7.35e5 (for 99 %) |
| 6. nearest estimates for T = 16, and for T = 128 | 9.7, 37.5, 15.1 | 9.7, 37.5, 15.1 |
| 7. error of a poll with 1000 and with 250 000 persons | 0.0158, 0.0010 | 0.0158, 0.0010 |
| 8. places -4, -2, 0, 2, 4 | 1, 2, 2, 10, 1 sixteenths | the same |
| 9. heights 3 and 30 | 1/15, 1/(2^31 - 1) | 0.0667, 4.66e-10 |
| 10. probability of one in the new qubit, success | 0.764, 1 | 0.764, 1 |

The figure answers.pdf shows six of the tests, the formula as a line or an open bar and the program as points: (a) problem 3, (b) problem 4, (c) problem 6, (d) problem 7, (e) problem 9, (f) problem 10 (circles: two steps, squares: one step, which can not reach 1). In (d) the line pi/T is a bound: the points of the counting circuit have to lie below it.
