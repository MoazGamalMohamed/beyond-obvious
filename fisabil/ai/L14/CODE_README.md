# Lecture 14: making training work (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about fifteen minutes
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/deep.py | a rectifier network of any depth with all its derivatives; weight initialization, batch normalization, momentum, Adam, any learning rate schedule. Run alone it checks every derivative | sizes, gain, level, how, eta |
| sim/data.py | training, validation and test pictures, split by writers | how many for validation |
| sim/chain.py | mean square of the outputs through 30 layers, forward and backward | n, K, gains |
| sim/canyon.py | a quadratic loss with a large condition number, with and without momentum (Lecture 8 again) | kappa |
| sim/starts.py | nine standard deviations of the first weights, with and without batch normalization; the loss that grows without limit, in 64 bits | gains, eta, steps |
| sim/adam.py | three methods at many learning rates; the loss times 100 | rates |
| sim/dead.py | dead rectifiers against the learning rate; large, small and decreasing learning rate | rates |
| sim/wake.py | dead rectifiers: more training, then batch normalization; the ten-layer network with all the methods, and the test pictures | eta, steps |
| sim/smooth.py | the loss after one step with a growing learning rate, and what enters the rectifiers of the last hidden layer, with and without batch normalization | ETA, WHEN |
| sim/drop.py | dropout with 5000 training pictures | keep, STEPS |
| sim/checks.py | the first loss; training on a hundred pictures, also with a mistake in the backward pass | the mistake |
| sim/scale.py | batch normalization: the result does not depend on the length of the weight vectors | |
| sim/problems.py | numbers of problems 1, 2, 4, 6, 7, 8 | |
| sim/pack.py | one small file with what the drawings need | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| derivatives against the definition | largest difference 3e-10 | 0 |
| mean square after 30 layers, sigma 0.8 and 1.25 times sqrt(2/n) | 1.7e-6 and 7.5e5 | 0.8^60 = 1.5e-6 and 1.25^60 = 6.5e5 |
| part of the mean square that the rectifier keeps | 0.5007 | 1/2 |
| first loss with ten equal probabilities | 2.303 | ln 10 |
| first loss of the network with twice the suitable sigma | about 1.3e3 | much larger than ln 10 |
| derivative at five times the weights, with batch normalization | 0.200 of the derivative | 1/5 |
| largest step of Adam | 7.27 eta | 0.1 / sqrt(0.001 (1 - 0.81/0.999)) |
| loss after one step with eta = 0.8 | larger in 15 of 15 cases without batch normalization, smaller in 15 of 15 with it | |
| all the methods, ten layers, test error | 1.3 % | |

Times depend on the computer (ours: four cores, 20 s for the last network).
