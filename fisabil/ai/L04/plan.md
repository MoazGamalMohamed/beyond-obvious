# Lecture 4: «المشتقّة والتدرّج: كيف نجد القيمة الصغرى؟» (derivatives and gradients)

Question: how does a cell without eyes find food, and which of the 785 parameters of a neuron do we change to make its error smaller? In both cases only the rate of change at the present point is known. Three parts: how much does the output change, in which direction is the change fastest, how does the bacterium find it?

Chain (head of every page): المشتقّة ← القيمة الصغرى ← التدرّج ← الانجذاب الكيميائيّ ← عَصَبون يتعلّم

Steps
1. Derivative. Function, rate of change of the square at 3, limit in words, magnifier: the curve comes close to its tangent line; new = old + derivative times step + remainder (linear approximation); sum, product, chain rule = product of the matrices of Lecture 3.
2. Minimum. Step against the sign of the derivative; proof that a small enough step makes the function smaller; derivative zero at a minimum (and at a maximum); local minimum; the best step for a computer; central difference.
3. Gradient. Partial derivatives, change = gradient dot step, directional derivative = |gradient| cos, three results, map with contour lines, minus the gradient does not point to the minimum, Cauchy 1847.
4. Bacterium. dc/dt = gradient dot velocity: time instead of space; run or tumble; the experiment explained; 400 cells; why random search fails with many parameters.
5. A neuron learns. The number of mistakes is a step function; mean squared error; gradient = twice the difference times the vector of the picture; one step by hand; 12000 pictures; the gradient check; 50 steps against random search; a learning rate too large.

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

Our choices: the cell's rule is a straight line in the slope (rate = L0 (1 - q s), q = 0.8), stronger than in a weak natural gradient; the height maps are drawings; the step function of the mistakes is a sketch.

Do not claim: that minus the gradient points to the minimum; that a zero derivative means a minimum; that gradient descent always ends at the smallest value; that the bacterium walks along the gradient (it only lengthens good runs); that Macnab and Koshland used E. coli; that a smaller step h is always better in a computer; that chance never learns (after 1000 steps it reaches 0.27).
