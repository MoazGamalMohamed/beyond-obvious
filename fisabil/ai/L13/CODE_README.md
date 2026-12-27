# Lecture 13: a network that reads handwriting (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about three minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/back.py | a network with any number of layers, its loss, and all its slopes from one walk back (Lecture 12) | BEND, sizes |
| sim/data.py | the three sets, split by people | how many for validation |
| sim/read.py | trains 784-128-10, chooses width and epoch by validation, opens the test once; trains again on moved digits | n, passes, eta, B |
| sim/batch.py | noise of the slope of B pictures; error against pictures read; a ball in a noisy valley | B, eta |
| sim/inside.py | what each hidden neuron learned, neurons cut out, distances before and after | how many are cut |
| sim/fool.py | slope of the loss with the picture, changes on purpose and by lot, moved digits, noise, the right to be silent | epsilon, thresholds |
| sim/trust.py | is its confidence honest: calibration table, one temperature fitted on the validation set, how confidence grows with the epochs | bins, epochs |
| sim/eleven.py | problem 8: an eleventh answer for noise | kinds of pictures |
| sim/problems.py | numbers of problems 1, 2, 3, 4, 6, 7 | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the eight figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| noise of the slope, B = 100 and 1000 | .67 and .21 of the slope | 6.8 / sqrt(B): .68 and .21 |
| ball in the valley | mean of w^2 | eta sigma^2 / (B h (2 - eta h)), within a few per cent |
| slope of the picture against the definition | largest difference 3e-9 | 0 (largest slope 1.3) |
| on purpose over by lot | 21 | sqrt(2 * 784 / pi) = 22 for Gaussian weights |
| weights of the 57 dark dots | moved by 0 | 0 |
| test error | 1.9 % | |

Times depend on the computer (ours: four cores, 6 s for the training).
