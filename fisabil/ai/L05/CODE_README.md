# Lecture 5: Python, our laboratory (code)

The program of the lecture is `lab.py`, ten lines. Run it, change a number, run it again:

    python lab.py

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four minutes after the pictures are there
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib, pyarrow, pillow. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the pictures of handwritten digits (MADBase) from their source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| lab.py | the equations of Lorenz, step by step, printed like his table | the start s, the step h, the three constants 10, 28, 8/3 |
| sim/lorenz.py | the same program against the two tables of 1963; the accident of 1961; how fast a difference grows; what one more decimal buys | start, number of pairs, the size 10 that counts as apart |
| sim/rounding.py | 0.1 + 0.2; the rounding bound tested with exact fractions; a loop against an array | how many fractions |
| sim/anscombe.py | the four tables of 1973 and their common summary | |
| sim/get.py | brings MADBase and stores it as train.npz and test.npz | |
| sim/learn.py | the neuron of Lecture 4: weights typed again with few decimals; training with 64, 32 and 16 bits | eta, the step of the accident, the decimals |
| sim/pack.py | one small file with what the drawings need | |
| data/table1.txt, table2.txt | the two tables of Lorenz, copied by hand from page 136 of his paper | |
| notes/figs.py | the four figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| 30 steps of descent on w^2 from 2, eta = 0.1 | 0.0024758800785707614 | 2 * 0.8^30 = 0.002476 |
| largest relative rounding error, 20000 fractions | 0.989 * 2^-53 | at most 2^-53 |
| Table 1 of 1963, 99 numbers | 86 equal, 12 differ by one in the last figure | one misprint: 297 for 287 at N = 105 |
| Table 2 of 1963, maxima of Z | agree within 2 steps up to N = 1952 | then rounding wins |
| growth rate of a small difference | 0.90 | 0.906 (literature) |
| one more decimal buys | 2.53 units of time | ln 10 / 0.906 = 2.54 |
| four tables of Anscombe | mean 7.50, spread 2.03, line 3.00 + 0.50 x | the same in all four |
| neuron, weights typed with one decimal | the distance never grows; 97.10 % right in both copies | theorem 9 of the notes |
| neuron, 64, 32 and 16 bits | 96.95 % right in all three | |

The time of the loop and of the array depends on the computer (about 200 times here).
