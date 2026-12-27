# Lecture 16: a convolutional network from scratch (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about thirty-five minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/cnn.py | the layers: walk, rectifier, loudest of small blocks, loudest place, full; all slopes; Adam. Run alone it checks every slope | sizes in `two_layers` |
| sim/order.py | two letters from the same pieces; the bag network and three layers of walkers; the receptive field, rule and measurement | gap, layers |
| sim/main.py | two layers read handwriting: plain, another start, first layer left to chance, moved pictures | steps, batch, size of the moves |
| sim/transfer.py | layers that learned the digits 0 to 4 are kept, and only the last layer learns 5 to 9 from five or ten pictures of each; against layers left as the lot made them, and against learning everything from zero; ten trials | pictures of each digit, steps |
| sim/tune.py | the first layer shown an edge at 72 angles; the patches that the second layer likes best | angles |
| sim/problems.py | numbers of the solved problems; halves exchanged | |
| sim/bag.npz | the walking network of Lecture 15, trained by the code of that lecture | |
| sim/data.py | the three sets, split by people | how many for validation |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| slopes against the definition | largest difference 7e-10 of .93 | 0 |
| bag network on the two letters | 50 %, outputs of the pair equal to the last digit | 50 %, 0 |
| receptive field, measured | 5 6 14 16 32 | r + (F - 1) j |
| parameters | 28938 | 16 (25 + 1) + 32 (400 + 1) + 10 (1568 + 1) |
| test error, two starts | 1.0 % and 0.9 % | |
| first layer from the lot, not trained | 1.0 % | |
| new digits, five pictures of each | carried layers 5.9 %, layers from the lot 7.5 %, everything from zero 7.9 % | |
| the same, ten pictures of each | 3.7 %, 4.3 %, 4.8 % | |

Times depend on the computer (ours: one core for each network, 4 minutes).
