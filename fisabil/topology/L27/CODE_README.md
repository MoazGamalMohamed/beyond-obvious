# Lecture 27: the periodic table of topology (code)

One command makes every number, every figure and the written notes, in about seven minutes on an ordinary computer:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/classes.py | the ten symmetry classes: the matrices of T, C and S and what they do to a matrix | |
| sim/levels.py | distances between neighbouring levels: 24 nuclei (measured) and random matrices with T^2 = +1, no symmetry, T^2 = -1 | the number of random matrices (second argument) |
| sim/zero.py | how near the lowest level of a random system comes to zero, for the ten classes | the number of systems (second argument) |
| sim/rooms.py | the levels of one small system of the classes A, D, DIII while its parameters change slowly | the number of waves in the change (modes), the seed |
| sim/masses.py | smallest Dirac matrices of every class in d = 0 ... 7 dimensions, the masses that symmetry allows, and the number of pieces into which they fall for 1, 2, 3 copies | the largest d (second argument) |
| sim/table.py | writes these pieces as the periodic table and compares it with the printed one | |
| sim/chains.py | ten chains with impurities, one to four copies: the zero modes at the left end | length L, strength W of the impurities, MU |
| sim/helium.py | the power of T in the heat that comes on top of the inside of superfluid helium three | the gap D |
| sim/eight.py | the interaction of eight halves that leaves one lowest state | u, J |
| sim/clock.py | N halves joined four at a time by random numbers: number of lowest states, mean ratio r of neighbouring distances | the list of N, the wanted number of levels |
| sim/problems.py | the answers of the eleven problems, each found a second time without its formula | the ranges of the random numbers |
| sim/resonances.json | energies at which 24 nuclei absorb a slow neutron, from ENDF/B-VIII.0 | |
| sim/measured.json | heat capacity of superfluid helium three in two cells, read from Y. M. Bunkov and R. R. Gazizulin (2020), Fig. 4, CC BY 4.0 | |
| sim/printed.json | the printed table, used only by table.py for the comparison | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the ten figures, theory as lines, simulation and measurement as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eleven problems and their solutions | |

Notation is the one of the notes: n the number of real numbers that must vanish together; s the distance of two neighbouring levels in units of the mean, p_n(s) its distribution, P(epsilon) the share of distances below epsilon; E_1 the distance of the nearest level from zero; T time reversal, C particle-hole symmetry, S chiral symmetry;
q the number of a class on the wheel (AI 0, BDI 1, D 2, DIII 3, AII 4, CII 5, C 6, CI 7), d the number of dimensions, K(q - d) the entry of the table; Gamma_j the matrices of the momenta, Gamma_0 the matrix of the mass m; N_- the number of levels below zero, Pf the Pfaffian; phi the angle that changes the parameters of a small system;
C the heat capacity of the liquid, C_in that of its inside, a the size of the additional part; N the number of halves, r the smaller of two neighbouring distances over the larger; rho half the distance of two levels, delta the size of a random step; mu the chemical potential, t the hopping, C_2 the second Chern number.

The theorems of the notes appear in the comparison, never in the calculation. masses.py contains no table, no wheel and no winding number. zero.py and levels.py contain only the symmetries. clock.py contains only the rule that terms of four halves are allowed.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| levels.py: share of distances below 0.1, 0.2, 0.3 in 24 nuclei, in per cent | 1.1, 3.7, 7.1 | 0.8, 3.1, 6.8 |
| levels.py: exponent n for T^2 = +1, no symmetry, T^2 = -1 | 1.98, 3.03, 5.08 | 2, 3, 5 |
| zero.py: exponent n for A, AIII, AI, BDI, D | 1.03, 2.04, 1.00, 1.02, 1.00 | 1, 2, 1, 1, 1 |
| zero.py: exponent n for DIII, AII, CII, C, CI | 2.03, 1.00, 3.93, 2.95, 2.02 | 2, 1, 4, 3, 2 |
| rooms.py: levels that touch zero in A, D, DIII | 8, 14, 0 | DIII: 0 |
| table.py: boxes that agree with the printed table | 80 of 80 | all |
| chains.py: zero modes at the left end, 1 to 4 copies: BDI and AIII; D; DIII; CII | 1,2,3,4; 1,0,1,0; 2,0,2,0; 2,4,6,8 | the same |
| helium.py: power of T of the additional heat, left free | 2.8 +- 0.4 | 2 |
| eight.py: lowest energy at u = J = 1, number of lowest states, gap | -5, 1, 2 | -2u - 3J, 1, min(2u, 4J) |
| clock.py: lowest states at N = 8, 12, 16, 20, 24 | 1, 2, 1, 2, 1 | 1, 2, 1, 2, 1 |
| clock.py: mean r at N = 16, 18, 20 | 0.533, 0.598, 0.673 | 0.531, 0.600, 0.674 |
| problems.py: second Chern number at m = -3, -1, 1, 3 | 1.00, -2.99, 2.99, -1.00 | 1, -3, 3, -1 |

The threefold way: F. J. Dyson, J. Math. Phys. 3, 1199 (1962). The ten classes: A. Altland, M. R. Zirnbauer, Phys. Rev. B 55, 1142 (1997). The table: A. P. Schnyder and others, Phys. Rev. B 78, 195125 (2008); A. Kitaev, AIP Conf. Proc. 1134, 22 (2009); C.-K. Chiu and others, Rev. Mod. Phys. 88, 035005 (2016). Defects: J. C. Y. Teo, C. L. Kane, Phys. Rev. B 82, 115120 (2010). Eight halves: L. Fidkowski, A. Kitaev, Phys. Rev. B 81, 134509 (2010).
The nuclei: D. A. Brown and others, Nucl. Data Sheets 148, 1 (2018); limits of the lists: R. U. Haq and others, Phys. Rev. Lett. 48, 1086 (1982). Helium: Y. M. Bunkov, R. R. Gazizulin, Sci. Rep. 10, 20120 (2020).
