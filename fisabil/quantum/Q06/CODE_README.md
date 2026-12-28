# Lecture 6: making entanglement (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/gate.py | Schrödinger equation of two electron spins in a silicon chip with an exchange interaction J, driven by an oscillating microwave field. No rotating frame. | frequencies F1, F2 (f_a, f_b in the notes), interaction J, strength of the microwaves RABI (Omega in the notes), time steps STEPS |
| sim/ions.py | Schrödinger equation of two and of four ions that share one vibration: a pulse with two frequencies, then a second pulse with the phase phi | vibration NU (nu), strength W (Omega in the notes), coupling to the vibration ETA (eta = ETA/sqrt(N)), number of kept vibration levels LEVELS, detuning d and time T in the function experiment |
| sim/pairs.py | the point (E_z, E_x) of random independent pairs, of mixtures and of any pairs; a third qubit that takes note of the first; the amounts C12 and C13 for random states of three qubits | number of pairs n, number of three-qubit states m, seed |
| sim/message.py | the word sent with one pair for every point; then random gates and measurements on the first qubit of random pairs | sim/picture.txt (any drawing of 0 and 1), number of random pairs m |
| sim/nist2000.json | points of Figure 2 of Sackett et al., Nature 404, 256 (2000), read from the vector drawing of the published PDF | |
| notes/figs.py | the data figures, formula as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

gate.py and ions.py are not told any gate, any Bell state or any rule about entanglement: they know the energies, the pulses and the Schrödinger equation. pairs.py knows random amplitudes, the Hadamard gate and the squares of amplitudes; C12 and C13 come from the formula of Wootters, not from the inequality that they test. The formulas of the notes are used in figs.py, for the comparison.

## What you should see

| Check | Simulation | Formula or laboratory |
|---|---|---|
| f_1 - f_0 | 4.902 MHz | J = 1/(204 ns) = 4.902 MHz (Zajac et al. 2018) |
| pulse of 177 ns, first electron 1 | second electron flips with probability 0.9995 | 1 |
| the same pulse, first electron 0 | 0.00002 at the end, at most 0.255 on the way | 0 at the end, at most 1/4 |
| first electron in a superposition | C = 0.9996 | 1 |
| pulse of 102 ns and of 51 ns, first electron 0 | flips by mistake: 0.314 and 0.771 | see the formula in the notes, eq. (9) |
| two ions after the first pulse: 00, one dark, 11 | 0.528, 0.004, 0.469 | 1/2, 0, 1/2; Boulder: 0.46, 0.11, 0.43 |
| second pulse, two ions | amplitude 0.994 of cos(2 phi) | 1; Boulder: 0.77 |
| second pulse, four ions | amplitude 0.982 of cos(4 phi) | 1; Boulder: 0.43 |
| a coin (00 or 11) after the second pulse | below 5 x 10^-4 at every angle | 0 |
| independent pairs and mixtures | 0 of 40000 with |E_z| + |E_x| above 1 | at most 1 |
| random states of a pair | 5040 of 20000 above 1 | |
| random states of three qubits | largest C12^2 + C13^2 = 0.998, 0 of 20000 above 1 | at most 1 |
| the word: share of zeros at the second station | 0.49 and 0.50 | 1/2 |
| any gate or measurement on the first qubit | probabilities of the second change by less than 2 x 10^-15 | no change |

C = 2 |a00 a11 - a01 a10| is the concurrence, E = P(same) - P(different) is the correlation coefficient.
The strength of a pulse in the laboratory is never perfect; the programs have no such error, so their signals are larger than those of Boulder.
