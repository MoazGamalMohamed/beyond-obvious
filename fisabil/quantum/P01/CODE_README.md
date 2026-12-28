# Problem session 1: ten solved problems, tested by computer (code)

    python run_all.py out        twenty seconds: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, scipy, matplotlib.

No program here knows the formula that it tests. The laws used in the video (the Boltzmann factor, the Rabi frequency, the error of a mean, the probability of a misread qubit, the visibility, the angle of a product of two gates, the eigenvalues, the product of squared cosines) do not appear in the programs; they appear only in figs.py, as lines, and in the first column of the table.

## Where the physics is, and what to change

All tests are functions of sim/check.py; sim/sphere.py holds the wave equation of the photonic chip of Lecture 2.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. cooling | cooling() | a qubit in a gas of 300 atoms; energy passes from one to the other in collisions drawn by lot, and we count how often the qubit is up. For the cold chip the state 1 is too rare to be counted, so the ways to share the energy are counted instead | the ratio hf/kT in the list, the frequency 6e9 Hz, the temperatures 300 and 0.015 K |
| 2. pulse of half a turn | lab(), pulse() | Schrödinger's equation of the qubit in the oscillating field itself, in steps of one picosecond, without a rotating frame | strength fR (20e6 Hz), frequency f of the wave, duration t |
| 3. a state that we choose | prepare() | the same equation with a shorter pulse and a wave that comes a quarter of a period later | the angle acos(0.8), the phase -pi/2 |
| 4. how many measurements | repeats() | 900 outcomes drawn by lot, repeated 20 000 times | probability 0.9, numbers of measurements |
| 5. where is the fault | fault() | the wave equation of the photonic chip with a marker on one path | setting A of the first splitter, overlap 0.8 of the marker |
| 6. duration of a measurement | readout() | every reading with its noise and every fall of the qubit are drawn by lot, one million measurements | noise 3, lifetime 7600 ns |
| 7. the trade-off | splitter() | the wave equation again, with a first splitter 90 : 10 | the share 0.9 |
| 8. two gates in one rotation | gates() | S, then H, on 2000 states drawn by lot; the rotation is found from where the points went; then all products of S and H are counted | the two matrices |
| 9. an electron and two atoms | electron() | Schrödinger's equation of one electron in front of two equal wells, on a grid of 3000 points | depth 4, width 0.7 and places -1.9, 1.9 of the wells |
| 10. measurements that move the state | steer() | every outcome drawn by lot, 200 000 qubits for every N | the list of N |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. P(1) at 0.015 K | 5 x 10^-9 | 4.6 x 10^-9 |
| 2. P(0) after a pulse that is 1 % too long | 2.5 x 10^-4 | 2.5 x 10^-4 |
| 3. Bloch vector | (0.6, 0, 0.8) | (0.600, -0.003, 0.800) |
| 4. standard deviation of the share, 900 measurements | 0.01 | 0.0100 |
| 5. length of the Bloch vector | 0.93 | 0.933 |
| 6. probability of an error, 81 readings | 0.0067 | 0.0066 |
| 7. visibility V | 0.6 | 0.600 |
| 8. angle of the one rotation | 120 degrees | 120.0 degrees |
| 9. probabilities of the two energies | 0.5, 0.5 | 0.503, 0.497 (the two clouds overlap a little) |
| 10. success for N = 2, 10, 100 | 0.25, 0.78, 0.98 | 0.249, 0.781, 0.976 |

In problem 3 the small y component comes from the wave itself: it is not much slower than the qubit turns, and the simple picture leaves its fast part out.
