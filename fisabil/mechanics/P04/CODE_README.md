# Problem session 4: a voyage between the planets (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/voyage.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests: the programs know only Newton's law with gravity, the electric push, or the law of reflection. The comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 chase | ship and station on their orbits, braking by 3 m/s | 49.8 km gained in one turn | 3 tau dv = 49.9 km |
| 2 bulge | pull of 18432 point masses that make the bulge | 0.487 deg in one turn | 3 pi J2 (R/p)^2 = 0.485 deg |
| 3 ball | 2e5 rays and the law of reflection | 0.999 m^2, even in all directions | pi R^2, R^2/4 |
| 4 net | search for the last stone that touches the ground | 5.99 discs at 5 km/s | 1 + v_e^2/v^2 = 6.0 |
| 5 Mars | smallest push that reaches the orbit of Mars | 2.95 km/s, 259 days | a^(3/2)/2 years |
| 6 stone | electric push between an alpha particle and a free nucleus | C 0.25, O 0.36, Si 0.56, Fe 0.75 | ((A-4)/(A+4))^2 |
| 7 Jupiter | two free bodies that pull each other | 90.0 deg, 16.4 to 23.1 km/s | tan(theta/2) = G M_J/(b v^2), v + V |
| 8 Pluto | two bodies with the measured masses, read like an observer | both masses come back | Kepler's third law and the centre of mass |
| 9 fall | start at rest, gravity only | 64.6 days, from 4 times as far 517 days | tau/2^(5/2) |
| 10 visitor | stone from far away with 26.33 km/s | 113 deg, 87.3 km/s near the Sun | sin(theta/2) = 1/e |
