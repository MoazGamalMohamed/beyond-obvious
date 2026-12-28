# Lecture 8: the SSH chain (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 3 minutes
    python run_all.py out quick      small samples, about half a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/pairs.py | rings of carbon atoms on springs. All seats of the electrons are solved again after every step of the atoms, and the atoms slide downhill from equal distances. The energy of the pairs, the logarithm that beats every spring, polyacetylene, two electrons per atom | T, ALPHA, K = bridge, its change per angstrom, spring |
| sim/number.py | all energies of two rings with exchanged bridges; the winding number from the states of 1200 rows with bridges by dice; 300 ways from the first row to the second, on the paper and above it; the phase of the ring of momentum | bridges, number of rows and ways, the difference m between the atoms |
| sim/ends.py | energies of open rows; 500 open rows with bridges by dice; a ring of 61 atoms that slides downhill as in pairs.py | number of cells, bridges |
| sim/walker.py | the Schroedinger equation for an electron that starts on one atom of a long row, and the counter C; the chain of Xie et al. (2019) with the numbers of the article; rows with bridges by dice | bridges, number of bridges, times, width W of the dice |
| sim/problems.py | the answers of the six problems, without the formula of the solution | |
| sim/points.json | six measured points of the article of 2019, read from its figure (open access, CC BY) with sim/points.py | |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The formulas of the notes appear in the comparison, never in the calculation. pairs.py knows bridges and springs and has no word for a pair. number.py takes the number from the states and multiplies no bridges. ends.py knows no number. walker.py solves the Schroedinger equation and knows no arrow.
Units: electronvolt and angstrom in pairs.py; elsewhere energies in units of a bridge and times in units of hbar divided by it; kilohertz and milliseconds for the chain of the article.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| 200 rings of 40 atoms, from equal distances and a shake by dice | all paired, 100 to one side, 100 to the other | pairs |
| gain of the electrons, G t / delta^2, at delta / t = 1e-4 | 6.43 | 6.43 (integral), at least 3.19 (bound of the lecture) |
| best change of the bridge for springs of 21 and 42 eV per square angstrom | 0.3252 and 0.02725 eV | 0.3252 and 0.02725 eV |
| two electrons per atom: change of the energy less the energy of the springs | 9e-16 | 0 |
| energies of the two rows, largest difference | 4e-16 | 0 |
| 1200 rows by dice, number from the states | 1200 of 1200 | rule of the products |
| the same rows, houses begin one atom later | 1 - w in 1200 | 1 - w |
| 300 ways on the paper, largest gap where the number changes | 3e-6 | 0 |
| the same ways above the paper, smallest gap | 0.19 | more than 0 |
| phase of the ring of momentum for the two rows, in units of pi | 0.0000, 1.0000 | 0, 1 |
| 500 open rows by dice, two levels in the middle | 500 of 500 | rule of the products |
| end levels, t1 = t2 / 2, 30 cells | 7e-10 t2 | 7e-10 t2 |
| counter against time for three rows, largest distance from the formula | less than 1e-4 | 0 |
| mean of the counter at t2 / t1 = 0.5 and 2 | 0.000, 1.002 | 0, 1 |
| chain of the article made longer, ratio 0.7 and 1.3 | -0.003, 0.994 | 0, 1 |
| problem 1: 1000 open rows of 21 atoms, level nearest to zero | 2e-15 | 0 |
| problem 2: gap, and the first bridge at which the number changes | 0.3204, 6.000 | 0.3204, 6 |
| problem 3: phase for m = 0.5 and 2, in units of pi | 0.553, 0.106 | 0.553, 0.106 |
| problem 5: 900 points of the map of islands | 900 of 900 | three islands |
| problem 6: melting temperature of the pairs | 4183 K | 4183 K |
