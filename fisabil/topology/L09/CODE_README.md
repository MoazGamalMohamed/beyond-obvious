# Lecture 9: edge states and half an electron (code)

One command makes every number, every figure and the written notes, in about one minute:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/edge.py | all states of chains with two ends: the resident of the end, the two levels in the middle, 1500 chains with bridges by dice, 400 chains with six bridges per cell (the number from the ring and the residents from the end), a wall between two patterns, the charge around it | bridges t1 and t2, number of cells, range of the dice |
| sim/plastic.py | a ring of carbon atoms on springs gets two electrons too many. All seats of the electrons are solved again after every step of the atoms, and the atoms slide downhill | T, ALPHA, K = bridge, its change per angstrom, spring; N = number of atoms |
| sim/charge.py | the charge in a window with soft edges and its spread, from the filled states; the same without a soliton; two kinds of atoms; the second atoms of another element; the chain of Meier, An and Gadway (2016) with its own bridges | d0 and l = strength and width of the soliton, W = softness of the window, m = difference between the atoms |
| notes/figs.py | the four figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, seven problems and their solutions | |

The formulas of the notes appear in the comparison, never in the calculation. edge.py writes the matrix of the chain and asks for all its states; the number of the ring comes from another function that never sees an end. plastic.py knows bridges, springs and a number of electrons, and has no word for a soliton. charge.py adds up the filled states and takes the spread from the same sum.
Units: electronvolt and angstrom in plastic.py; elsewhere energies in units of a bridge.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| resident of the end, t1 = t2 / 2, 30 cells, shares of the first three cells | 0.7500, 0.1875, 0.0469 | the same |
| the two levels in the middle, 6 and 30 cells | 1.173e-2, 6.985e-10 | 1.172e-2, 6.985e-10 |
| 657 chains by dice where the outer bridges win, largest energy | 2e-4 | falls with the length |
| 627 chains by dice where the inner bridges win, smallest energy | 1e-2 | no resident |
| one chain by dice, state against the product of the ratios | 6e-16 | 0 |
| 244 chains with six bridges, residents less the number of the ring | 0 in 244 | 0 |
| shape of the state at a wall of width 10, largest difference | 1e-4 of 0.1 | 0 for wide walls |
| ring with two electrons too many, atoms held still and atoms free | 1.301 eV, 0.816 eV | 1.301 eV, 0.828 eV |
| half width of the soliton | 7.8 atoms | 7.7 atoms |
| charge in the window, softness 1 to 80 atoms | -0.5000 | -1/2 |
| its spread at softness 10 and 80 | 0.146, 0.052 | ratio 2.8 |
| charge without the guard, m = d0 and 2 d0 | -0.352, -0.249 | -0.352, -0.250 |
| second atoms of another element, 0.3: levels of the two ends | 0.000, 0.300 | 0, 0.3 |
| the chain of 21 sites of the article, end and middle | 0.798, 0.161; 0.664, 0.134 | the same |
