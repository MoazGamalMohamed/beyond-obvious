# Lecture 4: derivatives and gradients (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about three minutes after the pictures are there
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/slope.py | rate of change of the square; the error of a computer's difference against the step h; chain rule; the slope in 24 directions; a random direction in n dimensions | the functions, the steps |
| sim/cell.py | bacteria that swim and tumble in three dimensions and feel only the change of concentration in time; drift against theory; the trick of 1972 | V speed, L0 tumbles per second, B angle of a tumble, DR shaking by the water, q strength of the sense |
| sim/get.py | brings MADBase and stores it as train.npz and test.npz | |
| sim/learn.py | one neuron tells 3 from 2: gradient from the formula and from 1570 differences; descent; blind search | eta, the two digits |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the four figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| rate of change of w^2 at 3, step .001 | 6.001 | 6 + h |
| best error, one-sided difference | 6e-9 at h = 1e-8 | h of order 1e-8 |
| best error, two-sided difference | 5e-12 at h = 6e-6 | h of order 1e-5 |
| slope in 24 directions, largest difference | 5e-10 | 0 |
| average cosine of a random direction, n = 785 | 0.0286 | 0.0285 |
| drift of the cells, q = 0.3 | 1.44 +- 0.04 um/s | 1.47 um/s |
| gradient of the neuron against differences | 1e-13 | 0 |
| error after 50 steps, gradient and blind | 0.160, 0.886 | |
| right answers on 2000 new pictures | 96.4 % | |
