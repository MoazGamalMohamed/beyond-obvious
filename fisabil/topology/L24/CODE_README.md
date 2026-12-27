# Lecture 24: the chiral anomaly, a pipe at the bottom of the sea (code)

One command makes every number, every figure and the written notes, in 14 minutes on four processor cores that were drawing a film at the same time:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/model.py | the crystal: the building of floors and magnets as a table of bridges, its touching points, and the same crystal in a magnetic field (a phase on every bridge) | P = the bridges s, t1, t2, t3 |
| sim/ladder.py | the levels of the whole crystal in a field along the line that joins the two Weyl points | J = the strength of the magnet; q = the list of fluxes 1/q |
| sim/pump.py | an electric field pushes every filled state of the crystal by the equation of Schroedinger, and the electrons above and below the sea are counted near each point | the list jobs: flux 1/q, push F, length of the run |
| sim/sphere.py | a ball of electrons round one point in weak fields; every point of its surface is moved by the two laws of the packet | B, E, the angle between them, the radius k_F, the hand |
| sim/balance.py | pump against leak: the equation of Boltzmann on two surfaces as one system of linear equations | mu, tau_chi / tau, the list of B |
| sim/glass.py | the width of the glass (density of states of a point) in every field, with a fixed number of electrons | T, the list of B |
| sim/wire.py | the conductance of a piece of the crystal with impurities, from the formula of Landauer and Buettiker, floor by floor | L, NZ = size; W_SMOOTH, W_SHARP = strength of the impurities; the number of samples |
| sim/jet.py | Ohm's law on a plate of an ordinary metal with two pairs of contacts, and the squeeze test for three measured crystals | A, W, D, LV = the plate; the list turn = omega_c tau |
| sim/measured.json | points read off the printed curves of S. Liang and others (2018): bismuth, Na3Bi, GdPtBi, and their calibration curves | |
| sim/problems.py | independent tests of the theorems and of the answers of the problems | the ranges of the random numbers |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the ten figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, ten problems and their solutions | |

Notation is the one of the notes: k = (k_x, k_y, k_z) the three momenta, angles; lengths in cells; the charge of the electron is -e; B the magnetic field along +z, l the magnetic length, phi = 1/q the flux through one cell in units of h/e;
E (in the notes a script letter) the electric field; chi the hand of a point: +1 a tap of Berry curvature, -1 a drain; K the place of the drain on the axis, -K the place of the tap; v_z the speed at the points along the axis;
n the number of electrons per volume; mu the height of the sea above the points, Delta mu the difference between the two glasses, g the width of the glass; tau the time between two collisions, tau_chi the time of leaking from one point to the other;
sigma_chi the extra conductivity, sigma_SS its formula in a weak field; N_phi the number of flux quanta through the wire, eta the strength of the sharp impurities (rms energy of a room);
sigma_par and sigma_perp the conductivities along the field and across it, u = sigma_par / sigma_perp, omega_c tau the angle that an electron turns between two collisions; R_m and R_e what the voltmeters on the middle line and on the edge read, divided by the current.
Energies are in units of t2 = 1, hbar = 1.

The theorems of the notes appear in the comparison, never in the calculation. ladder.py, pump.py and wire.py know a table of bridges and nothing else: no Weyl equation, no hands, no anomaly. sphere.py knows only the two laws of the packet. jet.py knows Ohm's law.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| ladder.py: slope of the lone level when the flux goes to zero | 0.4841 | 0.4841 |
| ladder.py: first turning level against its formula, flux to zero | 1.000 | 1 |
| ladder.py: filled levels per cell at flux 1/24: slices with C = 0; with C = -1 | 2.0000; 1.9583 | 2; 2 - 1/24 |
| problems.py: 60 matrices of speeds drawn by lot: lone levels that run against the formula | 0 | 0 |
| pump.py: electrons above the sea, divided by the law, five runs | 0.999 to 1.000 | 1 |
| pump.py: the same with crossed fields | 0.003 | 0 |
| problems.py: share that jumps between two turning levels, N = 1, E = 4 v B | 0.2079 | 0.2079 |
| sphere.py: eight balls (size, angle, hand): largest difference from the law | below 1e-6 | 0 |
| balance.py: sigma_chi / sigma_SS at tau_chi = 50 tau; at 4000 tau | 0.985; 1.000 | 0.985; 1 |
| glass.py: extra conductivity above 1.7 B_Q, divided by the formula of the strong field | 1.000 | 1 |
| problems.py: current of the lone level without a push, largest value | below 1e-16 | 0 |
| wire.py: clean wire, N_phi = 10, in e^2/h | 10.000 | 10 |
| wire.py: smooth impurities, N_phi = 10 | 9.96 | 10 |
| wire.py: sharp impurities, N_phi = 1; 10 | 0.77; 4.5 | 0.84; 5.1 (first order in the impurities) |
| jet.py: omega_c tau = 3: R_m; R_e, ordinary metal of constant resistivity | 4.59; 0.169 | 4.59; 0.169 |
| jet.py: what is left of the resistivity at the highest field: bismuth; Na3Bi; GdPtBi | above 1; 0.09; 0.39 | authors for Na3Bi: 0.092 at 10 T |
| problems.py: two lanes with leakage between a hot and a cold end: heat over charge, in (k_B/e)^2 | 3.290 | pi^2/3 = 3.290 (Wiedemann and Franz) |
| problems.py: width of the neutral pion from the anomaly, in eV | 7.75 | 7.76 (Bernstein and Holstein), measured 7.80 +- 0.12 |

The pipe: H. B. Nielsen and M. Ninomiya, Phys. Lett. B 130, 389 (1983). Weak fields: D. T. Son and B. Z. Spivak, Phys. Rev. B 88, 104412 (2013). The pion: S. L. Adler, Phys. Rev. 177, 2426 (1969); J. S. Bell and R. Jackiw, Nuovo Cimento A 60, 47 (1969); I. Larin and others, Science 368, 506 (2020).
The falling resistance: J. Xiong and others, Science 350, 413 (2015). The squeeze test: S. Liang and others, Phys. Rev. X 8, 031002 (2018). Conductance floor by floor: M. P. Lopez Sancho and others, J. Phys. F 15, 851 (1985).
