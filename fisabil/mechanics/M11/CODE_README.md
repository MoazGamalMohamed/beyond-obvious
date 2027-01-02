# Lecture 11: the nucleus that nobody saw (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/scatter.py, 1 one shot | Newton's law with the push k/r^2: angle theta for each impact parameter b; the tip of the velocity | list b |
| sim/scatter.py, 2 rain | 200 000 shots that fall evenly on a disc, counted in rings of angles; beside it the published counts of 1913 | N, B, edges E; sim/data |
| sim/scatter.py, 3 two atoms | charge of gold spread over the atom, or in a point; one atom, then a leaf | RA, thickness t, energy EA, charge ZA |
| sim/scatter.py, 4 size | lead with an edge: push outside, strong pull and loss inside; count at 60 degrees against the energy | RN, aN, V0, W0 |
| sim/scatter.py, 5 hidden | small balls on a hidden hard ball; pull instead of push | |
| sim/scatter.py, 6 rainbow | rays that fall evenly on a drop of water | refractive index nw |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: m, v, E mass, far speed and energy of the thrown particle, b impact parameter, theta scattering angle, l (ell) = m v b angular momentum, k strength of the force, d = k/E nearest distance of a head-on shot, dsigma/dOmega cross section for each unit of solid angle, Z atomic number, R radius of the nucleus. The programs know only the force; the formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| angle against tan(theta/2) = d/(2b) | within 0.02 degrees |
| tip of the velocity | on a circle of radius k/l to 1e-3 of it; both ends are tangents |
| 200 000 shots, count over formula | 0.94 to 1.16, the scatter that the counts allow |
| gold, 1913 | counts change 4000 times, N sin^4(theta/2) stays within a quarter of its mean |
| spread charge | one atom turns by at most 0.013 degrees, a leaf of 0.4 micrometres by about 0.4 |
| charge in a point | one in 6e4 turns by more than 90 degrees |
| lead at 60 degrees | falls to half near 29 MeV, nearest distance 12 fm |
| hard ball | the same number in every direction, total area pi R^2 |
| rainbow | 42.4 degrees (red), 40.6 degrees (violet) |

Data: H. Geiger and E. Marsden, Philos. Mag. 25, 604 (1913), tables II (gold, angle) and VII (speed).
