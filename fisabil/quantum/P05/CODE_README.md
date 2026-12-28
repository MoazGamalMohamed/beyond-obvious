# Problem session 5: ten solved problems, tested by computer (code)

    python run_all.py out        about twenty seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

No program here knows the formula that it tests. The laws used in the video (one bit for each use, one condition for each result, the square root of the number of inputs, the count m n - m(m-1)/2, the sum of arrows, one half for each additional qubit, the best number of passes) do not appear in sim/check.py; they appear only in figs.py, as lines and open bars, and in the first column of the table. What the programs do know: the state of the qubits, the gates one after the other, Born's rule, and chance.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. a secret and an extra bit | extra_bit() | all 16 boxes; for the ordinary computer a search over every strategy; for the quantum computer the circuit itself | the number of bits of the secret (8 = three bits) |
| 2. four results and a secret | simon() | Simon's circuit for a box with the secret 1111; then all fifteen candidates are tried against the four results | the secret, the four results |
| 3. the birthday | birthday() | a million rooms with 23 persons; random inputs into a box of 12 to 40 bits until two of them are partners; 49 random conditions | 23, 365, the number of inputs k |
| 4. a random beginning | start() | the circuit of the Fourier transform on two superpositions with the same step | the two inputs |
| 5. a step that does not fit | no_fit() | the same circuit on the state of the experiment with three ions | the inputs 1, 3, 4, 6 |
| 6. how many gates do we leave out? | cut() | the gates are counted one by one; the error is the measured distance between the full and the shortened circuit | 50 qubits, the smallest angle |
| 7. three digits by hand | digits() | one counting qubit is measured three times and turned back between the measurements | the angle 3/8, the number of digits |
| 8. an angle that does not end | third() | phase estimation with two counting qubits; then ten digits and 0 to 6 more qubits, at the worst angles | the angle, the number of qubits |
| 9. more photons or more passes? | photons() | photons that are lost with probability 0.01 in each pass are counted; a million passes in all | the loss 0.01, the total number N |
| 10. a measurement made of gates | x_gate() | a controlled NOT between two Hadamard gates, twice in succession, 100 000 runs | the first state of the second qubit |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. uses of the box, ordinary and quantum | 4 and 2 | 4 and 2 |
| 2. the secret (15 is 1111 in binary) | 15 | 15 |
| 3. two of 23 persons share a birthday | 0.507 | 0.507 |
| 4. probability of each of the four peaks | 0.25 | 0.25 |
| 5. probability of the result 3 | 0.213 | 0.213 |
| 6. gates that are left of 1275 | 645 | 645 |
| 7. digits of the angle 3/8 | 0, 1, 1 | 0, 1, 1 |
| 8. counting qubits for an error below 1/1000 in 99 of 100 runs | 15 | 15 |
| 9. best number of passes for one photon | 99.5 | 100 |
| 10. probability of 1, then of the same result again | 0.5 and 1 | 0.501 and 1 |

In problem 9 the program tries 13 numbers of passes, and 100 is the best of them; the formula -1/ln(0.99) gives 99.5.

The figure answers.pdf shows six of the tests, the formula as a line or an open bar and the program as points: (a) problem 3, (b) problems 4 and 5, (c) problem 6, (d) and (e) problem 8, (f) problem 9.
