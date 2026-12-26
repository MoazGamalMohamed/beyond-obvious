# Lecture 2: vectors (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 20 seconds after the pictures are there
    python run_all.py out quick      smaller samples
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/colour.py | the answers of the three cones to lamps and pure lights; which weights of three lamps equal a light; the law of adding; four lights in three dimensions | LAMPS = wavelengths of the lamps |
| sim/table.json, table.py | measured sensitivities of the cones and measured weights of the matches, cut out of the package colour-science (BSD licence) | |
| sim/get.py | brings MADBase and stores it as train.npz and test.npz | |
| sim/digits.py | ten averages; nearest average by distances and as neurons; the same pairs with the learning rule of Lecture 1; pictures moved by three cells | P = pairs of digits, 30 = rounds of learning |
| sim/space.py | angles between random arrows | the list of dimensions n, N = pairs, 1500 = arrows thrown together |
| sim/limits.py | the experiments of the problems: shifts of 0 to 8 cells with and without centring, mixing the cells, a moving stroke, the average as the fairest arrow, sums of random arrows, the bound of problem 7 | h, a = size of the stroke, N = arrows in a sum |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the six figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| law of adding in the eye, largest difference | 7e-15 | 0 |
| pure light with the ratio of R + G, of 2R + G | 580.5 nm, 592.4 nm | |
| four pure lights: independent arrows | 3 | 3 |
| nearest average against the ten neurons, pictures with different answers | 0 of 9999 | 0 |
| seven or eight, 2000 pictures: mistakes | 1 | |
| ten digits, right answers | 88.27 % | |
| two or three: average, learned from mistakes | 102, 36 mistakes in 2000 | |
| all pictures of the test moved by 3 cells | 32.57 %, after centring 88.48 % | |
| cells mixed in the same order in all pictures: answers changed | 0 | 0 |
| n times the mean of cos^2, n = 2 to 784 | 0.99 to 1.01 | 1 |
| 1500 random arrows, n = 784: smallest angle | 80.5 degrees | |
| length of a sum of 2, 4, 16, 64 random arrows | 1.41, 2.00, 4.00, 8.01 | sqrt(N) |
| stroke moved by d = 0 to 8 | exact | 2 h min(a, d) |
