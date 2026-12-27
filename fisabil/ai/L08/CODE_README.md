# Lecture 8: gradient descent (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about five minutes after the pictures are there
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/hubble.py | Hubble's table (Lecture 7) | your own table |
| sim/descent.py | plain descent and the heavy ball on Hubble's loss, in millions of parsecs, millions of light years, centred, scaled; steps against the condition number | eta, beta, units |
| sim/dice.py | the tremble of one parameter against its formula; the cooled step 1/k; the neuron of Lecture 4 with all pictures or 32 at a time | eta, size of the batch |
| sim/saddle.py | the wait near a saddle; how often random curvatures all point up | start, eta, number of parameters |
| sim/edge.py | a network 784-32-10 learns 1000 digits by plain descent; its largest curvature on the way | eta, number of cells, steps |
| tape.py | the machine of Lecture 6, unchanged | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the three figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

To see only the experiment of the edge: `python sim/edge.py data out.json 0.4 0.8` (about a minute).

## What you should see

| Check | Program | Expected |
|---|---|---|
| wall for Hubble's loss | .49 arrives after 960 steps, .50 leaves the map | 2 / 4.067 = .4918 |
| factor at eta = .70 | -1.84697 | 1 - .70 x 4.0671 = -1.84697 |
| steps, Mpc and light years | 36 and 155 | condition numbers 10.4 and 44.7 |
| scaled table | one step | one step |
| condition number 1000 | walker 3454, ball 204 | about k ln(1000) / 2 and its root |
| tremble, eta = .1 | 84.0 km/s | 83.4 |
| 12000 pictures once | one step .703, 375 steps .133 | |
| all of 2 x 2 random curvatures up | .1469 | (2 - sqrt 2) / 4 = .1464 |
| largest curvature at eta .2, .4, .8 | 8.9 and still climbing, 5.02, 2.51 | walls 10, 5, 2.5 |
