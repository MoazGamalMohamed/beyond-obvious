# Lecture 7: Bell's inequality (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy and matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file) |
|---|---|---|
| sim/cards.py | all 16 pairs of written cards; a blind search for better cards that starts from random ones; the whole Delft experiment repeated with the best cards; S from the published counts | counts of the laboratory COUNTS, trials TRIALS and won trials WON, number of repeats REPEAT, size of the search STARTS, STORY |
| sim/spins.py | two electron spins in silicon: one pulse entangles them, then one pulse for each electron chooses the direction of its measurement, and the detector reads along z | directions, number of trials |
| sim/gate.py | the Schrödinger equation of the two electrons, the same file as in Lecture 6. No rotating frame. | frequencies F1, F2, interaction J, strength of the microwaves RABI, time steps STEPS |
| notes/figs.py | the data figures, formula as lines, simulation as points, published values of S | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

cards.py does not know Bell's inequality: it only counts won trials. spins.py knows neither the cosine nor the numbers 2 and 2 sqrt(2): it adds probabilities that come out of the Schrödinger equation. The formulas of the notes are used in figs.py, for the comparison.

## What you should see

| Check | Simulation | Formula or laboratory |
|---|---|---|
| all 16 pairs of cards | S = +2 or -2, never anything else | +2 or -2 |
| 1000 blind searches | all end at S = 2.0000 | at most 2 |
| best cards win 196 or more of 245 trials | 3.88 % of one million experiments | 3.91 % (Delft: p = 0.039) |
| S from the counts of Delft | 2.42 with error 0.20 | published 2.42 and 0.20 |
| E against the angle, two different first directions | differs from cos(theta) by at most 0.014 | cos(theta) |
| S for the four directions | 2.827 | 2 sqrt(2) = 2.828 |
| share of won trials | 0.853 | 1/2 + sqrt(2)/4 = 0.854 |
| probability of 0 at one station alone | between 0.499 and 0.507 | 1/2, whatever the other station chooses |

E = P(same) - P(different) is the correlation coefficient and S = E11 + E12 + E21 - E22.
The small differences come from the pulses themselves: the field also acts a little on the other electron.
