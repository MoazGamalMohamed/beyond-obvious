# Lecture 30: anyons and topological order (code)

One command makes every number, every figure and the written notes:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/angle.py | forty electrons moved by random numbers with the probability of the Laughlin function with a quasihole; the quasihole is carried round a circle and the phase of every step is added | N, M (the exponent m), R (radius), STEPS |
| sim/telegraph.py | quasiholes that enter and leave the area of an interferometer at random moments; a separate search then finds the curves in the record of the current alone | m, noise, rates |
| sim/torus.py | electrons that repel each other on a torus at filling 1/3, exact solution inside the lowest Landau level, with and without impurities, for a square and a thin torus | N, shape, strength of the impurities |
| sim/toric.py | the toric code as a full quantum state of 18 qubits: levels, random field, a particle carried round a square, entropy of patches | the fields, the patches |
| sim/decoder.py | errors on the toric code and their repair from the ends of the strings alone | p, L, number of tries |
| sim/haldane.py | a row of atoms with spin 1, exact solution up to 12 atoms: ring, open row, alternating field | N, h |
| sim/fibonacci.py | every braid of three particles up to 13 exchanges, for Majorana modes and for Fibonacci anyons | number of exchanges |
| sim/problems.py | the answers of the problems, each found a second time without its formula | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the seven figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: gamma the Berry phase, theta the exchange angle, nu = 1/m the filling factor, Phi the flux in the area and N_qh the number of quasiholes in it, Delta phi the phase difference of the two parts of the wave;
A_v and B_p the rules of a node and of a square, e and m the two particles, S the entanglement entropy in units of ln 2, k the number of nodes around a patch; J the coupling of the spins, h the alternating field.

The theorems of the notes appear in the comparison, never in the calculation. angle.py knows only the Laughlin function, torus.py only the repulsion, toric.py only the two rules, haldane.py only the coupling of neighbours.
telegraph.py makes the current from the interference formula; the search for the number of curves and their phases sees only the record.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| angle.py: turns of the phase for one quasihole | 5.03 | 5.04 |
| angle.py: change with one inside, three inside, one outside | -0.34, -1.02, 0.00 | -1/3, -1, 0 |
| angle.py: exchange | -0.161 +- 0.004 | -1/6 |
| telegraph.py: values of the current at 1/3 and at 1/5 | 3, 5 | 3, 5 |
| torus.py: lowest states without impurities | 3 | 3 |
| toric.py: lowest states, gap | 4, 4 | 4, 4 |
| toric.py: e round an empty square, round m | +1, -1 | +1, -1 |
| toric.py: entropy of patches with k nodes around | k - 1 | k - 1 |
| decoder.py: crossing of the curves | near 0.10 | 0.099 (published) |
| haldane.py: spin of half the row | 0.500 | 1/2 |
| fibonacci.py: exchange angle in turns, Majorana and Fibonacci | 0.250, 0.300 | 1/4, 3/10 |
| problems.py: lowest states on a cube, a torus, a surface with two holes | 1, 4, 16 | 4^g |

The angle: D. Arovas, J. R. Schrieffer, F. Wilczek, Phys. Rev. Lett. 53, 722 (1984). The toric code: A. Kitaev, Ann. Phys. 303, 2 (2003). The repair: N. Delfosse, N. H. Nickerson, Quantum 5, 595 (2021). The chain: F. D. M. Haldane, Phys. Rev. Lett. 50, 1153 (1983).
