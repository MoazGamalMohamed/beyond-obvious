# Lecture 20: the insulator whose edge conducts (code)

One command makes every number, every figure and the written notes, in about a quarter of an hour on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/well.py | the two crystals and nothing else: Schroedinger's equation with eight amplitudes across wall, layer and wall, for every momentum along the layers; also m and v of the two nearest levels | HGTE, CDTE = the published numbers of the crystals, x = the share of cadmium in the wall (0.7) |
| sim/lifts.py | the levels E_1 and H_1 against the thickness d, the thickness d_c at which they meet, and the share Q of the sphere that the needles of the filled states cover | the list of thicknesses, K |
| sim/strip.py | a strip cut from the sandwich: its energies against k, where the electron lives, the common term, and two edges that feel each other | W = width, the step of the lattice, D |
| sim/line.py | a sandwich that is thin on one side and thick on the other, with all eight amplitudes | D1, D2 = the two thicknesses, SOFT = how fast the thickness changes |
| sim/device.py | a whole piece of the sandwich, 640 nm by 240 nm, with six wires and with seven: Schroedinger's equation, then the currents and voltages of the wires | HILL = height of the hills, DZ = the bridge that turns the arrow, GAM = strength of the wires, the size |
| sim/problems.py | the theorems of the notes and the numbers in the answers of the problems | the ranges of the random numbers |
| sim/pack.py | packs the results for the pictures of the film; computes nothing | |
| notes/figs.py | the figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eight problems and their solutions | |

Notation is the one of the notes: d the thickness of the layer, d_c the thickness at which the two levels meet, E_1 the round (s-like) level and H_1 the one with two lobes (p-like), m half of E_1 - H_1, v the speed in the bridge between them, b the growth of the mass with k^2 (M = m + b k^2),
D the common term -D k^2, Q(K) the share of the sphere covered by the needles inside the circle K, C_up and C_down the Chern numbers of the two arrows, y the distance from the edge, lambda_1 > lambda_2 the rates at which the two waves of the street die, W the width of a strip,
alpha the common shift of the two levels in units of m, N the number of wires, p and q numbers of pieces of edge between wires, T_ij the number of lanes from wire j to wire i, L the length of a piece of edge, Lambda the mean way between two inns that nobody has soldered.
The charge of an electron is -e with e > 0. Units inside the programs: eV and Angstrom; the figures are in meV and nm. In the programs B stands for b, M for m and A for hbar v; in the paper of 2006 the letter B is our -b.

The theorems of the notes appear in the comparison, never in the calculation. well.py knows two crystals and contains neither a crossing nor a street; nothing in it is fitted. device.py solves Schroedinger's equation for the electrons between the wires;
it contains no needle, no street, no inn and no ring of resistors.

## What you should see

| Check | Simulation | Theory or laboratory |
|---|---|---|
| thickness at which the two levels meet | 6.08 nm | 6.3 +- 0.1 nm (measured), 6.4 nm (prediction of 2006) |
| share of the sphere from eight amplitudes, largest distance from the two-level formula | 0.04 | 0 |
| jump of that share at d_c | 1.00 | 1 |
| 40 random fields of needles, largest distance from the formula for Q(K) | 1.5e-4 | 0 |
| 200 random crystals, what is left of the equation when the street of the theorem is put in | 3e-15 | 0 |
| energy of the edge line over hbar v k | 0.9997 | 1 |
| the crossing of the two edge lines with the common term, 7.3 nm | 9.74 meV | m D / b = 9.74 meV |
| gap between two edges, W = 100 nm; 180 nm | 1.208; 0.0518 meV | 1.204; 0.0518 meV |
| slope of the energy on a line between thin and thick | 0.312 eV nm | 0.314 eV nm |
| six wires, d = 7.6 nm: current 1-4 meter 2-3; current 1-3 meter 6-5; current 1-2 meter 5-4 | 0.500; 0.333; 0.167 h/e^2 | 1/2; 1/3; 1/6 |
| the same with the common term, d = 7.3 nm, first meter | 0.499 | 1/2 |
| a seventh wire between 2 and 3 that takes no current: meter 2-3; meter 6-5 | 0.855; 0.570 | 6/7; 4/7 |
| 300 random rings of wires, largest distance from the theorem | 3e-15 | 0 |

The two crystals: E. G. Novik et al., Phys. Rev. B 72, 035321 (2005); J. P. Laurenti et al., J. Appl. Phys. 67, 6454 (1990). b, D and the bridge that turns the arrow: M. Koenig et al., J. Phys. Soc. Jpn. 77, 031007 (2008).
The prediction: B. A. Bernevig, T. L. Hughes, S.-C. Zhang, Science 314, 1757 (2006). The measurements: M. Koenig et al., Science 318, 766 (2007); A. Roth et al., Science 325, 294 (2009). Two edges that feel each other: B. Zhou et al., Phys. Rev. Lett. 101, 246807 (2008).
The points in the figure of the long edges were read off Fig. 2C of M. Meyer et al., Sci. Adv. 11, eadz2408 (2025), and the two squares are the devices of 2007.
