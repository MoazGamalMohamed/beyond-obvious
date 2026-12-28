# Lecture 25: two halves of an electron, the Kitaev chain (code)

One command makes every number, every figure and the written notes, in a few minutes on an ordinary computer:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/cooper.py | two electrons that attract each other weakly, above a full sea and in empty space; then the gap of all pairs together, also at temperature | G = the list of N0 V |
| sim/core.py | the free energy of the pairs, at rest and with a common momentum: the two constants of the equations of Ginzburg and Landau, and the size of the core of a vortex | W = the upper end of the energies, the list qs of momenta |
| sim/grain.py | a piece of metal with a fixed number of electrons, solved with all its states: the extra energy of the odd electron | the attraction g, the number of places |
| sim/lead.py | the extra free energy of the lonely electron in the lead crystal of Paris at every temperature | D0, TC, VOL = gap, critical temperature, volume |
| sim/measured.json | points read off the printed curves of Fig. 4 of S. Vlaic and others (2017) | |
| sim/model.py | a chain of rooms beside a bank of pairs, written twice: all 2^N occupations, and the matrix of electrons and holes | the arguments mu, t, D, U |
| sim/dots.py | two rooms with a bridge and a bank between them: lowest even and lowest odd energy for all heights of the rooms | the three pairs (t, D) |
| sim/knob.py | three rooms, the middle one on a superconductor: what makes the bridge and the bank equal | ls, lr = the two links; Dm = the gap of the middle room |
| sim/peak.py | the conductance at both rooms, from the matrix of the whole device | T, GAM, KT = bridge and bank, width of the contact, temperature |
| sim/chain.py | twelve rooms with random heights and all their 4096 states; the same with a push between neighbours | N, W = length, width of the random heights; U |
| sim/ring.py | the chain closed to a ring, with and without half a flux quantum in its hole | N, the list mu |
| sim/wire.py | a semiconductor wire on a superconductor in a magnetic field, touched by a wire at each end | ALPHA, GAP, L, GF = spin-orbit strength, gap, length, g factor; MU, SMOOTH, WIDE, SHARP = height of the sea and shape of the two ends |
| sim/josephson.py | two superconductors joined by a weak bridge: rings of 4 to 10 rooms with all their states, two open chains of 14 rooms, and an ordinary junction of 400 rooms whose phase turns in time | N, mu, tw, U = rooms, height of the sea, weak bridge, push; the lists of turning speeds om |
| sim/problems.py | independent tests of the theorems and of the answers of the problems | the ranges of the random numbers |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the ten figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: epsilon the height of a place above the sea of electrons, Delta the strength of the bank, E = sqrt(epsilon^2 + Delta^2) the excitation energy of a lonely electron; N0 the number of places per energy and arrow at the surface of the sea, V the attraction, w the width of the layer in which it acts, E_b the binding energy of a pair; xi_0 = hbar v / (pi Delta) the size of a pair;
mu_j what an electron gains when it lives in room j, t the bridge between neighbours, D (in the notes Delta) the bank between neighbours, U the push between neighbours; a_j and b_j the two halves of room j, c_j = (a_j + i b_j) / 2; r = mu / 2t;
in knob.py eps_m and Delta_m the height and the gap of the middle room, l_s and l_r (in the notes lambda_s and lambda_r) the links that keep and turn the arrow; in peak.py Gam the width of a contact; in wire.py Z = g mu_B B / 2 the energy of the arrow in the field, alpha the spin-orbit strength; in josephson.py phi the difference between the phases of the two banks, t_w (tw in the program) the weak bridge, delta the lowest energy of an electron in the ordinary junction, om the speed at which phi turns, P the probability of a jump.
Energies are in units of t = 1 if nothing else is said, hbar = 1.

The theorems of the notes appear in the comparison, never in the calculation. grain.py knows a fixed number of electrons and no gap. dots.py and chain.py know the full matrix of all occupations and no halves. peak.py and wire.py compute the reflection of an electron from the matrix of the whole device and do not know what is at its end. josephson.py turns the phase of one bank and follows the lowest states; it knows neither half the angle nor the formula of the jump.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| cooper.py: binding energy at N0 V = 0.2, in units of w | 9.08e-05 | 9.08e-05 |
| problems.py: smallest N0 V that binds two electrons without a sea | 1.0000 | 1 |
| cooper.py: gap at zero temperature over k_B T_c for a weak attraction | 1.764 | 1.764 |
| core.py: constant of the momentum term; of the fourth power | 0.0178; 0.107 | 0.0178; 0.107 |
| core.py: length X of the equations of Ginzburg and Landau over xi_0 | 0.739 | 0.739 |
| grain.py: extra energy of the odd electron, strong attraction, in units of the level distance | 4.73 | 4.61 (mean field) |
| grain.py: the same without attraction | 0 | 0 |
| dots.py: two rooms: largest distance from the formula of the even and odd energies | below 1e-14 | 0 |
| knob.py: bridge over its formula for weaker and weaker links | 0.9949, 0.9987, 0.9997, 0.9999 | 1 |
| knob.py: height of the middle room at which bridge and bank are equal: their difference | 1e-8 | 0 |
| peak.py: height at zero voltage and zero temperature, contacts of width 10, 4, 1, 0.1 micro eV, in e^2/h | 1.917, 1.986, 1.999, 2.000 | 2 |
| peak.py: both rooms moved by 6, 12, 18, 24, 30 micro eV: place of the peak | 1.42, 4.97, 9.64, 14.84, 20.31 | 1.42, 4.97, 9.63, 14.83, 20.31 |
| chain.py: even minus odd energy, twelve random rooms round mu = 0.8 t, all states against the halves | 2e-13 | 0 |
| chain.py: largest change of the electrons in one room between even and odd: mu = 0.8 t; mu = 3 t | 4e-5; 0.18 | 0; not small |
| chain.py: clean chain of twelve rooms at mu = 0.8 t | 2.82e-5 | 2.82e-5 |
| ring.py: heights mu of the sea for which the lowest state is odd, no flux | all with abs(mu) < 2t | abs(mu) < 2t |
| ring.py: rings with random rooms: odd exactly when the determinant is negative | 60 of 60 | 60 |
| wire.py: energy of the arrow at which the gap closes, in meV | 1.52 | 1.52 |
| wire.py: conductance at zero voltage in e^2/h, left end and right end: at 0.97 T; at 1.35 T | 1.65, 0.13; 1.95, 1.96 | false witness; both ends 2 |
| lead.py: ratio of the theory's energy to the voltage of the microscope (the only fitted number) | 0.078 | |
| josephson.py: two open chains joined by a weak bridge, lowest energy at phi = 0 in units of the bridge | 0.9375 | 0.9375 |
| josephson.py: even energy after one turn minus odd energy before it, rings of 4, 6, 8, 10 rooms, strong bridge | 3e-2, 4e-3, 2e-4, 6e-5 | 0 for a long chain |
| josephson.py: probability of a jump, delta = 0.22 Delta, for hbar om = 0.12, 0.3, 0.6 Delta | 0.080, 0.362, 0.599 | 0.074, 0.354, 0.595 |
| problems.py: first step of Shapiro when only single electrons cross | missing | missing |

The pairs: L. N. Cooper, Phys. Rev. 104, 1189 (1956); J. Bardeen, L. N. Cooper, J. R. Schrieffer, Phys. Rev. 108, 1175 (1957). The equations near the critical temperature: L. P. Gor'kov, Sov. Phys. JETP 9, 1364 (1959). The odd electron: S. Vlaic and others, Nature Communications 8, 14549 (2017).
The chain: A. Y. Kitaev, Phys.-Usp. 44, 131 (2001). The peak of height 2 e^2/h: K. T. Law, P. A. Lee, T. K. Ng, Phys. Rev. Lett. 103, 237001 (2009). The current through a weak bridge: B. D. Josephson, Phys. Lett. 1, 251 (1962); S. Shapiro, Phys. Rev. Lett. 11, 80 (1963); its false copy: M. C. Dartiailh and others, Nature Communications 12, 78 (2021). The wire: R. M. Lutchyn, J. D. Sau, S. Das Sarma, Phys. Rev. Lett. 105, 077001 (2010); Y. Oreg, G. Refael, F. von Oppen, Phys. Rev. Lett. 105, 177002 (2010).
Two and three rooms: T. Dvir and others, Nature 614, 445 (2023); C.-X. Liu and others, Phys. Rev. Lett. 129, 267701 (2022); S. L. D. ten Haaf and others, Nature 641, 890 (2025).
