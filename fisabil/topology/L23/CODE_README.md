# Lecture 23: Weyl points, single poles in momentum space (code)

One command makes every number, every figure and the written notes, in about three minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/model.py | the crystals: tables of bridges with three momenta; the building of floors and magnets; crystals drawn by lot with or without the film played backwards and a centre; the Chern number of a slice, the flux through every tile of the map, the states of a wall | P = the bridges s, t1, t2, t3 of the building; building(J) = the arrow of the magnet |
| sim/corner.py | a hundred sheets of graphene and a hundred buildings, every bridge changed by lot: is the touching point still there, and where? Matrices drawn by lot: how rare is a small gap? | the number of sheets and crystals (second argument); the sizes of the perturbation |
| sim/taps.py | all touching points of 240 crystals drawn by lot, found once by the flux out of small boxes and once by a walk downhill and the sign of det V; the flux out of a cube that grows; the lines of the curvature from the tap to the drain | the number of crystals of each of the four kinds (second argument) |
| sim/arc.py | the Chern number of every slice; the line on the wall; closed paths round the shadows; the broken crystal of Lecture 22; the fence that breaks while one parameter is turned | J, the energy u on the outermost cell, the list of paths, the range of the mass |
| sim/trip.py | a packet on the wall of a plate in a magnetic field, moved by the Schroedinger equation; the levels of plates of different thickness | L = cells along the ring (field 1/L flux quanta per tile), W = thickness |
| sim/knob.py | the arrow of the magnet is turned up from 0 to 2: places of the points, Hall conductivity of one floor, gap | the list of J |
| sim/problems.py | nine independent tests of the theorems and of the answers of the problems | the ranges of the random numbers |
| sim/pack.py | packs the results for the pictures of the film; computes only the map of the top face of the broken crystal | |
| notes/figs.py | the ten figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: k = (k_x, k_y, k_z) the three momenta, angles, with 0 and 2 pi the same angle; lengths in cells; H(k) the matrix of the crystal, d = (d_x, d_y, d_z) the arrow of two levels;
k_0 the place where they touch, q = k - k_0; V the 3 x 3 matrix of the speeds, d = hbar V q; delta the perturbation; chi = sign of det V the charge of a point, +1 a tap (source of the curvature F), -1 a drain;
C(k_z) the Chern number of the slice at k_z; TR the film played backwards, TR^2 = -1; Pc the centre of symmetry; W the thickness of a plate, Q the length of the arc, l the magnetic length, v the speed on the wall and inside;
s, t1, t2, t3 the bridges of the building (Lecture 18): inside a floor, between the two rooms of a floor, from room 2 to room 1 of the next floor, slanted; J the strength of the magnet, energy -J sigma_z, J > 0 for an arrow that points up;
K the place of the drain on the axis, 2 pi - K the place of the tap.
Energies are in units of t2 = 1, hbar = 1.

The theorems of the notes appear in the comparison, never in the calculation. taps.py finds the points in two ways that know nothing of each other. knob.py adds up the curvature and does not know the triangle. trip.py moves a packet in time and does not know the word arc.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| corner.py: 100 sheets, size 0.03: mean gap that opens | 2.84e-2 | 2.86e-2 |
| corner.py: 100 crystals, size 0.03: points left of 200; mean walk of a point | 200; 0.141 | 200; 0.140 |
| corner.py: matrices by lot with a gap below g: share falls as | g^3 (three numbers), g^2 (two) | g^3, g^2 |
| taps.py: 240 crystals: sum of the charges in every crystal; points on which the two ways differ | 0; 0 | 0; 0 |
| taps.py: 60 crystals with TR and no centre: number of points | multiples of 4, from 8 to 44 | multiples of 4 |
| taps.py: 60 crystals with TR and a centre: number of points | 0 | 0 |
| taps.py: flux out of a cube round the tap; out of a cube that holds the drain too | 1; 0 | 1; 0 |
| arc.py: 8 closed paths: (jumps up) - (jumps down) against the charge inside, differ in | 0 | 0 |
| arc.py: jumps along the quarter that the goat of Lecture 22 walked round | 1 | 1 |
| arc.py: stretch of the parameter on which the gap is closed | -0.31 to 0.39 | one interval |
| trip.py: the way of the electron grows, for every cell of thickness, by | 0.998 to 1.000 | 1 |
| trip.py: time until the packet is home again, in hbar/t2 | 250 | 276 for sharp corners; it cuts four of them |
| knob.py: Hall conductivity of one floor at J = 1, in e^2/h | -0.4195 | -0.4196 |
| knob.py: largest difference over 18 values of J | 0.005 | 0 |
| problems.py: 200 matrices of speeds: flux against the sign of det V, differ in | 0 | 0 |
| problems.py: 200 tilted cones: is there a direction in which both levels rise? against the length of the tilt vector, differ in | 0 | 0 |
| problems.py: states below E = 0.08 at the two points | 1.98e-4 | 1.98e-4 |
| problems.py: a point whose arrow turns twice: charge; after a perturbation | 2; two points of charge 1 | 2; 1 + 1 |
| problems.py: 5 values of J: signs at the eight special points against the number of points, differ in | 0 | 0 |
| problems.py: 24 films of a few floors: Chern number against the number of singular values below J, differ in | 0 | 0 |
| problems.py: Hall vector of 8 crystals from 72 slices, largest difference in e^2/h per cell | 0.06 | 0 |
| problems.py: electrons that one flux quantum takes away from a floor, for the flux 1/12, 1/24, 1/48 in every cell: the slope of the axion angle | 0.367, 0.392, 0.406 | 0.420 for a weak field |
| problems.py: a tap on top of a drain, 40 perturbations: gap with a fourfold rotation; without | below 1e-10; 0.02 to 0.43 | 0; not 0 |

The touching of two levels: J. von Neumann and E. P. Wigner, Phys. Z. 30, 467 (1929); C. Herring, Phys. Rev. 52, 365 (1937). No tap without a drain: H. B. Nielsen and M. Ninomiya, Nucl. Phys. B 185, 20 (1981).
The arc: X. Wan, A. M. Turner, A. Vishwanath and S. Y. Savrasov, Phys. Rev. B 83, 205101 (2011). The fence that breaks: S. Murakami, New J. Phys. 9, 356 (2007). The orbit: A. C. Potter, I. Kimchi and A. Vishwanath, Nat. Commun. 5, 5161 (2014).
The building of floors and magnets: A. A. Burkov and L. Balents, Phys. Rev. Lett. 107, 127205 (2011). States of a wall: M. P. Lopez Sancho and others, J. Phys. F 15, 851 (1985).
