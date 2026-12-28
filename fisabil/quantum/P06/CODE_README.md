# Problem session 6: ten solved problems, tested by computer (code)

    python run_all.py out        a few seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

The programs do not use the laws of the solutions (at most two divisions for each bit, the theorem on the share of good bases, the angle 6/2^k, the law e^(-pG), the exponents 7 and 2 found from 20 and from the order). These laws appear only in figs.py, as lines and open bars, and in the first column of the table. One law is borrowed, because its proof comes later in the course: in problem 9 the logical error is multiplied by p/p_th whenever the distance grows by two. The program only counts how often.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. a divisor without factors | gcd() | every divisor is tried; the divisions of Euclid's algorithm are counted for random pairs and for the slowest pair | 1001, 221, the numbers of bits |
| 2. which base succeeds? | bases() | the powers of 2, 4, 11, 14 one after another until 1 returns | the bases, 15 |
| 3. the number 35 | factor() | the ring of the base 2; all 24 bases are tried; the same for other products of two primes | 35, the largest N |
| 4. three results | outcomes() | the Fourier transform of the state after the powers of 2 modulo 21; the fraction is found by trying all denominators below 21 | 21, 512 |
| 5. four waves | waves() | multiplication by 2 as a matrix; its action on each wave; the sum of the four waves | the ring 1, 2, 4, 8 |
| 6. add six | turns() | three qubits, gate after gate: Fourier transform, turns, inverse transform | 6 and -2 |
| 7. a bit is left over | leftover() | all amplitudes for N = 15, a = 4, with one more bit | which bit is copied |
| 8. gate errors | errors() | in 400 000 random runs the first gate that fails is drawn; p is changed until half of the runs pass | 12 x 1470 gates |
| 9. code distance | distance() | the distance grows by two until the error is small enough | p, the threshold 0.01, the aim 1e-15 |
| 10. the lock | message() | all 33 messages are locked and compared; the order of 31 by multiplying | 33, the exponent 3, the message 31 |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. greatest common divisor of 1001 and 221 | 13 | 13 |
| 2. orders of 2, 4, 11, 14 for N = 15 | 4, 2, 2, 2 | 4, 2, 2, 2 |
| 3. N = 35: order of 2, number of good bases | 12 and 18 | 12 and 18 |
| 4. denominators of 427, 171, 256 | 6, 3, 2 | 6, 3, 2 |
| 5. angles of the four waves, in turns | 0, 1/4, 1/2, 3/4 | 0, 0.25, 0.5, 0.75 |
| 6. 0 ... 7 plus six, with three qubits | 6, 7, 0, 1, 2, 3, 4, 5 | the same |
| 7. probability of the result 0: no bit, highest bit, lowest bit | 1/2, 1/4, 1/2 | 0.5, 0.25, 0.5 |
| 8. gate error for half of the runs | 3.93e-5 | 3.92e-5 |
| 9. qubits for one logical qubit, p = 1e-3 and 5e-3 | 1352 and 15 488 | 1352 and 15 488 |
| 10. the message, the order of 31 | 4 and 5 | 4 and 5 |

The figure answers.pdf shows six of the tests, the formula as a line, a cross or an open bar and the program as points: (a) problem 1, (b) problem 3, (c) problem 4, (d) problem 7, (e) problem 8, (f) problem 9. In (c) the two formulas are the sum of the arrows of each remainder; in (f) the points lie on or above the line because the distance d is an odd whole number.
