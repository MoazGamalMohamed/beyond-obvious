# Problem session 3: ten solved problems, tested by computer (code)

    python run_all.py out        under one minute: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

No program here knows the formula that it tests. The laws used in the video (the average fidelity (1 + V)/2, the sum 100/6 + 100/5 + ... + 100, the error rate of the merged lists, the share 1 - 2h(Q), the swap test, the power of 0.979) do not appear in the programs; they appear only in figs.py, as lines, and in the first column of the table. What the programs do know: the state of the qubits, the state that belongs to each outcome (Born's rule), the gates, and chance.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. a machine that copies + and - | copier() | H, CNOT, H on both, for the inputs +, -, 0, 1; how often is each output found in the state that went in? | the inputs, the circuit |
| 2. not the pair we expected | wrong_pair() | teleportation with (01 - 10)/sqrt(2); all four corrections are tried on 200 random states for every outcome | the pair |
| 3. a noisy pair | noise() | perfect pairs in a share V of the runs, random bits otherwise; a Bell measurement counts, then random states are teleported | the shares V |
| 4. six parts and a memory | network() | every part tries until it succeeds, 100 000 repetitions | probability 0.01, number of parts |
| 5. a key used twice | twice() | two pictures, one key, the sum of the two encrypted pictures | the pictures |
| 6. an eavesdropper who measures only in z | directions() | ten million photons, one after the other | the share 0.9 of z |
| 7. how long is the key? | length() | the number of patterns of errors is counted; a sample of 10 000 bits is drawn 2000 times | Q = 0.05, the size of the sample |
| 8. an exchange with a condition | exchange() | CNOT, Toffoli, CNOT on all eight inputs and on a superposition | the order of the gates |
| 9. are the two states equal? | comparison() | the circuit of the swap test, every outcome drawn by lot, for 14 angles between the states | the angles |
| 10. a long computation | long_run() | every gate fails or not, a million repetitions; a qubit that leaves a weak trace on up to 200 others | error 0.021, 126 gates, angle 0.1 rad |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. fidelity of a copy, input 0 | 0.5 | 0.503 |
| 2. outcomes with the correction of the solution | 4 | 4 |
| 3. average fidelity with V = 0.827 | 0.9133 | 0.9154 |
| 4. attempts with a memory | 245 | 244 |
| 5. squares that differ after the key cancels | 0 | 0 |
| 6. share kept, error rate | 0.82, 0.0061 | 0.8202, 0.0061 |
| 7. standard deviation of the sample | 0.0022 | 0.0021 |
| 8. inputs treated correctly, out of 8 | 8 | 8 |
| 9. probability of 1, square of the inner product 0.8 | 0.1 | 0.0993 |
| 10. probability of no error in 126 gates | 0.069 | 0.0689 |

The figure answers.pdf shows six of the tests, the formula as a line and the program as points: (a) problem 3, (b) problem 4, (c) problem 6, (d) problem 7, (e) problem 9, (f) problem 10.
