# Problem session 3: a day on a space station (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/station.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests, and no program is told what stays constant; the comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 walk | only the force between the man and the capsule | 0.800 m | m s/(m + M) |
| 2 turn | eight masses joined by springs that change their lengths | 54.0 deg in one cycle | 72 - 18 deg |
| 3 climb | Newton's law seen from outside, the spoke is a stiff rail | 4.0e4 J, and 8.0e4 J go to the station | m g R/2 and m g R |
| 4 ball | Newton's law of gravity for the ball and the station | back after 92.4 min, within 1.1 m | same energy, same period |
| 5 docking | spring and damper, search for the smallest damping without a rebound | 2.0e4 kg/s, 50 J of heat | 2 sqrt(m k), m v^2/2 |
| 6 star | 300 masses that pull each other, with a slow loss of energy | 2T/abs(sum r.F) = 1.01 | 1 |
| 7 wall | Lorentz force on protons from every direction | 6.67 m at 1 T for 1 GeV/c | 2 p/(e B) |
| 8 engine | electric and magnetic force on one electron | 2.92e-3 T | sqrt(2 m V/e)/d |
| 9 wire | force on the charges of the wire, orbit with gravity | 3.5e3 V, 1.75e3 W, 14 m down in an hour | v B l, V I |
| 10 ring | wave of the electron on a ring of points with flux | period 1.000 h/e | h/e |
