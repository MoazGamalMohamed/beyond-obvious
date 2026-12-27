# Lecture 19: Kramers pairs and the helical edge (code)

One command makes every number, every figure and the written notes, in about a quarter of an hour on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/sheet.py | the sheet and nothing else: a honeycomb of atoms, two amplitudes on every atom (arrow up, arrow down), bridges, shortcuts, hills, a magnet, the film played backwards, and Schroedinger's equation in time | the arguments of matrix(): s2 (t' in the notes), m, s, hills, magnet |
| sim/pairs.py | Kramers' theorem on 40 random islands, with and without a magnet; several electrons that repel one another on five atoms | the shape and the size of the islands, J |
| sim/copies.py | the Chern number of each copy against m, and Hall's experiment without a magnet: one flux quantum through a tube, the electrons counted by their arrow | s2, m, s |
| sim/strip.py | the energies of a strip, the two lines of a border, and what opens a gap between them | ROWS, s, J |
| sim/walk.py | electrons that walk on the border in real time: round an island, past a bite with hills, into a magnet | the size of the piece, the hills, J |
| sim/road.py | the share that crosses a spoiled piece of an endless strip: hills, magnets of every direction, one to four sheets over one another | U_0 = height of the hills, J, the lengths |
| sim/problems.py | the theorems of the notes and the numbers in the answers of the problems | the numbers of random islands |
| sim/pack.py | packs the results for the pictures of the film; computes nothing | |
| notes/figs.py | the figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, eight problems and their solutions | |

Notation is the one of the notes: an electron has the amplitudes a (arrow up) and b (arrow down) on every atom, and the film played backwards is T(a, b) = (-b*, a*). t = 1 is the bridge between neighbours (our unit of energy), t' the shortcut between next neighbours,
m half the difference of the energies of the two atoms of a house, s the strength of the bridges that turn the arrow, J the strength of the magnet, theta its angle from the axis of the arrows, w the overlap of the two states of a pair,
v the speed on the border (energy per turn of the clock from one house to the next), l the number of houses under the magnet, U_0 the height of the hills, C_up and C_down the Chern numbers of the two copies, r the amplitudes that return and t those that cross
(the letter t with arguments, never the bridge, which is the unit 1), T the share that crosses, L the length of the road, lambda the mean way between two lane changes, G_0 = e^2/h.
The charge of an electron is -e with e > 0. Units inside the programs: length of a bridge = 1, hbar = 1, energies in units of the bridge.

The theorems of the notes appear in the comparison, never in the calculation. sheet.py knows atoms, bridges, hills and a magnet; it contains neither a Chern number nor a pair nor a lane. road.py solves Schroedinger's equation for a strip without ends,
walk.py follows a wave in time, copies.py counts the Chern number tile by tile.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| 40 islands, largest distance inside a pair of levels | 7e-15 | 0 |
| the same islands for an electron without an arrow, smallest distance between two levels | 1e-3 | not zero |
| electrons that repel one another, odd number, largest distance inside a pair | below 1e-13 | 0 |
| Chern number of each copy, 39 values of m, how many disagree with the theorem | 0 | 0 |
| one flux quantum through the tube: electrons that crossed, arrow up; arrow down | +1.000; -1.000 | +1; -1 |
| charge that crossed, without and with turning bridges | below 1e-11 | 0 |
| the two lines of a border at k = pi, largest distance for s from 0 to 0.3 | below 1e-15 | 0 |
| gap of the sheet against s, largest distance from 6 sqrt(3) t' - 3 s | below 1e-14 | 0 |
| magnet across the axis, gap over 2 J | 0.928 | w = 0.928 |
| magnet across the axis on six houses, share that crosses | 0.421 | 1/cosh^2(J w l/v) = 0.420 |
| turning bridges: share that returns with the magnet along the quiet axis; largest share around it | 1e-6; 0.085 | 1e-6; 0.089 |
| 4000 random islands with one pair of lanes, smallest T | 1.0000 | 1 |
| three pairs, smallest share of the mixture that never returns | 1.0000 | 1 |
| largest element of r + r^T | below 1e-13 | 0 |
| a rough border of 100 houses, U_0 = 0.4, smallest T | 1.0000 | 1 |
| the same hills on an ordinary wire, median T | 0.77 | below 1 |
| packet at the bite: share that crossed | 0.9994 | 1 |

The two copies: C. L. Kane, E. J. Mele, Phys. Rev. Lett. 95, 226801 and 146802 (2005). The crystal of the opening: S. Wu et al., Science 359, 76 (2018). The quiet axis: W. Zhao et al., Phys. Rev. X 11, 041034 (2021).
The germanium sheet: P. Bampoulis et al., Phys. Rev. Lett. 130, 196401 (2023). Odd and even numbers of pairs: C. Xu, J. E. Moore, Phys. Rev. B 73, 045322 (2006); C. Wu, B. A. Bernevig, S.-C. Zhang, Phys. Rev. Lett. 96, 106401 (2006).
