# Lecture 1: the number that never errs (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            full resolution, about 2 minutes on 4 cores
    python run_all.py out quick      fewer electron energies in the Hall curve, about 1 minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change (top of the file, or where named) |
|---|---|---|
| sim/hallbar.py | Schroedinger equation of a six-contact GaAs bar with random dirt in a magnetic field; currents and voltages from the transmissions (Landauer and Buttiker) | grid step a, mass m, size L x Wd, Fermi energy EF; dirt(): number, strength, width of the bumps; B = 5 T in the part 'gate' |
| sim/winding.py | winding number W of closed curves: noisy circle, shifted circle, polynomial z^3 + z + 1 | noise(): number of waves M, strength sigma; the polynomial p |
| sim/ring.py | time-dependent Ginzburg-Landau equation on a superconducting ring | ring(L, N): circumference and points; time step dt; speed of the flux ramp; heated spot (b, 3.2, T1 to T3) |
| notes/figs.py | the data figures, theory as lines, simulation as points | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

No program is told that a number should be whole. hallbar.py knows only the Schroedinger equation; winding.py adds small turns of an arrow; ring.py solves the
equation of motion and counts the turns afterwards. The formulas of the notes appear only in the comparison.

## What you should see

| Check | Simulation | Formula |
|---|---|---|
| Hall resistance on the first plateau, dirty chip, 6 T | 12906.4037 ohm | h/2e^2 = 12906.4037 ohm |
| clean chip, 3.3 T | 6453.2019 ohm | h/4e^2 = 6453.2019 ohm |
| counted W of 20 000 noisy curves per strength: largest distance from a whole number | 1 x 10^-15 | 0 |
| share of noisy circles with W = 1, one random shift, sigma = 0.5 | 0.982 | 1 - exp(-1/sigma^2) = 0.982 |
| flux Phi/Phi_0 beyond n at which the ring state becomes unstable, circumference L = 12 xi | 1.175 | (L/2 pi) Q_c = 1.176, Q_c^2 = 1/3 + (2 pi/L)^2/6 |
| current of one trapped turn, circumference L = 20 xi | 0.2832 | Q(1 - Q^2) = 0.2832, Q = 2 pi/L |
