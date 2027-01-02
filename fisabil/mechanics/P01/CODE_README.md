# Problem session 1: a day in an amusement park (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, about one minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/park.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests; the comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 jump | sums the action over small steps, looks for the smallest value, also with 39 free heights | 1.25 m | g tau^2/8 |
| 2 Planck | the action in exact fractions, then a search for the distance | 2.9e-18 m | sqrt(h tau/2m) |
| 3 slide | Newton's law for a bead on a curve of many points | 1.40 s, force 2.00 mg | pi sqrt(r/g), 2mg |
| 4 tent | points on the cone move until the rope is shortest | 5.66 m | 2 l sin(pi sin(beta)/2) |
| 5 road | the ray equation in air whose temperature falls with height | 225 m | 1.6/sqrt(2 dv/v) |
| 6 counting | rank of the constraints from numerical derivatives | 3 and 9 | 3 and 1+8 |
| 7 train | Newton's law over the ground, stiff spring for the wire | -45 deg, 1.18 s | -a/g, 2 pi sqrt(l/g') |
| 8 disc | a straight line written in axes that turn, numerical differences | 8.0 m/s^2, 4.0 m | 2 Omega v |
| 9 least | the action summed around the true motion | +0.092, -0.136 | second variation |
| 10 swing | Newton's law with a stiff rope whose length changes | factor 1.37, 10 to 70 degrees | (r1/r2)^3 |
