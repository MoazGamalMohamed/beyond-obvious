# Lecture 1: one cell learns (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, less than a minute
    python run_all.py out quick      small samples, about a quarter of a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/leftright.py | the public test of July 1958: one hundred squares on the left or on the right of a field of 20 x 20 points; the neuron looks at the points themselves or through fixed random wires | N = side of the field, `r.integers(4, 8, n)` = sides of the squares, SHOW = squares shown, RUNS = repetitions, units = number of fixed random units |
| sim/forever.py | the same squares, 200 000 in each of twenty runs; counts the mistakes | n = squares in a run |
| sim/converge.py | sets of points on the two sides of a corridor; the best unit arrow u from a quadratic programme that knows nothing of the learning rule; every link of the proof checked after every mistake | gap = half width of the corridor, 100 = points in a set |
| sim/hand.py | the examples of the board in whole numbers: three evenings, the lamp on the stairs, three neurons | P, y = the evenings |
| sim/letters.py | one neuron for each of 38 signs learns to guess the next letter of Kalila wa-Dimna (kalila.txt) | K = letters seen, 5 = readings of the book, .9 = share of the book used for learning |
| sim/limits.py | the experiments of the problems: one lamp for each example, random walkers, squares of one size, a teacher who lies, the size of a correction | q = share of lies, a = side of the squares, eta = size of a correction |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

The rule is the same everywhere: s = w.x + b, the answer is +1 if s > 0 and -1 otherwise; only after a wrong answer w <- w + y x and b <- b + y. No program uses the ceiling (R/g)^2 while it learns; the ceiling appears only in the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| 100 squares, right answers, the points themselves, then through random wires | 93.6, 91.8 (mean of 400 and 100 runs) | 97 in the newspaper of 1958 |
| 200 000 squares, twenty runs: mistakes | 5 to 11 | at most 78 = 50/0.8^2 |
| 480 sets of points: links of the proof broken | 0 | 0 |
| mistakes divided by the ceiling: median, largest | 0.052, 0.391 | below 1 |
| the set of the pictures: g, R, mistakes, ceiling | 0.0976, 1.589, 25 | 265 |
| sets in which a correction made more points wrong at least once | 381 of 400 | |
| one lamp for each of n examples, n = 2 to 256: mistakes | n | n = (R/g)^2 |
| squares of one point, twenty runs | 400 every time | exactly 400 (problem 6), ceiling 800 |
| 4000 random walkers after 100 steps | 10.1 | 10 |
| the lamp on the stairs: weights | come back every 4 looks | never stop |
| three neurons on the four cases | 4 right | 4 |
| next letter on the hidden tenth of the book, 4, 6, 8 letters seen | 34.8 %, 35.9 %, 36.0 % | always the space 19.4 %, table of pairs 27.1 % |
| teacher who lies in 5 % of the answers: last weights, averaged weights | 93.0 %, 99.99 % | |
| corrections of size 0.01, 1, 7 from zero | the same ten mistakes | the same (problem 4) |
