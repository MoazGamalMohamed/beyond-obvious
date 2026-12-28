# Lecture 5: «بايثون: كيف يحسب الحاسوب، ومتى نثق بحسابه؟» (just enough Python, and when to trust a computer)

Question: Lorenz typed three digits instead of six and got another weather. Every computer rounds. When can we trust it? Three parts: how do we write a program, how does the computer keep numbers, when does a small error grow and when does it fade away?

Steps
1. Program. Steps the computer carries out; variable = a named place in the memory, and w = 3 is an instruction, not an equation; loop; function; the descent of Lecture 4 in six lines.
2. Numbers. 0.1 + 0.2; binary system; points on the number line, the distance between them doubles after 2 and after 4; proof of the bound 2^-53 on the relative error; about 16 significant digits; two rules (close, not equal; never start a calculation from numbers with missing digits).
3. Array. One variable for all numbers; shape, element by element, broadcasting, mean over a dimension, matrix product; about 200 times faster than a loop.
4. Drawing. Anscombe's four data sets, outlier; linear and logarithmic scale; exponential growth becomes a straight line, its slope is the growth rate.
5. The experiment of Lorenz. Convection; three equations, term by term; Euler's method, then Heun's method; ten lines against the 99 printed numbers; a misprint found; the experiment with three decimals; exponential growth, Lyapunov exponent, chaos.
6. The rule. One more decimal adds 2.5 units to the time of prediction; descent multiplies a difference by 1 - 2 eta, Lorenz's model by 1.009 on average; |factor| < 1 is stable, > 1 unstable; the neuron of Lecture 4 rounded to one decimal, then trained in 16 bits (half precision); loss scaling.

| Line | Said | Source |
|---|---|---|
| 1-6 | 1961, near Boston, a weather model (12 variables), desk-size computer, coffee, an hour, two months, three decimals printed | Lorenz, The Essence of Chaos, quoted in Motter, Campbell, Phys. Today 66(5), 27 (2013), arXiv:1306.5777 ("rounded ... to the third decimal place") |
| 6, 513 | three decimals printed, six kept (.506127, .506) | the digits as told by Gleick, Chaos; not in the 1963 paper |
| 102 | al-Khwarizmi, about 820, book on the Indian numerals; the word algorithm | common knowledge, any history of mathematics |
| 113, 202, 209-212 | .0024759; fifteen zeros; bound 2^-53 | lab.py, rounding.py, proof in the notes |
| 313 | about 200 times | rounding.py: 58 ms against .30 ms |
| 402-404 | 1973, four data sets of eleven points | Anscombe, Am. Stat. 27, 17 (1973); anscombe.py |
| 502-508, 552-558 | the three equations; x = intensity of the convective motion, y = temperature difference between ascending and descending currents, z = distortion of the vertical temperature profile from linearity; sigma = 10 = Prandtl number (after Saltzman; water has about 7, air 0.7, so the lecture says a fluid like water in a pot), r = 28 = Rayleigh number over its critical value, b = 4/(1 + a^2) = 8/3 with a^2 = 1/2; step .01, double approximation (= Heun's method) | Lorenz, J. Atmos. Sci. 20, 130 (1963), eqs. 25-27 |
| 509-511 | 99 numbers, 86, 12, 297 against 287; largest value 287 | his Tables 1 and 2, p. 136; lorenz.py |
| 515, 516, 601, 602, 607 | ten times in 2.5; one decimal buys 2.5; 1.009 a step, 8000 in 1000 steps | lorenz.py: rate .897 (literature .906) |
| 609, 610 | one decimal, .0359 to .00019 in 300 steps, same accuracy (97.1 %) on the test pictures | learn.py |
| 611 | 11 binary digits, 96.95 % | learn.py: float64, 32, 16 the same |
| 612, 662 | low precision, loss scaling | Micikevicius et al., arXiv:1710.03740 |
| 713 | Ellen Fetter thanked "for handling the many numerical computations and preparing the graphical presentations" | Lorenz 1963, p. 141; Quanta Magazine 2019 on Fetter and Hamilton |

Our choices: the experiment is repeated in the model of 1963, not in the larger model of 1961 (said in the notes); the pictures of the convection rolls are drawings; the curved temperature profile of line 553 is 1 - h - z sin(2 pi h)/(28 pi) with z = 14, from the paper's expansion of the temperature.

Do not claim: that .506127 stands in the 1963 paper; that the difference is an exact straight line (it swings about one); that every difference fades away in every direction of the descent (factors between -.73 and 1.00 at eta = .04, so a difference never grows, but some directions fade slowly); that the sums used 16 bits (only the kept numbers did); that climate averages are unpredictable too.
