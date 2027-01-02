# Problem session 5: a day in a city that vibrates (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/city.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests: the programs know only Newton's law, the equation of a liquid with a free surface, and the equation of sound. The comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 coffee | liquid on a grid of squares, then a walk with the cup | 3.62 Hz, worst walk 1.80 steps/s | sqrt(1.84 g/R)/(2 pi), f0/2 |
| 2 washing machine | drum on springs, speed rises from 0 to 20 turns/s | 1.83 mm at 20 turns/s | m r/M = 1.79 mm |
| 3 violin | 300 beads on a stretched thread, beats counted | 2.0, then 1.5 beats/s | f1 - f2 |
| 4 bottle | sound in 900 slices of air | 102 Hz, half full of water 146 Hz | v sqrt(S/(V l))/(2 pi) = 110 Hz |
| 5 earthquake | buildings of 2 to 40 floors, shaken once in 2 s | worst 20 floors, if they crack 13 | N/10 = 2 |
| 6 ball in the tower | two coupled bodies, steady and disorderly wind | swing 1/6 and 0.54 | the ball balances the wind |
| 7 footbridge | every walker with his own step | growth starts at 166.0 walkers | N_c = gamma/c |
| 8 lamp | two bodies and a weak spring, energy counted | 0.40 at rho = 2.1 | (sqrt(1+rho^2)-1)/(sqrt(1+rho^2)+1) |
| 9 rope | equations of N lamps | largest tone below 2 omega_0 | 2 omega_0 sin(n pi/(2(N+1))) |
| 10 mirror | four masses on threads, the ceiling moves | 9.6e6 at 10 Hz, slope -8.04 | (f/f0)^8/60 = 1.1e7 |

Limits of the models: in test 5 a building is one mass and one spring, so it shows the direction of the change and does not predict the fate of a real building. In test 7 the number 166 was measured on the real bridge and gives c; the program tests that the growth starts there.
