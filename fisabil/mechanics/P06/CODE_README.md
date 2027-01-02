# Problem session 6: a day in a hospital (code)

One command makes every number, every figure and the written solutions:

    python run_all.py out            everything from the beginning, less than a minute
    python run_all.py out stored     no simulation: figures and solutions from the results kept in results/

Needed: Python 3 with numpy (2.0 or newer), scipy, matplotlib. For the PDF also XeLaTeX and pdfseparate (the Arabic font is in notes/fonts, SIL Open Font License).

## Where the physics is, and what to change

`sim/hospital.py` holds ten separate tests, one for each problem. The numbers of a problem stand at the beginning of its test. No test uses the formula that it tests: the programs know only Newton's law, the force between neighbouring slices, and the law of a liquid that keeps its volume. The comparison comes in the last line (`near(...)` stops the program if they disagree).

| Test | How the computer finds the answer | Result | Formula |
|---|---|---|---|
| 1 bag | full pendulum with a moving hook, 49 travels of the hook | grows above 3.8 to 4.0 mm | 0.1 l/(2 pi) = 4.0 mm |
| 2 saw | pendulum followed through every shake of the blade | waits at 60.6 degrees | cos(theta) = 2 g l/v^2 |
| 3 blood | 500 ions between four rods, voltage rises | 771 and 845 V, ratio 1.097 | m2/m1 = 1.096 |
| 4 beam | rays followed through 800 lenses | held at L/2f = 0.99, lost at 1.01; narrowest at 0.618 | 1; (sqrt(5)-1)/2 |
| 5 pulse | 600 slices of blood in an elastic wall | 6.2 and 11.0 m/s | sqrt(Y d/(2 rho R)) |
| 6 echo | short knock, two thin sheets 0.3 mm apart | one echo at 2 MHz, two at 10 MHz | lambda/2 |
| 7 gel | two joined rows, nine ratios of impedance | within 0.01 of the formula | ((Z1-Z2)/(Z1+Z2))^2 |
| 8 layer | pulse in crystal, layer, body | 0.81 without, 0.0004 with the layer | Z = sqrt(Z1 Z2), lambda/4 |
| 9 wall | row of 60 plates, the first one is shaken | 1/4 per plate; five in one plate 1/30 | s + 1/s = 4 r^2 - 2 |
| 10 ear | 3500 slices of the strip under a liquid | 1000 Hz stops at 21.0 mm | map of Greenwood |

Limits of the models: test 5 keeps the radius and the thickness of the wall fixed. Test 10 is the simplest model of the cochlea: one dimension, small constant friction, no cells that make the wave stronger. It gives the places and the order of the echoes, not the exact delays. Nothing here is medical advice.
