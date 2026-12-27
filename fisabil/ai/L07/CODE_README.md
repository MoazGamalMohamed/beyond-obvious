# Lecture 7: linear regression on Hubble's table (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about ten seconds and the PDF
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/data.py | Hubble's table 1 (1929) with the places of the galaxies in the sky, the 36 supernovae of Freedman et al. (2001), Anscombe's four tables (1973) | put your own r and v here |
| sim/fit.py | each line by the formula, by the normal equations and by going downhill with the machine of Lecture 6; Hubble's four parameters; the swapped line; the age 1/w; the ruler times 7 | learning rate, number of steps, ruler factor |
| sim/trust.py | 20000 drawings from the table, NGC 7619, the influence of single points | N, seed |
| sim/pack.py | one small file with what the drawings need | |
| tape.py | the machine of Lecture 6, unchanged | |
| notes/figs.py | the three figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| slope and bias | 454, -41 | the same from all three ways |
| forces and torques at the bottom | about 1e-12 | 0 |
| Hubble's K with the motion of the Sun | 465 | 465 (his p. 170) |
| mean size of the residuals | 150 km/s | 150 (his p. 171) |
| line of r from v, drawn on the same axes | 728 | |
| ruler times 7 | slope 65, the same loss | slope / 7, the same loss |
| 36 supernovae, line from the origin | 71 | 72 +- 8 after all methods (2001) |
| 20000 drawings | 90 of 100 between 337 and 584 | |
