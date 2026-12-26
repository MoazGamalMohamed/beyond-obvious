# Lecture 15: Dirac electrons in graphene (code)

One command makes every number, every figure and the written notes, in a few minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/honey.py | the places of the atoms and the three bridges; everything else starts here | B_NM = length of a bridge, T_EV = its strength |
| sim/cones.py | the zeros of h on the whole cake of momenta, the slope around a tip, the mass that a turning electron shows, the number of seats | the range of the third bridge, the list of electron numbers |
| sim/packets.py | three pushes on the honeycomb and on gallium arsenide: Schroedinger's equation in time | Q = the pushes; T = time; .067 = mass of the ordinary electron |
| sim/wall.py | the share that passes a wall, at every angle, from the bridges; the cone's formula beside it; films of three packets | height, width and energy in the first lines of the parts |
| sim/border.py | two sheets with opposite mass: energies on the line between them, width of the state, two packets that leave | the list of m |
| sim/loops.py | the phase of a state carried around a loop; the turns of h on every tile of the cake | the loops, the masses, the strengths of the bridges |
| sim/steps.py | the honeycomb in a magnetic field: a clock angle on every bridge, energies, counting, Chern numbers | the list of fields; m of the last part |
| sim/halves.py | the share of each tip in the Chern number; the crystal of Lecture 7 at the moment of its jump; the curve of Lecture 1 through zero | the lists of m |
| sim/light.py | the share of the light that one sheet swallows, by summing the allowed jumps | the colours, t |
| sim/pictures.py | lines and maps for the figures | |
| notes/figs.py | the eleven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: b the length of a bridge, t its strength (the hop is -t), a_1 and a_2 the two steps of the lattice, k_1 = k.a_1 and k_2 = k.a_2, h = t_1 + t_2 exp(i k_1) + t_3 exp(i k_2) the arrow of the bridges, E = +-|h|,
K and K' the two tips, q the distance from a tip, theta its direction, v = 3 b t / 2 hbar the speed, m half the difference between the two atoms (an energy), M = |m| / v^2 the mass, M_c the cyclotron mass, n_s electrons per area,
phi the flux of one house in quanta, n electrons in every house for one spin, C the Chern number, F the curvature of the lower surface, alpha the fine-structure constant, A the share of the light that is swallowed.
Units inside the programs: b = t = hbar = 1; honey.py turns them into nanometres, electron volts and tesla.

The formulas of the notes appear in the comparison, never in the calculation. The programs know the places of the atoms and the bridges. packets.py, wall.py and border.py solve Schroedinger's equation on the lattice and know no cone.
loops.py and halves.py multiply overlaps of neighbouring states. steps.py puts an angle on every bridge and diagonalizes. light.py counts jumps between the two energies.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| place of the tips for 0 < t_3 < 2t, largest difference from the triangle rule | 2e-11 | 0 |
| opening beyond t_3 = 2t, largest difference from 2 (t_3 - 2t) | 1e-15 | 0 |
| slope of E at q b = 0.02, all directions, in units of b t | 1.492 ... 1.507 | 1.5 |
| cyclotron mass at 1, 2, 4, 7 x 10^12 electrons per cm^2, in electron masses | 0.0211, 0.0299, 0.0423, 0.0561 | 0.0211, 0.0299, 0.0423, 0.0559 |
| speed of three packets on the honeycomb, pushes 1 : 2 : 3, in 10^5 m/s | 9.28, 9.34, 9.22 | one speed, v = 9.7 for a push near zero |
| the same pushes on gallium arsenide, in 10^5 m/s | 3.64, 7.19, 10.6 | grows with the push |
| share that passes a wall of 0.2 eV and 100 nm at 0, 10, 20, 30 degrees, electron of 0.08 eV | 1, 0.996, 0.882, 0.523 | 1, 0.997, 0.900, 0.537 |
| head-on, walls of 0.1 ... 0.4 eV and 5 ... 100 nm, smallest share | 0.9997 | 1 |
| the same walls for an ordinary electron, smallest share | 1e-65 | falls exponentially with the width |
| Berry phase around one tip; around both | pi; 0 | pi; 0 |
| Berry phase when the atoms differ, five loops, largest difference from pi (1 - m / E) | 0.008 | 0 |
| turns of h over all tiles of the cake, six sets of bridges | one +1, one -1, sum 0 | sum 0 |
| E_1 ... E_4 at 10 tesla, in eV | 0.1114, 0.1575, 0.1929, 0.2227 | 0.1114, 0.1575, 0.1929, 0.2228 |
| slope of the states below each gap with the flux | -5, -3, -1, 1, 3, 5 | 2N + 1 and its mirror |
| the step at zero lives on one kind of atoms only, share | 1.000 | 1 |
| share of the first valley for m = 0.4, 0.2, 0.1, 0.05, 0.025 t, then m to 0 | 0.349, 0.422, 0.460, 0.480, 0.490, 0.5000 | 1/2 at the end |
| crystal of Lecture 7 at its two jumps, without the tile at the tip | -0.5005, 0.5005 | -1/2, 1/2 |
| integral of Lecture 1 for the curve through zero | 0.5 | 1/2 |
| two streets on a border: speeds in units of b t / hbar | -1.500, 1.500 | -1.5, 1.5 |
| their energy at q_x = 0 for m = 0.05, 0.1, 0.2 t, in units of t | 0.00125, 0.00499, 0.0198 | sqrt(1 + m^2) - 1 |
| swallowed light at 0.3 and 1 eV | 2.295 %, 2.321 % | 2.295 %, 2.321 % (pi alpha = 2.293 %) |

Formula for the tiles: Fukui, Hatsugai, Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005). Wall: Katsnelson, Novoselov, Geim, Nature Phys. 2, 620 (2006).
