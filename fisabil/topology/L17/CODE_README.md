# Lecture 17: the anomalous velocity, from magnets to altermagnets (code)

One command makes every number, every figure and the written notes, in a few minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/sheet.py | the two sheets that the other programs use: atoms, bridges, the arrows of the magnet, the bridge that turns a spin. Energies, states and curvature from the matrix H(k) | the default strengths t, J, s of sheet 1 and t, t1, t2, J, s of sheet 2 |
| sim/packet.py | one electron in real time: a packet is pushed along x, released, pushed again; how far does it move to the side? The strip between two roads, from the states alone; the same race with five pushes | par: J, s, the width W, the push F, the times when we push |
| sim/sea.py | the Hall conductivity of a sea of electrons in three ways: the sum of the curvature, every electron pushed in Schroedinger's equation, the phase of a walk round the coast. A nearly full band; the two knobs J and s; the arrow of the magnet turned over | the numbers of electrons per house, the grid |
| sim/guards.py | the altermagnet, the ordinary antiferromagnet and the ferromagnet: the two seas, the flower, the Hall conductivity for every direction of the arrows and for every Fermi level | t1, t2 (equal bridges give the ordinary antiferromagnet), J, s, the Fermi level mu |
| sim/pack.py | packs the results for the pictures of the film | |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eight problems and their solutions | |

Notation is the one of the notes: k = (k_x, k_y) the angles of one step to the next house, hbar k the crystal momentum, E the energy of a band, F the push (a force on the electron along +x), cal F the Berry curvature, cal A the Berry connection,
Delta y the shift to the side, v_y the velocity to the side, sigma_H the Hall conductivity (positive when the electrons drift to the left of the push), E_F the Fermi level, C the Chern number, gamma the phase of a walk round the coast,
sigma = (sigma_x, sigma_y, sigma_z) the matrices of Pauli, J the strength of the exchange interaction, M the direction of the arrows in sheet 1, s the strength of the bridge that turns a spin, n = (n_x, n_y, n_z) the Neel vector
(the direction of the first arrow in sheet 2; the second is opposite), t_1 and t_2 the strong and the weak bridge, theta the lean of the arrows from the normal and phi its direction in the sheet.
Units inside the programs: side of a house = 1, hbar = 1, energies in units of t (sheet 1) and of t_1 (sheet 2).

The formulas of the notes appear in the comparison, never in the calculation. packet.py solves Schroedinger's equation on 768 x 320 houses and is told neither the slope of the energy nor the curvature. In sea.py the accountant who pushes the electrons
does not know the curvature, and the one who walks round the coast does not know what is inside. guards.py is told no symmetry: the zeros come out by themselves.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| shift to the side, arrow of the magnet up; down | -3.106; 3.106 | -3.106; 3.106 |
| shift to the side while nobody pushes | 3e-5 | 0 |
| shift without the bridge that turns a spin | 0.000 | 0 |
| shift with a push 4 and 16 times as strong | -3.105, -3.055 | -3.106, -3.107 |
| sigma_H in units of e^2/h at 0.2 electrons per house, by pushing and from the coast | -0.1640, -0.1642 | -0.1642 |
| sigma_H at 1.0 electron per house, by pushing | 0.322 | 0.323 |
| sigma_H with J = 0, and with s = 0, largest value | below 1e-12 | 0 |
| curvature of the crystal in the middle of the torus | -0.500 | -0.500 |
| sum over a band that lacks 0.1 electrons, minus what its coast says | 1.0000 | 1 |
| electrons per house of each spin in the altermagnet | 0.0821, 0.0821 | equal |
| curvature at 0.3 from the middle, along k_x and along k_y, arrows leaning by 55 degrees | -0.503, 1.921 | -0.518, 1.991 |
| sigma_H of the leaning altermagnet, sum and coasts | 0.0538, 0.0538 | equal |
| sigma_H when the arrows lean towards the diagonal | below 1e-12 | 0 |
| sigma_H of the ordinary antiferromagnet, largest value over all directions | below 1e-12 | 0 |

The anomalous velocity: Karplus, Luttinger, Phys. Rev. 95, 1154 (1954). The coast: Haldane, Phys. Rev. Lett. 93, 206602 (2004). The altermagnets: Smejkal, Sinova, Jungwirth, Phys. Rev. X 12, 031042 (2022).
