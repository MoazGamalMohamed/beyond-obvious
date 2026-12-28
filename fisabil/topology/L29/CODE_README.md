# Lecture 29: a third of an electron (code)

One command makes every number, every figure and the written notes, in about four minutes on an ordinary computer:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/sphere.py | tools for all programs: seats of the lowest Landau level on a sphere, energy of a pair, matrix of the repulsion, total angular momentum | the repulsion of two electrons |
| sim/ground.py | three to nine electrons with the repulsion 1/r at filling 1/3: lowest state, gap, overlap with the Laughlin function | the numbers of electrons |
| sim/hole.py | one flux quantum more and a sharp tip at the pole: charge that is missing under the tip | the strength of the tip |
| sim/plasma.py | fifty electrons moved by random numbers with the probability of the Laughlin function, with and without new zeros at the centre: density, distance of pairs, missing electrons | N, m, the number of steps |
| sim/rain.py | charges that cross a barrier at random moments in both directions: current and noise | the charges, the voltages |
| sim/weigh.py | the charge q and the constant part of the noise from the published points in measured.json | |
| sim/family.py | six, seven and eight electrons at every number of flux quanta: angular momentum of the lowest state, against composite fermions without repulsion | N, the range of the flux |
| sim/problems.py | the answers of the problems, each found a second time without its formula | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the four figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: N electrons, N_phi flux quanta (2Q in the programs), nu = N / N_phi the filling factor, l the magnetic length, z = (x + i y) / l; m the exponent of a pair, V_m its energy in units of e^2 / (4 pi epsilon l);
L the total angular momentum on the sphere, Delta the gap; q the charge of the carrier, I the current, S its noise, S_0 the thermal noise of the whole sheet; 2Q* the flux quanta left for the composite fermions, p the number of their full levels.

The theorems of the notes appear in the comparison, never in the calculation. ground.py knows only the repulsion 1/r. plasma.py counts electrons, rain.py counts charges, and neither contains one third as an answer. In family.py the rule of the composite fermions stands only in expected().

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| ground.py: overlap with the Laughlin function, N = 4 to 9 | 0.994 to 0.999 | no formula |
| ground.py: gap for N = 8, in units of e^2 / (4 pi epsilon l) | 0.082 | larger than 0 |
| plasma.py: electrons missing with one zero, two zeros, one zero in the full level | 0.33, 0.67, 1.00 | 1/3, 2/3, 1 |
| hole.py: charge missing because of one more flux quantum, N = 8, 9 | 0.31, 0.29 | 1/3 for a large sheet |
| rain.py: slope of the noise for q = 1 and q = 1/3, in units of 2e | 1.00, 0.32 | 1, 1/3 |
| weigh.py: charge from the points of 1997, in units of e | 0.34 +- 0.01 | 1/3 |
| family.py: cases with full shells, or one particle more or less, that follow the rule | 17 of 17 | all |
| family.py: the other cases | 6 of 16 | the rule does not apply |
| problems.py: ways to sit in a round bus with 12 and 13 seats | 3, 13 | 3, 13 |

The function: R. B. Laughlin, Phys. Rev. Lett. 50, 1395 (1983). The sphere and the energies V_m: F. D. M. Haldane, Phys. Rev. Lett. 51, 605 (1983). The composite fermions: J. K. Jain, Phys. Rev. Lett. 63, 199 (1989).
The measured points: L. Saminadayar and others, Phys. Rev. Lett. 79, 2526 (1997), Fig. 4, read off the figure.
