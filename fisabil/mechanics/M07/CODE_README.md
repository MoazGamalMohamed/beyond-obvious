# Lecture 7: when energy is not conserved (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything from the beginning, under a minute
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

| File | What it solves | Numbers to change |
|---|---|---|
| sim/energy.py, 1 | a bead on a hoop that a motor turns; the wire is a stiff spring | mass m, radius R, speed Om, first angle a0 |
| sim/energy.py, 2 | Voyager 2 at Jupiter: the real track, and a program with the Sun, Jupiter and Newton's law | first and last day i0, i1 |
| sim/voyager.json | places and velocities of Voyager 2 and Jupiter every 6 hours (NASA/JPL Horizons) | |
| sim/energy.py, 3 | a body on a spring with friction; the same body with no friction, joined to N small masses | friction ga, number N, highest frequency 3 |
| sim/energy.py, 4 | a satellite in air that gets thinner with the height | density rho, area cA, mass ms |
| notes/figs.py | the four data figures | colours, ranges |
| notes/sketch.tex, notes/notes.tex | the drawings and the written lecture | |

The programs know forces and Newton's law. Nobody tells them which energy is conserved.

## What you should see

| Check | Result |
|---|---|
| hoop | energy from 2.1 to 24 mJ, equal to the work of the motor; H stays within 0.04 mJ |
| Voyager 2, 60 days before and after | from the Sun 10.3 to 19.5 km/s, from Jupiter 8.0 to 8.0 km/s |
| program beside Voyager | 19.53 km/s at the end, the record says 19.50 km/s |
| Jupiter | its speed changes by 5e-21 m/s |
| friction, t = 20 s | energy 0.071 J, with 400 small masses 0.068 J, formula exp(-gamma t) 0.068 J |
| 6 small masses | 92 % of the energy comes back |
| satellite, 210 to 120 km | speed up by 50 m/s, heat 1.1e8 J, gain of kinetic energy 1.1e8 J |
