# Lecture 14: making training work (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about seven minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/deep.py | a rectifier network of any depth with all its slopes; the start, levelling, momentum, Adam, any schedule. Run alone it checks every slope | sizes, gain, level, how, eta |
| sim/data.py | the three sets, split by people | how many for validation |
| sim/chain.py | loudness through 30 layers, forward and backward | n, K, gains |
| sim/canyon.py | a narrow valley with and without momentum (Lecture 8 again) | kappa |
| sim/starts.py | nine widths of the start, plain and levelled | gains, eta, steps |
| sim/adam.py | three walks at many learning rates; the loss times 100 | rates |
| sim/dead.py | rectifiers asleep against the learning rate; hot, cold, cooled | rates |
| sim/wake.py | waking the sleepers; the ten-layer network with all the tools, and the test set | eta, steps |
| sim/checks.py | the first loss; a hundred pictures by heart, also with a mistake in the walk back | the mistake |
| sim/scale.py | levelling does not see the size of the weights | |
| sim/problems.py | numbers of problems 1, 2, 4, 6, 7, 8 | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the five figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| slopes against the definition | largest difference 3e-10 | 0 |
| loudness after 30 layers, width 0.8 and 1.25 | 1.7e-6 and 7.5e5 | 0.8^60 = 1.5e-6 and 1.25^60 = 6.5e5 |
| half kept by the rectifier | 0.5007 | 1/2 |
| first loss of a network that knows nothing | 2.303 | ln 10 |
| slope at five times the weights, levelled | 0.200 of the slope | 1/5 |
| largest step of Adam | 7.27 eta | 0.1 / sqrt(0.001 (1 - 0.81/0.999)) |
| all the tools, ten layers, test error | 1.3 % | |

Times depend on the computer (ours: four cores, 20 s for the last network).
