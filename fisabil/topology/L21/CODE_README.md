# Lecture 21: even or odd? (code)

One command makes every number, every figure and the written notes, in about ten minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/model.py | the crystals: tables of bridges that the film played backwards leaves alone, the cut sheet, and the ways of counting | sandwich(m, b, v, bia, rashba, lam) = the sandwich of Lecture 20 on a lattice, its bridges that turn the arrow; chance() = a crystal drawn by lot; stack() = sheets on top of each other |
| sim/flow.py | the places of the two packets of a cell for every k_x, the middle between them, the ramp of width w that turns places into energies, the border of the cut sheet; two sheets with a bridge c | odd(), even_(), twin(c, t) = the crystals, w |
| sim/four.py | two hundred crystals drawn by lot; four programs that share only the crystal say odd or even, and a fifth one where there is a centre of symmetry | the number of crystals and the seed (second and third argument) |
| sim/flux.py | a dirty sheet, rolled into a tube, with a flux phi through its hole from 0 to half a quantum h/e | N, W = size of the tube in cells, U = height of the dirt, mu = the energy at which we count |
| sim/signs.py | the four signs: the sandwich for m from 2 to -10, the HgTe wells of 5.5 and 7.3 nm, and the map of m against the strength lambda of the bridges that break the centre | the lists of m and lambda |
| sim/problems.py | eleven independent tests of the theorems and of the answers of the problems | the ranges of the random numbers |
| sim/points.json | the lowest conductance of one sheet and of two sheets at every temperature, read off the printed Fig. 1 of Z. Fei et al., Nature Physics 13, 677 (2017); sim/fei.py is the program that read them and needs that printed figure, which is not ours to share | |
| sim/pack.py | packs the results for the pictures of the film; computes nothing | |
| notes/figs.py | the seven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, nine problems and their solutions | |

Notation is the one of the notes: k_x the momentum along the border and k_y the momentum across the sheet (k2 and k1 in the programs), y the place across the sheet, all lengths in cells, all momenta as angles; T the film played backwards, T^2 = -1;
nu the answer, 0 (even) or 1 (odd); N the number of times the lines of the border cross the energy mu between k_x = 0 and pi, N' the number of packets met between the two momenta on the way from the start to the end;
Wcal(k_x) the Wilson loop, whose eigenvalues are exp(2 pi i y_j); w the table of the filled states against their films, Pf its Pfaffian; w (as a length) the width of the ramp; c the bridge between two sheets, 2 |delta| the opening that it makes;
m, b, v the mass, its growth with the momentum and the speed of Lecture 20; Delta the gap; xi = +1 (round) or -1 (two lobes) the parity of a pair; phi the flux in units of h/e.
Energies are in units of b, except for the HgTe wells (meV).

The theorems of the notes appear in the comparison, never in the calculation. The five programs in four.py know the table of bridges and nothing else: no answer is passed from one to another, and none of them knows how the crystal was made.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| flow.py: distance between two partners at k_x = 0 and pi, largest | 2e-15 | 0 |
| flow.py: nu of the two crystals, by counting, then by the middle | 1, 0, then 1, 0 | equal |
| four.py: 100 crystals without a centre: crystals on which four programs differ | 0 (41 odd, 59 even) | 0 |
| four.py: 100 crystals with a centre: crystals on which five programs differ | 0 (56 odd, 44 even) | 0 |
| flux.py: levels of the end of the dirty tube that pass mu: odd crystal, even crystal, two sheets | 1, 0, 0 | 1, 0, 0 |
| signs.py: values of m/b at which the gap closes | 0, -4, -8 | 0, -4, -8 |
| signs.py: places of the map with an open gap on which two programs differ | 0 of 3526 | 0 |
| signs.py: HgTe, 5.5 nm; 7.3 nm: signs, nu | - - - -, 0; + - - -, 1 | product +1; -1 |
| problems.py: twenty counts N on the border of each crystal, odd or even: odd crystal, even crystal, two sheets | odd; even; even | odd; even; even |
| problems.py: bridge between a state and its own film, largest | 2e-16 | 0 |
| problems.py: opening over c for c = 0.01 | 1.941 | 1.941 |
| problems.py: places of the packets on a ring of 60 cells against the Wilson loop, largest distance | 1.5e-4 cell | 0 |
| problems.py: the two sides of the formula with the two tables; with the two Pfaffians | 7e-15; 4e-15 | 0 |
| problems.py: exp(2 pi i y) against the product of two parities | 2e-15 | 0 |
| problems.py: random turns of the clocks: products of the four signs that changed, out of 25 | 0 | 0 |
| problems.py: two even sheets with a bridge t sigma_z, nu at t = 0.55 b; 0.65 b | 0; 1 | 0; 1 |

The invariant: C. L. Kane and E. J. Mele, Phys. Rev. Lett. 95, 146802 (2005). The formula with Pfaffians: L. Fu and C. L. Kane, Phys. Rev. B 74, 195312 (2006). The four signs: L. Fu and C. L. Kane, Phys. Rev. B 76, 045302 (2007).
Counting with the jumping line: A. A. Soluyanov and D. Vanderbilt, Phys. Rev. B 83, 235401 (2011). Whole numbers on tiles: T. Fukui and Y. Hatsugai, J. Phys. Soc. Jpn. 76, 053702 (2007). The ramp: L. Fidkowski, T. S. Jackson and I. Klich, Phys. Rev. Lett. 107, 036601 (2011).
Energies on a line of the map that stay closed over a range: S. Murakami et al., Phys. Rev. B 76, 205304 (2007); J. Ahn and B.-J. Yang, Phys. Rev. Lett. 118, 156401 (2017).
