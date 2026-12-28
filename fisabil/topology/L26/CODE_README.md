# Lecture 26: braids that compute (code)

One command makes every number, every figure and the written notes, in about a quarter of an hour on an ordinary computer:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/dance.py | two thousand random dances of two equal particles: the number n of half turns of the arrow between them; one dance bent slowly into another, in a plane and in space | the number of waves of a random dance and their sizes |
| sim/count.py | a flat superconductor whose pairs turn their phase with the direction: how often its arrow covers the ball, for every height of the sea; the energy that such pairs win against pairs with a zero | T, D = bridge and strength of the bank; the list mu; the attractions N0 V |
| sim/ladder.py | the levels in the core of a vortex, for every number M of turns of the phase of the pairs round it | D0 = strength of the bank, RD = radius of the disc, X = size of the core |
| sim/model.py | rooms in a plane beside a bank of pairs, written with the halves of the electrons | the arguments mu, t, D, th |
| sim/vortex.py | two vortices in a sheet of rooms: the levels, the places of the two halves, and what becomes of the halves when one vortex is carried round the other | MU, D0, CORE = height of the sea, strength of the bank, size of a core; W, R, steps = side of the sheet, radius of the circle, number of steps |
| sim/gates.py | four halves in thirty-six rooms that form three corridors; gates open and close the rooms one after the other, with a steady hand and with a trembling one | OFF = height of a closed room (W in the notes); T = duration of one move; noise, runs = trembling |
| sim/group.py | all maps that exchanges can make, all positions of the arrow, the shortest braids, a braid of 1000 halves and a million exchanges, and what q eighths of a turn add | the numbers of halves; the largest q |
| sim/readings.py | an exchange without any motion, by reading the parity of three pairs one after the other | the number of random states |
| sim/judge.py | the statements of the fifth step, tested with plain matrices: a half that travels round k others, a magic state, repeated readings, the turn farthest from the 24 positions | the ranges of the random states |
| sim/problems.py | the answers of the eleven problems, each found a second time without its formula | the ranges of the random numbers |
| sim/measured.json | levels in the cores of vortices of FeTe0.55Se0.45, read from L. Kong and others (2019) | |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the seven figures, theory as lines, simulation and measurement as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eleven problems and their solutions | |

Notation is the one of the notes: alpha the direction of the arrow between two particles, or of a momentum; n the number of its half turns; mu the height of the sea of electrons above its bottom (E_F when it is deep), t the bridge between neighbouring rooms, Delta (D and D0 in the programs) the strength of the bank of pairs;
M the number of turns of the phase of the pairs round a core, j the number of a level, hbar omega_0 the step of the ladder; gamma_1, gamma_2, ... the halves, P = - i gamma_1 gamma_2 the parity of a pair, U_i = (1 + gamma_i gamma_(i+1)) / sqrt 2 the exchange of two neighbours; X, Y, Z the three components of the arrow of four halves;
d the distance of two vortices, xi the length over which their common energy E_1 dies out; tau the duration of an exchange, W the height of a closed room; q the number of eighth turns, N_q the number of turns that they reach.
Energies are in units of t = 1 (ladder.py: of E_F), times in units of hbar / t.

The theorems of the notes appear in the comparison, never in the calculation. dance.py adds up small angles and does not know that their sum is a whole number. vortex.py and gates.py know the rooms, the bridges and the bank; they know no signs and no rule of exchange. group.py knows only places and signs, and counts. readings.py throws dice for the results.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| dance.py: largest distance of n from a whole number, 2000 random dances | 2e-15 | 0 |
| dance.py: dances with n = 1, -1, 3, -3 | 1675, 318, 3, 4 | odd numbers only |
| count.py: Chern number for mu between -4t and 0; between 0 and 4t; outside | 1; -1; 0 | 1; -1; 0 |
| count.py: energy won by pairs with a zero over pairs that turn, N0 V = 0.5, 0.3, 0.2 | 0.7371, 0.7358, 0.7357 | 0.7358 (2/e) |
| ladder.py: first step of the ladder at Delta_0 = E_F / 4, in units of E_F | 0.0615 | 0.0638 |
| ladder.py: smallest level for M = 0 and 2; for M = 1 | below 1e-4; half a step | 0; half a step |
| vortex.py: signs of the two halves after half a turn; after a full turn | +1, -1; -1, -1 | +1, -1; -1, -1 |
| vortex.py: length over which the common energy dies out, in rooms | 1.44 | |
| gates.py: largest distance of a component of the arrow from the rule, twelve braids | 4e-3 | 0 |
| gates.py: farthest arrow after sixty dances of a trembling hand, in degrees: braid; ordinary arrow | below 0.1; 30 | 0; follows the hand |
| group.py: number of maps for 4, 6, 8 halves | 192, 23040, 5160960 | 2^(L-1) L! |
| group.py: positions of the arrow with at most 8 eighth turns | 18384 | 24 (3 * 2^8 - 2) |
| readings.py: random states that end as the theorem says; mean number of tries | 4000 of 4000; 2.007 | all; 2 |
| judge.py: strength of the fringes for k = 1, 2, 3, 4 halves inside | 0, 1, 0, 1 | 0, 1, 0, 1 |
| judge.py: farthest turn from the 24 positions, in degrees | 62.80 | 62.80 |
| problems.py: error after one round of purification at p = 0.01, all 2^15 patterns | 3.61e-5 | 3.61e-5 |
| problems.py: heat that a kilogram of hydrogen gives off, in kJ (needed to boil it away: 445) | 527 | |

The braid group: E. Artin, Abh. Math. Sem. Univ. Hamburg 4, 47 (1925). Two particles in a plane: J. M. Leinaas, J. Myrheim, Nuovo Cimento B 37, 1 (1977). The half in the core of a vortex: N. Read, D. Green, Phys. Rev. B 61, 10267 (2000). The ladder of a core: C. Caroli, P. G. De Gennes, J. Matricon, Phys. Lett. 9, 307 (1964); N. B. Kopnin, M. M. Salomaa, Phys. Rev. B 44, 9667 (1991).
The rule of exchange: D. A. Ivanov, Phys. Rev. Lett. 86, 268 (2001). Halves moved by gates: J. Alicea and others, Nature Physics 7, 412 (2011). Exchange by readings: P. Bonderson, M. Freedman, C. Nayak, Phys. Rev. Lett. 101, 010501 (2008). Magic states: S. Bravyi, A. Kitaev, Phys. Rev. A 71, 022316 (2005). The number of turns with q eighths: K. Matsumoto, K. Amano, arXiv:0806.3834 (2008).
The measured levels: L. Kong and others, Nature Physics 15, 1181 (2019).
