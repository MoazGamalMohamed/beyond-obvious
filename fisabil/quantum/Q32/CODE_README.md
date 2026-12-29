# Lecture 32: open questions (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer) and matplotlib (`pip install numpy matplotlib`). For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/questions.py, bursts | one bit in many copies, with independent errors and rare events that hit many copies together | p, g, near, D, T |
| sim/questions.py, codes | the checks of the bicycle codes: number of protected qubits, longest wire, lightest change of the information | CODES, tries |
| sim/questions.py, losses | twelve protected qubits in one code or in twelve boards, when qubits are lost | E, T |
| sim/questions.py, waves | decoded quantum interferometry on a small problem, all 11^6 amplitudes | p, n, r, seed |
| sim/questions.py, cats | size of the table of amplitudes | the numbers of qubits |
| sim/measured.json | the measured numbers used in the film, each with its paper (see sim/pages.py) | none, this is data |
| notes/figs.py | the data figures: theory as lines, the program as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the sketches and the written lecture | |

The programs throw errors, reduce matrices and add amplitudes; they never use the formulas they are compared with.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| 13 copies, p = 0.05, no event | 1.3e-6 (8 cases in 6 million) | 1.03e-6 |
| 13 copies, an event on 9 of them, g = 0.001 | 1.23e-4 | 1.25e-4 |
| 41 copies, an event on all of them | 5.1e-4 | g/2 = 5e-4 |
| protected qubits of the code of 144 | 12 | n - rank - rank = 144 - 66 - 66 |
| lightest change found | 12 qubits | distance 12 (Nature 627, 778) |
| mean score with 1, 2 waves | 6.166, 7.286 | 6.166, 7.286 |
| mean score with 3 waves | 8.126 | 8.124 (the formula needs 7 independent values, the polynomial has 6) |
| trace not erased | 4.545 | random choice, 50/11 = 4.545 |

Symbols (code name in brackets where it differs): p error of one copy, g chance of an event in a round, d copies (D), r copies that an event reaches (near), E fraction of lost qubits; in the second part q the prime number (p in waves), n coefficients, m points, r allowed values, ell waves, s score.
