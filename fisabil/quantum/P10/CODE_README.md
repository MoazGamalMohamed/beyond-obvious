# Problem session 10: ten solved problems, tested by computer (code)

    python run_all.py out        about ten seconds on four cores: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib, pymatching (free, github.com/oscarhiggott/PyMatching).

The programs do not use the laws of the solutions (18p^2, the counting of chains, r = 2 sqrt(p(1-p)), Lambda = p_th/p). These laws appear only in figs.py, as lines, and in the first column of the table. Two problems start from measured numbers, as the solutions do: problems 9 and 10 use the error of one round and Lambda of the Willow chip.

The board of nine is given only by its drawing: which qubits touch which square. The program finds the two code states from the squares, keeps all 512 amplitudes, puts in the errors, measures the squares on the state, takes the smallest repair, and compares with the start.

## Where the physics is, and what to change

All tests are functions of sim/check.py. sim/threshold.py holds the circuit of lecture 27.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. two errors | twoflips() | the pairs X5X6 and X5X8, then all 36 pairs | the pairs |
| 2. two chains | paths() | compares the two final states; tries all 84 groups of three qubits | the chains |
| 3. nine or one | nine() | every one of the 512 patterns of flips, added with its probability | p |
| 4. order of the gates | helper() | ten qubits, 1024 amplitudes: Z on the helper after the second gate | the order, the gate |
| 5. two explanations | twostories() | all histories of flips and wrong readouts in six rounds, with their probabilities | p, q |
| 6. repetition code | row() | random flips of a row, the majority decides | the length, p |
| 7. better gates | lam() | the whole circuit: every gate, preparation, readout and waiting qubit may fail | the two gate errors |
| 8. late decoder | queue() | every round is followed from its arrival to its result | 1.1 and 1.3 microseconds |
| 9. once an hour | bursts() | rare events at random times; the side at which a bigger board stops helping | once an hour, eps_7, Lambda |
| 10. a whole day | oneday() | the error of one round is repeated for a day; the side grows until the loss is below one percent | the time, the loss we accept |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. X5X6, X5X8 repaired? | 1, 0 | 1, 0 (18 of the 36 pairs are repaired) |
| 2. same change; number of chains of three qubits | 1, 8 | 1, 8 |
| 3. state lost at p = 0.01; break-even point | 0.0018, 0.056 | 0.00173, 0.0753 |
| 4. orders 4 5 7 8 and 4 7 5 8 repaired? | 0, 1 | 0, 1 |
| 5. first explanation right: q = p, q = 4p | 0.5, 0.8 | 0.499, 0.777 |
| 6. lost with d = 11, p = 0.1; lost at p = 0.5, d = 51 | less than 0.0036, 0.5 | 0.00029, 0.499 |
| 7. Lambda at p = 0.00625 and 0.0025 | 1.6, 4 | 1.48, 3.66 |
| 8. delay after one second: one program, two programs | 0.18 s, 1.3 us | 0.182 s, 1.3 us |
| 9. smallest error of a round; side | 3.1e-10, 49 | 3.05e-10, 49 |
| 10. transmons today; with half the error | 9521, 2449 | 9521, 2449 |

Where the two columns differ, the reason is known. Problem 3: 18p^2 leaves out the factor (1-p)^7 and all patterns with more than two flips, so it is good at small p and too large near the break-even point. Problem 5: the histories with three or more errors are left out of our solution. Problem 6: our number is an upper bound, not the value. Problem 7: Lambda = p_th/p is a rule for small p; close to the threshold the real gain is a little smaller. Problem 10 is an extrapolation: it assumes that Lambda stays the same up to a side of 69.

The figure answers.pdf shows four of the tests, the formula as a line and the program as points: (a) problem 3, (b) problem 6, (c) problem 7, (d) problems 9 and 10.
