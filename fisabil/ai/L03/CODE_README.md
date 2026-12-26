# Lecture 3: matrices (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 20 seconds after the pictures are there
    python run_all.py out quick      smaller samples
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/dalton.py | the table A of the three cones and three lamps from the measured curves, tested against the direct sum over the spectrum; the whole numbers of the board; the table M = T^-1 D T that shows a screen as an eye without the middle cone sees it | 625, 525, 460 = lamps in nm; pink, red = colours |
| sim/table.json | measured sensitivities of the cones, cut out of the package colour-science (BSD licence) | |
| sim/get.py | brings MADBase and stores it as train.npz and test.npz | |
| sim/agree.py | nearest average and smallest angle with ink c = 1 to 0.1; cosines between the ten averages; ten neurons one by one and as one table; two tables against their product; sums of angles; law of cosines | the list of inks, 64 = neurons in the middle |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the four figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| table A against the sum over the spectrum | 1e-16 | 0 |
| cones for (1, 6, 2) and (5, 1, 2) | (31, 33, 16), (31, 12, 16) | difference only in the middle row |
| M M against M | 3e-16 | 0 |
| rank of M | 2 | 2 |
| R(beta) R(alpha) against R(alpha + beta) | 2e-16 | 0 |
| law of cosines, 5000 triangles | 1e-14 | 0 |
| nearest average, ink 1 and 0.3 | 88.27 %, 54.64 % | |
| smallest angle, every ink | 86.59 % | |
| answers changed by the ink when we ask for the angle | 0 | 0 |
| ten neurons one by one against one table | 2e-14 | 0 |
| two tables (50816 numbers) against one (7840) | 2e-13 | 0 |
