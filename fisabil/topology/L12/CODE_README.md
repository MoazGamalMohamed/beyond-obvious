# Lecture 12: why is the plateau flat? (code)

One command makes every number, every figure and the written notes, in about seven minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/walk.py | Schroedinger's equation in time for three round packets on one sheet: on a hillside, on the slope of a valley, at the wall with a post in the way | F = flux through one lattice square over hbar/e; HILL, REACH = height and width of the hills |
| sim/hills.py | the 225 states of the lowest step on a random landscape: energy, place, shape of every state | S = places on a side; NF = flux quanta; W = height of the hills (rms) over hbar w_c; D = their width |
| sim/lakes.py | water in 9200 random landscapes of five sizes: who crosses, water or land, and at which level | D = width of one hill; SIZES = sizes of the sheets; first argument after the file = sheets of the smallest size |
| sim/ring.py | Laughlin's ring: Schroedinger's equation in time while one flux quantum grows in the hole, with and without dirt; the electrons that pass the middle circle are counted | HILLS, REACH = height and width of the hills; TIME = how slowly the flux grows; KT = temperature over hbar w_c |
| sim/bar.py | a bar with six contacts (Buettiker 1988): chances to go from contact to contact from the Green function, then the currents and voltages | HILLS, REACH; PAD, WIDE = size of the contacts; BARS = number of bars in the mean |
| sim/dust.py | Hall conductance of closed sheets with seven strengths of dirt at one temperature, from the Chern number of all electrons together | DIRT = strengths; KT = temperature; NF = flux quanta; number of sheets |
| notes/figs.py | the six figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: B field out of the sheet, charge -e, mass m, w_c = eB/m (w in the programs), l = sqrt(hbar/eB) magnetic length, V(x, y) height of the ground (energy of the electron there), V_0 its root mean square, mu Fermi level (the water level), n number of filled steps, nu = electrons for each seat, R_H Hall resistance, R_xx resistance along the bar, Phi flux in the hole of the ring, Q charge that has passed, p critical exponent.

The formulas of the notes appear in the comparison, never in the calculation. walk.py, hills.py and ring.py know Schroedinger's equation on a lattice and nothing of contour lines or seats. lakes.py makes a landscape by dice and looks for a way for the water. bar.py computes chances from wire to wire and then solves the equations of the currents; it knows nothing of lanes. dust.py returns a whole number for every sheet and every filling because the electrons decide so.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| speed of the walk round the hill, in units of l w_c | 0.284 | 0.294 |
| speed of the walk round the valley, in units of l w_c | 0.294 | 0.294 |
| energy of 225 states minus the height of the ground under them, rms, over hbar w_c | 0.006 | 0 |
| draws in 9200 landscapes | 0 | 0 |
| share of sheets that the water crosses at the middle level, five sizes | 0.475 to 0.500 | 1/2 |
| slope of the spread of the crossing level with the size, two largest sizes | -0.72 | -0.75 |
| sum of the steps of a full step, rough and clean ring, over l | 16.12, 16.24 | equal |
| electrons that pass for one flux quantum on the first plateau | 1.00(2) | 1 |
| Hall resistance of four bars (clean, dirt, holes, a bite out of the wall) minus h/e^2, relative | below 1e-6 | 0 |
| resistance along the bar in units of h/e^2, second lane cut | 0.498 | 1/2 |
| resistance along the bar in units of h/e^2, third lane cut | 0.165 | 1/2 - 1/3 |
| width of the first plateau in nu for V_0 = 0.003, 0.03, 0.09, 0.19, 0.37, 0.60 hbar w_c at k_B T = 0.02 hbar w_c | 0.22, 0.27, 0.52, 0.69, 0.07, 0 | widest between the two limits k_B T and hbar w_c / 2 |

The two smallest values of the last line are not zero because a small warm sheet has a short flat piece at nu = 1, made by the gap itself. The two rings differ by less than one part in a hundred because the walls of the finite ring hold back a few states.
