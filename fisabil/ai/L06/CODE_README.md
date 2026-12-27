# Lecture 6: tensors and automatic differentiation (code)

The machine of the lecture is `tape.py`, less than sixty lines. Try it:

    python -c "from tape import T; x, w, b = T(2), T(3), T(-1); L = (x * w + b - 1) ** 2; L.backward(); print(L.v, x.g, w.g, b.g)"

prints 16.0 24.0 16.0 8.0, the numbers on the board.

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, a few minutes after the pictures are there
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. PyTorch is used for one more comparison if it is installed. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| tape.py | the machine: every number remembers its parents and one rule for each | add an operation: its value, its parents, its rules |
| sim/check.py | the hand example; 42 derivatives against the checker (and PyTorch); the neuron of Lecture 4 against its line by hand | the test equation, the step h |
| sim/cost.py | the time of one run, of one run and its pass back, of the checker | numbers of parameters, number of examples |
| sim/roundoff.py | the question of Linnainmaa on the equations of Lorenz: impact times rounding error, summed, against the true error | start, step, numbers of steps |
| sim/ball.py | a ball thrown through air learns to hit a ring | place of the ring, drag k, eta, first throw |
| sim/get.py | brings MADBase and stores it as train.npz and test.npz | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the three figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| hand example | 16, 24, 16, 8, -8 | the same by hand |
| 42 derivatives, largest difference from the checker | about 4e-10 | error of the checker with h = 1e-5 |
| the same, from PyTorch | about 4e-16 | rounding |
| neuron, 12000 pictures, 785 parameters | about 1e-16 | X^T (X w - y) 2 / N |
| run and pass back, divided by one run | 1.9 to 3.7 | at most 5 operations for one |
| Lorenz, 800 steps, 27200 operations | 9.3381e-6 | true error 9.3382e-6 |
| ball, eighth throw | 2 mm from the ring | |

The times depend on the computer.
