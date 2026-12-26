# Lecture 14: Hofstadter's butterfly (code)

One command makes every number, every figure and the written notes, in a few minutes on four processor cores:

    python run_all.py out

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/butterfly.py | Harper's equation for every fraction p/q of a flux quantum in each house: the edges of all bands | QBIG = largest q |
| sim/gaps.py | the two whole numbers (C, s) of every gap, found in three ways: phases of the tiles, the rule r = pC + qs, counting levels on closed sheets | QT = largest q of the table; QD = largest q of the drawing |
| sim/dust.py | the sheet followed along its diagonals: total width of the bands and the proved bound; how many gaps can be seen | the lists of fractions |
| sim/bragg.py | bridges upwards weaker than the others: how does every gap open? | P, Q = the flux; T = strengths of the weak bridge |
| sim/zoom.py | the copy of the picture between 1/3 and 2/5, and the copy inside it | DEEP = how many fractions are carried to each level |
| sim/combs.py | electrons on a line in two waves, slid one after the other; a gate counts: Schroedinger's equation in time | VA, VB = depth of the two waves; CASES = (p, q, full bands) |
| sim/sheet.py | a sheet in real time: which way does a packet turn, and how many electrons come into a circle when the flux in it grows | sizes, fluxes and times in the last part of the file |
| sim/contest.py | the full equation with a crystal that grows from nothing in a fixed field: Landau levels as the basis, no bridges | the list of V0 and the fractions in the last part of the file |
| notes/figs.py | the eleven figures, theory as lines, simulation as points | colours, ranges |
| notes/notes.tex | the written lecture with all proofs, six problems and their solutions | |

Notation is the one of the notes: charge -e, field B out of the sheet, A = (0, B x), square houses of side a, bridge -t, phi = B a^2 / (h/e) flux of one house in quanta, k the angle for one step up, k_x the angle for one step
to the side, p/q = phi, r full bands, n = r/q electrons in every house (all spins up), C the Chern number of the filled bands (it counts who follows the field), s who follows the crystal, n = C phi + s, Delta the width of a gap,
W the total width of all bands, t_y the weaker bridge upwards (tu in bragg.py), V0 the depth of the crystal and E_R = hbar^2 pi^2 / 2 m a^2 its unit.

The formulas of the notes appear in the comparison, never in the calculation. butterfly.py knows the hops and nothing else. In gaps.py the tiles do not know the rule, and the count of levels knows neither. combs.py and
sheet.py solve Schroedinger's equation in time and know no whole numbers. contest.py solves the full equation in Landau's levels, without bridges and without Peierls' angle.

## What you should see

| Check | Simulation | Theory |
|---|---|---|
| band edges from two pairs of angles against 625 pairs, largest difference | 4e-15 | 0 |
| the determinant knows the angles only through cos q k_x + cos q k (Chambers), largest difference | 1e-14 | 0 |
| three lowest energies at phi = 1/100, in units of t | -3.93766, -3.81396, -3.69221 | -3.93766, -3.81397, -3.69226 |
| q W / t for 1/3, 2/5, 3/8 ... 144/377 | 8.79, 9.22, 9.62 ... 9.33 | 32 G / pi = 9.33 |
| lowest band for phi = 1/q: width falls like exp(-c q), c | 1.19 | 1.17 |
| even q up to 46: largest opening in the middle | 2e-14 | 0 |
| phi = 333/1000: the two widest gaps | 333 bands under -2.007 ... -0.732 t, 667 under 0.732 ... 2.007 t | near those of 1/3 |
| 272 gaps with q up to 11: numbers from the tiles that break the rule | 0 | 0 |
| new levels under the gap for every quantum, three cases | +1, -1, +2 | +1, -1, +2 |
| chain of the diagonals against Harper's equation, largest difference of the edges | 2e-14 | 0 |
| total width for 1/3, 2/5 ... 55/144, over the proved bound | 0.73 ... 0.74 | below 1 |
| phi = 3/11: exponent of t_y for five gaps | 1.00, 1.99, 2.97, 3.98, 4.93 | 1, 2, 3, 4, 5 |
| flux of the copy shrinks from level to level by | 13.933, 13.928 | (2 + sqrt 3)^2 = 13.928 |
| gate, phi = 1/3, n = 1/3: the field's wave slides, the houses slide, both slide | 1.0000, 0.0002, 0.3335 | C = 1, s = 0, n = 1/3 |
| gate, phi = 1/3, n = 2/3 | -1.0002, 1.0004, 0.6670 | C = -1, s = 1, n = 2/3 |
| turns of a packet at the bottom and at the top of the band in the same time | +1.03, -1.03 | opposite signs |
| who comes in with three quanta: phi = 1/3, one full band, two full bands | 2.994, -2.994 | 3, -3 |
| crystal that grows at phi = 1/3: the gap over 3 bands closes at V0 / E_R, numbers before and after | 0.389, (3, 0), (0, 1) | whole numbers, C jumps by a multiple of 3 |
| the gap over 2 bands | 1.049, (2, 0), (-1, 1) | whole numbers, C jumps by a multiple of 3 |
| gaps of the lowest band over its width at V0 = 8 E_R | 0.228, 0.224 | 0.232 (Harper) |

Formula for the tiles: Fukui, Hatsugai, Suzuki, J. Phys. Soc. Jpn. 74, 1674 (2005). Chain of the diagonals: Jitomirskaya, Konstantinov, Krasovsky, J. Spectr. Theory 12, 11 (2022).
