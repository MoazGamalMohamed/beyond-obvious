# Lecture 28: when the crystal protects topology (code)

One command makes every number, every figure and the written notes, in about two minutes on an ordinary computer:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/crystal.py | tools for all programs: H(k) from hoppings, mean over a symmetry group, Chern number from small plaquettes | |
| sim/mirror.py | two copies of a topological insulator with a random coupling that keeps time reversal, with and without the mirror: levels on the face, Chern numbers of the two mirror groups, smallest gap | the seeds, the strength of the coupling |
| sim/axis.py | Na3Bi near the centre of the zone: levels on the axis, flux through a small sphere around the crossing, gap opened by random terms | M0, M1, M2, C0, C1, C2, A |
| sim/hourglass.py | a random chain with a glide and time reversal: places where levels 2 and 3, 6 and 7 touch | the number of chains, the reach of the hopping |
| sim/corner.py | the sheet with four atoms in a cell and half a flux quantum in every square: states below the gap, charge of every quarter, nested Wilson loop | N, gamma, lambda, the random energies |
| sim/catalogue.py | random crystals with quarter turns: Chern number from the whole zone and from three points, comparison with the lists that atoms give | the number of crystals (second argument) |
| sim/problems.py | the answers of the problems, each found a second time without its formula | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the five figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: E energy, k momentum; M mirror, m = +i, -i its eigenvalue, C_+ and C_- the Chern numbers of the two groups, n_M half their difference; Delta the smallest gap, s the share of the coupling that breaks the mirror;
j the quantum number of the angular momentum about the axis, k_c the place of the crossing; g the eigenvalue of the glide, c the length of the cell; gamma and lambda the hoppings inside a cell and between cells, Q the charge in one quarter of the sheet, nu_x the centre of a cloud in the cell;
xi the eigenvalue of the quarter turn at Gamma and M, zeta that of the half turn at X, C the Chern number.

The theorems of the notes appear in the comparison, never in the calculation. mirror.py does not count cones, it searches for the smallest gap. catalogue.py contains two judges, and neither uses the other.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| mirror.py: n_M (absolute value) in eight crystals | 2 | 2 |
| mirror.py: smallest gap on the face with the mirror, without it | below 3e-9; 0.004 to 0.23 | 0; larger than 0 |
| axis.py: place of the crossing (1/Angstrom) | 0.0903 | sqrt(-M0/M1) = 0.0903 |
| axis.py: flux around the crossing for the two pairs of states | +1, -1 | +1, -1 |
| axis.py: gap (eV) from ten terms that keep the turn, ten that break it | below 2e-13; 0.007 to 0.027 | 0; larger than 0 |
| hourglass.py: largest gap at 24 touching places with the glide | below 5e-8 | 0 |
| corner.py: missing states, charge of each quarter in six symmetric sheets | 2; 0.5 | 2; 1/2 |
| corner.py: second loop for gamma < lambda, gamma > lambda | 0.5; 0 | 1/2; 0 |
| catalogue.py: crystals in which both judges agree on C modulo 4 | 400 of 400 | all |
| catalogue.py: crystals with a list as from atoms and C not zero | 28, C = 4, -4 or 8 | C a multiple of 4 |
| problems.py: Weyl points for d = 0.01 eV (1/Angstrom) | 0.0877, 0.0929 | the same |
| problems.py: gap at gamma = 0.4, lambda = 1 without flux, with half a quantum | 0, 1.70 | 0, 2 sqrt(2) (lambda - gamma) |

The mirror: T. H. Hsieh and others, Nat. Commun. 3, 982 (2012); Y. Tanaka and others, Nat. Phys. 8, 800 (2012). The axis: Z. Wang and others, Phys. Rev. B 85, 195320 (2012). The hourglass: Z. Wang and others, Nature 532, 189 (2016).
The corners: W. A. Benalcazar, B. A. Bernevig, T. L. Hughes, Science 357, 61 (2017). The lists of atoms: B. Bradlyn and others, Nature 547, 298 (2017). C from three points: C. Fang, M. J. Gilbert, B. A. Bernevig, Phys. Rev. B 86, 115112 (2012).
