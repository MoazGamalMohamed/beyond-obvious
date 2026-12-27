# Lecture 22: three-dimensional insulators and the axion (code)

One command makes every number, every figure and the written notes, in about fifteen minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/model.py | the crystals: tables of bridges that the film played backwards leaves alone; a slice of the cube as a sheet; the places of the packets, the middle between two partners, the eight signs | block(m, b, v, J) = the crystal of the lecture; dice(h, rng, size, centre) = bridges thrown by lot on top of a crystal |
| sim/cube.py | the way from the lower slice k_z = 0 to the upper one k_z = pi: places of the packets, their distance at the two ends of half a turn, the gap; crystals drawn by lot: six answers by two programs, and by eight signs where there is a centre | the number of crystals and the seed (second and third argument) |
| sim/wrap.py | all states in the gap of a block with hard walls, of the same block broken in two, and of a pile of sheets; the share of every cell | N = side of the block in cells (second argument) |
| sim/face.py | the states of a thick crystal on the faces (001), (110), (111) at one energy; the crossings of the fence with the four sides of the field; the energy and the arrow of the resident of the top face | the number of crystals and the seed; the energy |
| sim/splash.py | a wave of the face and an ordinary wave of the same speed run into the same rock V0 exp(-r^2/2R^2); the share that leaves in every direction | V0, R, the size N of the grid (second argument) |
| sim/half.py | a slab with magnets on its outermost cells in a field of phi flux quanta per cell; the electrons of every layer are counted | J = strength of the magnets, the numbers of layers, Q = the fields 1/q |
| sim/problems.py | eleven independent tests of the theorems and of the answers of the problems | the ranges of the random numbers, the numbers of Bi2Se3 |
| sim/pack.py | packs the results for the pictures of the film; computes nothing new | |
| notes/figs.py | the ten figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: k_x, k_y, k_z the three momenta, angles from -pi to pi, lengths in cells; TR the film played backwards, TR^2 = -1; nu(0) and nu(pi) the answers of the lower and the upper slice, 0 (even) or 1 (odd);
nu_0 = nu(0) + nu(pi) the strong number, (nu_0; nu_1 nu_2 nu_3) the four numbers; xi_i = +1 or -1 the sign of one of the eight points; y the place of a packet in its cell, d_0 and d_pi the distance of two partners at the two ends of half a turn;
m, b, v the mass, its growth with the momentum and the speed (Lecture 20); s the arrow of the electron, tau the two shapes, round and two lobes; mu the energy at which we look; z the depth under the face, lambda_1 and lambda_2 how fast the two waves die;
beta the angle of a turn at the rock, Phi the share of the wave per radian; J the strength of a magnet on a face, energy -J s_z, J > 0 for an arrow that points up; phi the flux per cell in units of h/e;
n_top and n_bottom the change of the number of electrons per cell on the two halves of the slab; theta the axion angle; alpha the fine-structure constant.
Energies are in units of b = 1, hbar = 1, v = 1.6 b, except for the numbers of real crystals in problems.py (eV, nm).

The theorems of the notes appear in the comparison, never in the calculation. half.py adds up electrons and does not know the Chern number or the number one half. splash.py moves a wave in time and does not know an angle.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| cube.py: answers of the lower and the upper slice of the crystal of the lecture; smallest gap on the way | 1, 0; 3.2 b | 1, 0; 3.2 b |
| cube.py: 100 crystals with an open gap: crystals that break the rule lower + upper = left + right = front + back; crystals on which two programs differ | 0; 0 | 0; 0 |
| cube.py: 98 crystals with a centre: eight signs against six answers, differ in | 0 | 0 |
| cube.py: 76 crystals whose gap closes at separate points: the rule is broken in | 58 | (Lecture 23) |
| wrap.py: share of the outermost cells in the states of the gap: strong, broken in two | 0.994, 0.991 | close to 1 |
| wrap.py: pile of sheets: brightness of the four sides, of top and bottom (mean = 1) | 3.04; 0.00 | bright; 0 |
| face.py: 360 sides of a field: sides whose crossings disagree with the signs | 0 | 0 |
| face.py: energy of the resident against v (sin^2 k_x + sin^2 k_y)^(1/2), largest difference in b | 1e-4 | 0 |
| face.py: arrow of the resident against the momentum turned a quarter clockwise, largest difference | 4e-4 | 0 |
| splash.py: weak rock against the Born formula, largest difference over the largest value: face, ordinary | 0.04, 0.02 | 0 |
| splash.py: strong rock, share per radian straight back: face, ordinary | 1.3e-7, 1.8e-2 | 0, not 0 |
| half.py: electrons per flux quantum on the top and the bottom, magnets outwards | -0.4998, +0.4998 | -1/2, +1/2 |
| half.py: the same crystal with an ordinary inside (m = 3b/2) | 0.0000 | 0 |
| problems.py: Chern number of 72 slices between the lower and the upper one, largest | 6e-16 | 0 |
| problems.py: 24 crystals described by other steps: strong numbers that changed | 0 | 0 |
| problems.py: 28 crystals, top magnet turned over: change of the Chern number odd exactly for strong crystals, exceptions | 0 | 0 |
| problems.py: amplitude straight back from a rough face, all orders; elsewhere; with magnetic dirt | 5e-16; 2e-2; 2e-2 | 0; not 0; not 0 |
| problems.py: signs: strong patterns out of 256, patterns of each of the 16 kinds | 128, 16 | 128, 16 |
| problems.py: Bi2Se3, mean depth of the resident, lattice and formula | 0.847 nm, 0.847 nm | equal |
| problems.py: Hall conductivity of one face at mu = 2J, in e^2/h, without sign | 0.2500 | 1/4 |
| problems.py: angle of the light behind a film of 58 nm, one half on each face, in units of alpha | 1.0000 | 1 |

The four numbers: L. Fu, C. L. Kane and E. J. Mele, Phys. Rev. Lett. 98, 106803 (2007); J. E. Moore and L. Balents, Phys. Rev. B 75, 121306 (2007); R. Roy, Phys. Rev. B 79, 195322 (2009). The eight signs: L. Fu and C. L. Kane, Phys. Rev. B 76, 045302 (2007).
The half and the angle: X.-L. Qi, T. L. Hughes and S.-C. Zhang, Phys. Rev. B 78, 195424 (2008). The crystal near its centre: H. Zhang et al., Nature Physics 5, 438 (2009).
States of a thick crystal: M. P. Lopez Sancho, J. M. Lopez Sancho and J. Rubio, J. Phys. F 15, 851 (1985). A wave moved in time: G. Strang, SIAM J. Numer. Anal. 5, 506 (1968).
