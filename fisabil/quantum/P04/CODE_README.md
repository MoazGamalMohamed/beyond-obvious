# Problem session 4: ten solved problems, tested by computer (code)

    python run_all.py out        about ten seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib, mpmath.

No program here knows the formula that it tests. The laws used in the video (ten T gates per decimal digit, the average 80/0.14, the length of the average Bloch vector, the power of 0.99, (1 - cos theta)/2, the power of one half) do not appear in the programs; they appear only in figs.py, as lines, and in the first column of the table. What the programs do know: the state of the qubits, the state that belongs to each outcome (Born's rule), the gates, and chance.

The words of gates in sim/rotations.json were found by the free program pygridsynth 2.0.0 (MIT licence), which uses the method of N. J. Ross and P. Selinger, Quantum Inf. Comput. 16, 901 (2016). check.py does not trust them: it multiplies every word again with 40 digits, measures its error and counts its T gates.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. how many gates do we need? | gates() | 40 rotations, each a product of H, S, T and X: error and number of T gates; then repetition of one rotation until it comes close to 200 random angles | the target 0.0001 of the repetition |
| 2. the gate S with a condition | controlled_s() | the five gates on each of the four basis states | the order of the gates |
| 3. magic states that fail | magic() | preparations are repeated until eighty have succeeded, 20 000 runs; batches of 10 and of 46 | success 0.14, size of the batch |
| 4. a mixture of two states | mixture() | 200 000 qubits, 3/4 in 0 and 1/4 in plus, measured in 37 directions | the share 0.25 |
| 5. which matrix is a state? | matrices() | Hermitian? a negative eigenvalue? pure? | the four matrices |
| 6. the third qubit is lost | lost() | three entangled qubits are measured 200 000 times and the third result is ignored; then the runs are sorted by the third result | the state |
| 7. how long does a superposition live? | collisions() | one particle after the other touches the qubit and is then ignored | the product 0.99 of the two states of a particle |
| 8. an imprecise minus state | imprecise() | Deutsch's circuit for a balanced and a constant function, four million runs for each angle | the angles |
| 9. two bits on paper | two_bits() | the circuit of Deutsch and Jozsa, amplitude after amplitude | the two functions |
| 10. which one is faster? | looks() | a balanced function of 30 bits, 21 random inputs, a hundred million times | number of looks, number of bits |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. T gates for one rotation, error 1e-7 | 70 | 73.2 on average |
| 2. phase of the state 11, in degrees | 90 | 90 |
| 3. attempts for eighty magic states | 571 | 572 |
| 4. probability in the best direction | 0.895 | 0.895 |
| 5. matrices that are states | 1 and 4 | 1 and 4 |
| 6. average of the product in the direction x | 0 | 0.002 |
| 7. coherence after 100 particles | 0.366 | 0.366 |
| 8. errors in 1000 runs, 10 degrees | 7.6 | 7.5 |
| 9. probability of 11 for the sum and for the product | 1 and 0.25 | 1 and 0.25 |
| 10. probability of an error after 21 looks | 0.95e-6 | 1.01e-6 |

The first line is a rule of thumb: ten gates per decimal digit is the slope 3 log2(10) = 9.97, and the small constant that is added to it is left out in the video.

The figure answers.pdf shows six of the tests, the formula as a line or an open bar and the program as points: (a) problem 1, (b) problem 3, (c) problem 4, (d) problem 7, (e) problem 8, (f) problem 9.
