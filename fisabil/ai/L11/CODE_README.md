# Lecture 11: from one neuron to a network (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about ten minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/net.py | a network with one hidden layer; every slope by its definition, nothing else | BEND (the bend), e, size |
| sim/stairs.py | the lamp of the stairs: by hand, one neuron, no bend, 1000 random starts | n, steps, eta |
| sim/ring.py | a fence around a circle with 1, 2, 3, 4, 8 neurons | n, the two radii |
| sim/folds.py | a curve built from folds, the law of the error, depth | f, n, tent |
| sim/problems.py | problems 1, 2, 3, 5, 6, 7 of the notes | |
| sim/annulus.py | problem 8 of the notes | n, the radii |
| sim/digits.py | random questions before ten neurons, the price of one step | the list of N |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the four figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| a million random single neurons on the stairs | at best 3 of 4 answers | Theorem 1 |
| two layers without a bend against the product matrix | equal within 4e-15 | Theorem 2 |
| largest error of 128 folds on sin(pi x) | 3.011e-4 | below M h^2 / 8 = 3.012e-4 |
| pieces after 10 layers of two neurons | 1024 | 2^10 |
| the stairs from 1000 starts, n = 2, 3, 4, 6, 8 | 28, 50, 68, 88, 96 % | without the bend 0 |
| the fence from equation 11 | between 1.0000 and 1.1547 | regular hexagon, 1 and 2/sqrt(3) |
| a rectifier asleep for all four examples | .2770 of 2e7 | integral .27705 |
| x^2 from m layers of tents | error 4^-(m+1) | problem 6 |

The time of one run over the pictures, and so the price of one step, depends on the computer (.026 s on ours).
