# Lecture 4: «المشتقّة والتدرّج: أين الأسفل؟» (derivatives and gradients)

Question: how does a cell without eyes find food, and a machine with 785 parameters find fewer mistakes? Both know only the slope where they stand. Three parts: how much does the output change, where is the steepest descent, how does the bacterium know it?

Chain (head of every page): المشتقّة ← أين الأسفل؟ ← التدرّج ← حاسّة البكتيريا ← عَصَبون ينزل

Steps
1. Derivative. Function, rate of change of the square at 3, limit in words, magnifier: a smooth curve is a line from close up; new = old + derivative times step + remainder; sum, product, chain rule = product of the tables of Lecture 3.
2. Down. Against the slope; proof that a small step goes down; zero slope at the bottom (and on a hill); the computer's best step; two-sided checker.
3. Gradient. Partial derivatives, change = gradient dot step, slope in a direction = |gradient| cos, three results, map with contour lines, the arrow does not point to the valley, Cauchy 1847.
4. Bacterium. dc/dt = gradient dot velocity: time instead of space; run or tumble; the trick explained; 400 cells; why pure chance fails with many parameters.
5. A neuron goes down. Mistakes are a staircase; squared error; gradient = twice the difference times the picture; one step by hand; 12000 pictures; the checker; 50 steps against chance; too large a step.

| Line | Said | Source |
|---|---|---|
| 1, 3 | 2 micrometres; 1 part in 10^4 between head and tail; fluctuations much larger | Macnab, Koshland, PNAS 69, 2509 (1972): body 2 um, decay length 20 mm, about 60 molecules near each end at 1 uM |
| 4-6 | 1972, sudden mixing, straight paths; photograph | same paper: serine 0 to 0.76 mM in 200 ms; Fig. of the tracks. They used Salmonella; Pfeffer saw chemotaxis in the 1880s |
| 11, 319-321 | 1847, six unknowns of an orbit, eq. (3), repeat | Cauchy, C. R. Acad. Sci. Paris 25, 536 (18 Oct 1847) |
| 210-212 | best errors 6e-9 at h = 1e-8 and 5e-12 at 6e-6 | slope.py |
| 310 | 24 directions on the cosine | slope.py: largest difference 5e-10 |
| 408 | "an actual detection of a temporal gradient experienced as a result of movement through space" | Macnab, Koshland 1972 |
| 409 | 20 um/s, one tumble a second | Berg, Brown, Nature 239, 500 (1972); numbers as collected by Locsei, J. Math. Biol. 55, 41 (2007), arXiv:0706.3589 |
| 410-412 | 50 %, 95 %, one tumble in 5 s | cell.py: .4975, .9525, .200 per s |
| 415 | 35 times | slope.py: average cos .0286 at n = 785 |
| 511-514 | 12000 pictures; 1570 and 2; 12 digits; 1 to .16, .89; 96 % of 2000 | learn.py |
| 516 | 3 to 3.96 | slope.py |

Our choices: the cell's rule is a straight line in the slope (rate = L0 (1 - q s), q = 0.8), stronger than in a weak natural gradient; the height maps are drawings; the staircase of mistakes is a sketch.

Do not claim: that the arrow points to the valley; that zero slope means the lowest place; that descent always ends at the deepest valley; that the bacterium walks along the gradient (it only lengthens good runs); that Macnab and Koshland used E. coli; that a smaller step h is always better in a computer; that chance never learns (after 1000 steps it reaches 0.27).
