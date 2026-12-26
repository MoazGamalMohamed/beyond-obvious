# Lecture 11: Landau levels (code)

One command makes every number, every figure and the written notes, in about ten minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/orbit.py | Schroedinger's equation in time for one electron on a sheet in a magnetic field: round packets with three speeds, the same with an electric field, a wave with the shape of a goat that comes back after one turn, the same without the field | N, L = grid and its size; the speeds; f = electric field |
| sim/seats.py | all energies of an electron that hops on a closed sheet with a whole number of flux quanta: the program counts the states of every group; the same with dirt; energies against the field; the seats of a round sheet | L = places on a side; NF = flux quanta; t = strength of the hopping (mass 1/2t); s = strength of the dirt |
| sim/crowd.py | Newton's equations for 36 electrons that push each other on a clean sheet: which Hall resistance? | N = electrons; L = size of the sheet; u = strength of the push; f = electric field |
| sim/stairs.py | Hall resistance of dirty sheets against the number of electrons, from the Chern number of all electrons together over two twists of the edges | S = places on a side; NF = flux quanta; W = strength of the dirt in units of the gap; number of sheets |
| notes/figs.py | the five figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: B field out of the sheet, E electric field, charge -e, mass m, w_c = eB/m (w in the programs), l = sqrt(hbar/eB) magnetic length, N_Phi (NF in the programs) flux quanta h/e through the sheet, n number of the step, nu = electrons for each seat, R_H Hall resistance, n_e electrons on a unit of area.

The formulas of the notes appear in the comparison, never in the calculation. orbit.py knows Schroedinger's equation and nothing of circles or ladders. seats.py writes the matrix of the hops, asks for its energies and counts the equal ones. crowd.py is Newton's law with a push between every pair. stairs.py knows nothing of steps: it returns a whole number for every sheet because the electrons decide so. orbit.py works in the gauge A = (0, Bx), the notes in A = (-By, 0): no result depends on this choice.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| radius of the circle in units of l, speeds 2, 4, 6 l w_c | 2.000, 4.000, 6.000 | r = m v / eB |
| time of one turn in units of 2 pi / w_c | 1.0000 | 1 |
| drift with E/B = 0.50 and 0.25 | 0.5000, 0.2500 | E/B |
| overlap of the goat with its start after one turn | -0.99995 | -1 |
| the same time without the field | 0.58 | does not come back |
| states on each of the two lowest steps, four sheets | 6, 12, 12, 6 | flux / (h/e) |
| the same with dirt 0.05, 0.10, 0.15 | 8, 8, 8 | 8 |
| mean r^2 of the first four seats in units of l^2 | 1.99, 3.98, 5.98, 7.97 | 2, 4, 6, 8 |
| electrons for each flux quantum in the middle of 20 full seats | 1.004 | 1 |
| Hall resistance of the crowd over B / (n_e e), 12 runs, three strengths of the push | 1.0001 | 1 |
| dirty sheets, inverse Hall resistance at nu = 0.93, 2.07, 2.93 | 1.01(1), 2.06(3), 2.94(4) | 1, 2, 3 |

The small difference of the crowd, 1.3e-4, is the time step of the program: (w_c dt)^2 / 12 with 160 steps for one turn. In every single dirty sheet the inverse Hall resistance is a whole number; the mean over the sheets is not, because the jump sits at another place in each small sheet.
