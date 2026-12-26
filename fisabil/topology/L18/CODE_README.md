# Lecture 18: the quantum anomalous Hall effect in the laboratory (code)

One command makes every number, every figure and the written notes, in about ten minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/building.py | the crystal and nothing else: sheets stacked like the floors of a building, the bridges between them, the arrows of the magnet. The matrix of a film, the current to the side in every floor, the Chern number on tiles | P: s, t1, t2, t3 |
| sim/film.py | the whisper between the faces against the number of floors; the bands of 24 floors and where every state lives; the four levels at the centre; the half of each face; the map of the Chern number for every film and every magnet | J8 = strength of the magnet, the numbers of floors |
| sim/bar.py | Hall's experiment without a field: a film with six wires, Schroedinger's equation, what the meters show. The film is made too thin, warmed (a flat film and one with hills), its magnet turned over patch by patch, and a wall put in its middle, 64 times | S, T3, TW = whisper, J0 = magnet, GAM = rate of a wire, the height of the hills, the size L x W |
| sim/pictures.py | solves four of these films again and keeps the waves: where the electrons walk | SEED |
| sim/problems.py | the theorems of the notes and the numbers in the answers of the problems, on random films | the numbers of random films |
| sim/pack.py | packs the results for the pictures of the film; computes nothing | |
| notes/figs.py | the eight figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eight problems and their solutions | |

Notation is the one of the notes: k = (k_x, k_y) the angles of one step to the next house, N the number of floors, room 1 and room 2 the two sheets of a floor, s the strength of the bridge that turns the spin when the electron takes a step (+s in room 1,
-s in room 2), t_1 the weak bridge inside a floor, t_2 the strong bridge between floors, t_3 the slanted bridges inside a floor, r = t_1/t_2, J the strength of the exchange interaction (positive when the arrows of the magnet point up, out of the page),
t_z the whisper between the two faces, C the Chern number, sigma_xx the conductivity of the leak, sigma_xy the Hall conductivity, R the resistance along the film, R_H the Hall resistance, Delta the full gap, U_0 the height of the hills,
p the share of the electrons that come back to their own side at the end of the wall, V_i the voltage of wire i, I the current, T_ij the number of electrons that enter through wire j and leave through wire i.
The charge of an electron is -e with e > 0. Units inside the programs: side of a house = 1, hbar = 1, energies in units of t_2, conductivities in e^2/h, resistances in h/e^2.

The formulas of the notes appear in the comparison, never in the calculation. bar.py knows neither a Chern number nor a street on the border: it solves Schroedinger's equation for electrons that come in through each wire. film.py counts the Chern number
tile by tile and is told neither the two faces nor the whisper.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| whisper over t_2 (1 - r^2) r^N for 8 floors and more | 1.000 | 1 |
| slope of the logarithm of the whisper against N | -0.6933 | ln r = -0.6931 |
| the lone cone of a face, largest distance from s times the length of sin k | 1e-6 | 0 |
| the four levels at the centre, largest distance from +- t_z +- J | below 1e-14 | 0 |
| Hall conductivity of the lower half of the film; of the whole film | -0.500; -1.000 | -1/2; -1 |
| the same with opposite arrows on the two halves, whole film | 0.000 | 0 |
| films that disagree with C = -[sgn(J - t_z) + sgn(J + t_z)]/2, out of 258 | 0 | 0 |
| film with six wires, arrows up: resistance along the film; Hall resistance | below 1e-9; -1.000 | 0; -1 |
| flat film: energy of the jump from the slope of the line, in units of t_2 | 0.19 | half the gap = 0.18 |
| mean share p over 64 walls | 0.54 +- 0.04 | 1/2 |
| all levels of 300 random films, largest distance from the formula | below 1e-13 | 0 |
| the two numbers of the two mirror halves, magnet louder than the whisper | -1.000; 0.000 | -1; 0 |
| exact formula of the whisper for 1 to 12 floors, largest distance | below 1e-14 | 0 |
| magnet on one face only, 13 films, largest size of C | 0.000 | 0 |
| without slanted bridges, C | 0.000 | 0 |
| films with hills whose gap is below Delta - 2 U_0, out of 48 | 0 | 0 |
| resistance above the wall minus resistance below it, median | 2.0000 | 2 |

The idea: R. Yu et al., Science 329, 61 (2010). The first plateau: C.-Z. Chang et al., Science 340, 167 (2013). The wall: I. T. Rosen et al., npj Quantum Materials 2, 69 (2017). A building of floors with two rooms: A. A. Burkov, L. Balents, Phys. Rev. Lett. 107, 127205 (2011).
