# Lecture 15: from springs to the wave (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, about a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/chain.py, 1 row | balls and springs, the first ball shaken at 3 and at 8 per second | m, k, the two rhythms |
| sim/chain.py, 2 tones | 14 rhythms: the phase step between neighbours below the ceiling, the loss per ball above it | list of rhythms |
| sim/chain.py, 3 packet | four short trains of waves: speed of the train and of the crests; one hammer blow | phase steps, width |
| sim/chain.py, 4 string | the same rope cut into 10 to 320 balls, beside the wave equation; the Lagrangian as a sum and as an integral | length, mass, elasticity, N |
| sim/chain.py, 5 argon | every plane of a crystal is displaced as a wave, the forces of all near atoms are summed, the rhythm is read off; beside 54 neutron measurements | epsilon, sigma, edge of the cube, mass |
| sim/chain.py, 6 gap | two masses in turn, 43 rhythms: what passes and the loss per pair | m1, m2 |
| notes/figs.py | the data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

Symbols are those of the notes: m mass, k stiffness, a distance of two balls, u_n displacement, omega = 2 pi f, omega_0 = sqrt(k/m), phi phase step between neighbours, Phi phase step between pairs, kappa loss exponent, c speed of long waves, v_g and v_p group and phase velocity, rho mass per metre, Y elasticity. The balls move by Newton's law step by step; the formulas are used only for the comparison.

## What you should see

| Check | Result |
|---|---|
| ceiling, 100 g and 40 N/m | 6.37 per second |
| at 8 per second each ball moves | 0.249 of the one before; formula 0.246 |
| ten rhythms below the ceiling | on omega = 2 omega_0 sin(phi/2) |
| speed of the trains over c | 0.98, 0.71, 0.16, 0.00; formula cos(phi/2): 0.99, 0.71, 0.16, 0 |
| hammer blow | front at ball 101 after 5 s; c gives 100 |
| rope of 320 balls | 0.004 from the wave equation, falling as 1/N^2 |
| argon, measured / calculated | 1.04, 1.03, 1.05, 1.04 in the four branches; nothing tuned |
| ceiling of argon | 2.0e12 per second; L/T = 1.40, theory sqrt(2) |
| gap for 100 g and 200 g | 3.18 to 4.50 per second; in its middle half is left after every pair |

Data: Y. Fujii, N. A. Lurie, R. Pynn, G. Shirane, Phys. Rev. B 10, 3647 (1974), argon-36 at 10 K, read off figure 2 of arXiv:1801.08741. Law between two argon atoms from the gas: A. Michels et al., Physica 15, 627 (1949).
