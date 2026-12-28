# Problem session 2: ten solved problems, tested by computer (code)

    python run_all.py out        one minute: ten tests, a table "our solution / computer", one figure

Needed: Python 3 with numpy, matplotlib.

No program here knows the formula that it tests. The laws used in the video (the amount of entanglement from the determinant, the fidelity from three correlations, the rate of accidental coincidences, the frequency of a rotation off resonance, the straight line and the cosine, the power of 3/4) do not appear in the programs; they appear only in figs.py, as lines, and in the first column of the table. What the programs do know: the state of the qubits, the state that belongs to each outcome (Born's rule), and Schrödinger's equation.

## Where the physics is, and what to change

All tests are functions of sim/check.py.

| Problem | Function | What it does | Numbers to change |
|---|---|---|---|
| 1. where entanglement shows up | one_sign() | 400 000 pairs with one minus sign, every outcome drawn by lot; the second qubit once in z and once in x | the four amplitudes, the directions |
| 2. amount of entanglement | witness() | correlations in z and x and the length of the Bloch vector, all counted; then for sixteen different pairs | the amplitudes sqrt(3)/2 and 1/2 |
| 3. a third direction | third() | pairs that are one of four Bell states, drawn by lot; a Bell measurement counts how often the pair is the wanted one | the four shares |
| 4. pairs by chance | chance() | two detectors click at random times for 30 s; clicks that fall together are counted; then real pairs are added | rate 39 500 per second, window 0.55 ns, time 30 s |
| 5. a gate in a hurry | gate() | Schrödinger's equation of two electron spins in the oscillating field itself, without a rotating frame | frequencies F1, F2, interaction J (MHz), strength and duration of the pulse |
| 6. phase kickback | kick() | CNOT on plus and minus, both qubits measured in x | the two states |
| 7. quantum eraser | eraser() | three qubits, every outcome drawn by lot, the list divided by the outcome of the third | the phases, number of trials |
| 8. a device that cheats | line() | two million directions drawn by lot; each outcome is the sign of a component | the rule for the outcome |
| 9. how many trials | trials() | the game played 54 000 times, 20 000 repetitions; S with directions that are wrong by an angle | S = 2.0747, the number of trials |
| 10. three stations | three() | all 64 triples of cards; how often the best one wins 49 trials in a row | the four settings |

## What you should see

| Problem | Our solution | Computer |
|---|---|---|
| 1. agreement in z z, in z x | 0.5, 1 | 0.5001, 1 |
| 2. E_z + E_x | 1.866 | 1.865 |
| 3. fidelity F | 0.575 | 0.5747 |
| 4. accidental pairs in 30 s | 25.7 | 25.85 |
| 5. wrong flip with a pulse of 100 ns | 0.96 | 0.9605 |
| 6. both qubits found in minus | 1, 1 | 1, 1 |
| 7. visibility before and after the division | 0, 1 | 0.002, 0.997 |
| 8. S of the cheating device | 2 | 2.000 |
| 9. excess after 54 000 trials | 5 sigma | 4.997 sigma |
| 10. 49 successes in a row with cards | 7.6 x 10^-7 | 7.25 x 10^-7 |

The figure answers.pdf shows six of the tests, the formula as a line and the program as points: (a) problem 2, (b) problem 4, (c) problem 5, (d) problem 7, (e) problem 8, (f) problem 9.
