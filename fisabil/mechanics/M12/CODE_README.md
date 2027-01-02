# Lecture 12: where did the motion go? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/modes.py, 1 pair | two true pendulums (full sine, true positions of the balls) with a spring: together, opposite, one pushed; periods and moment of the exchange are read off the motion | k, l, m, amplitude A |
| sim/modes.py, 2 tie | the same with five springs: how long the exchange takes, how much is handed over | list of k |
| sim/modes.py, 3 unequal | one string shorter or longer | dl, k |
| sim/modes.py, 4 beads | three beads between walls, hit at random; the frequencies are read from the spectrum of the motion | N, number of hits |
| sim/modes.py, 5 co2 | oxygen, carbon, oxygen on two springs; the spring is fixed from carbon 12 only, carbon 13 is a prediction | masses, sim/data/co2_hitran.csv |
| sim/modes.py, 6 neutrino | two tied amplitudes stepped in time, 20 power stations at their distances, beside the counts of KamLAND | tan2, dm2, sim/data |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: x1, x2 displacements, k stiffness of the spring, l (ell) length of the string, m mass, omega_1 and omega_2 angular frequencies of the modes, tau_12 time of the exchange, Delta = g/l2 - g/l1 mismatch, M and K mass and stiffness matrices, theta mixing angle, E energy and L distance of the neutrino, P probability. The programs know only the forces; the formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| periods of the two modes (k = 1 N/m) | 2.007 s and 1.830 s; formula 2.006 and 1.828 |
| first stop of the pushed pendulum | 10.2 s; formula 10.3 |
| springs from 0.125 to 2 N/m | exchange after 79 s to 5.5 s, all the energy every time |
| one string 10 cm shorter, k = 0.25 N/m | share 0.18; formula 0.17 |
| three beads, three random hits | the same 0.77, 1.41, 1.85 (in units of the root of k/m) every time |
| carbon 13 over carbon 12 | model 0.9715, measured 0.9721 |
| second mode of carbon dioxide | model 1227 per cm, measured about 1330: the limit of two springs |
| KamLAND, 11 points | chi squared 24 (our program, nothing tuned), 50 (flat), 880 (no oscillation); the fit of the experiment 13 |

Data: A. Gando et al. (KamLAND), Phys. Rev. D 83, 052002 (2011); C. Bemporad, G. Gratta, P. Vogel, Rev. Mod. Phys. 74, 297 (2002); HITRAN, hitran.org; T. J. Matarazzo et al., arXiv:2010.07026.
