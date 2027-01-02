# Lecture 14: the pendulum that stands on its head (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/upside.py, 1 rod | a bead on a very stiff spring, its nail shaken; no angle equation is given | l, a, omega, stiffness |
| sim/upside.py, 2 child | a child who stands at the bottom of the swing and squats at its end; then a hanging pendulum shaken near twice its own rhythm | the two lengths, a |
| sim/upside.py, 3 stand | the slowest shaking that holds the pendulum up, its slow tone, the largest lean from which it returns | a, l, list of rhythms |
| sim/upside.py, 4 force | the average angular acceleration when the slow lean is held at a fixed angle | list of angles |
| sim/upside.py, 5 map | size and speed of the shaking for which the full equation stays bounded, beside 18 measurements of 1997 | list of a/l and omega/omega_0 |
| sim/upside.py, 6 three | three rods, one on the other | lengths, a, omega |
| sim/upside.py, 7 ion | one strontium 88 ion over a copper ring: field summed over the ring, motion from Newton's law, beside the measurements of 2010 | radii r1 and r2, V, omega, mass |
| sim/upside.py, 8 saddle, 9 lens | a ball on a turning saddle; a lens that gathers and a lens that spreads | rate of turning; focal length, distance |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: l length, m mass, a half of the nail's travel, s = a cos(omega t) height of the nail, omega its rhythm, omega_0 = sqrt(g/l), phi full angle from straight up, theta its slow part (lean), xi the small fast part (jitter), U_eff effective potential, Omega slow tone, V voltage, z0 height of the calm point, q the trap parameter. The motion is stepped from the forces without averaging; the formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| bead on a stiff spring against the angle equation | differ by at most 0.02 rad |
| child, growth per half swing | 1.172; law (l1/l2)^(3/2) = 1.171 |
| hanging pendulum, nail 1 cm | grows for omega/omega_0 from 1.93 to 2.10; law 1.9 to 2.1, a little less with friction |
| slowest shaking that holds it up | 31.5 per second; law a omega = sqrt(2 g l) gives 31.5 |
| average force at every angle | the law to 0.1 percent of the largest value |
| slow tone, six rhythms | the law to 1 percent |
| widest lean that returns, 50 per second | 69 degrees; law 67 |
| measurements of 1997 | 16 percent above the full equation on average, 0.2 to 1.3 error bars away |
| three rods of 20 cm | stand at 75 shakes per second; need 41 |
| ion | calm point 0.96 mm; measured / calculated 0.96 along the axis, 1.00 across; nothing tuned |
| lightest ion that stays at 300 V | mass 13 |

Data: W. Shew, The College of Wooster (1997), figure 13; T. H. Kim et al., arXiv:1008.1603 (2010), both read from the published figures.
