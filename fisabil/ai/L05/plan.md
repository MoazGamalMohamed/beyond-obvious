# Lecture 5: «بايثون: مختبرنا» (just enough Python, and when to trust a computer)

Question: Lorenz typed three digits instead of six and got another weather. Every computer rounds. When can we trust it? Three parts: how do we talk to it, how does it keep numbers, when does a small error grow and when does it die?

Steps
1. Language. A variable is a box, not an equation; loop; function; the descent of Lecture 4 in six lines.
2. Numbers. 0.1 + 0.2; binary; points on the line; proof of the bound 2^-53; two rules (close, not equal; never restart from the printed digits).
3. Array. Shape, element by element, broadcasting, mean over a dimension, matrix product; about 200 times faster than a loop.
4. Drawing. Anscombe; logarithmic scale: multiplication becomes a straight line.
5. The experiment. Three equations, term by term; the trial step; ten lines against the 99 printed numbers; a misprint found; the accident; straight line on the log scale.
6. Verdict. One decimal buys 2.5 units; descent multiplies an error by 1 - 2 eta; weather by 1.009; by what number does a step multiply my error?; the neuron survives one decimal and 16 bits.

| Line | Said | Source |
|---|---|---|
| 1-6 | 1961, desk-size computer, coffee, an hour, two months, last decimal, broken machine | Lorenz, The Essence of Chaos, quoted in Motter, Campbell, Phys. Today 66(5), 27 (2013), arXiv:1306.5777 |
| 6, 513 | three decimals printed, six kept (.506127, .506) | the digits as told by Gleick, Chaos; not in the 1963 paper |
| 102 | al-Khwarizmi, about 820, book on the Indian numerals; the word algorithm | common knowledge, any history of mathematics |
| 113, 202, 209-212 | .0024759; fifteen zeros; bound 2^-53 | lab.py, rounding.py, proof in the notes |
| 313 | about 200 times | rounding.py: 58 ms against .30 ms |
| 402-404 | 1973, four tables of eleven points | Anscombe, Am. Stat. 27, 17 (1973); anscombe.py |
| 502-508 | the three equations, sigma = 10, r = 28, b = 8/3, step .01, double approximation | Lorenz, J. Atmos. Sci. 20, 130 (1963), eqs. 25-27 |
| 509-511 | 99 numbers, 86, 12, 297 against 287; largest value 287 | his Tables 1 and 2, p. 136; lorenz.py |
| 515, 516, 601, 602, 607 | ten times in 2.5; one decimal buys 2.5; 1.009 a step, 8000 in 1000 steps | lorenz.py: rate .897 (literature .906) |
| 609, 610 | one decimal, .0359 to .00019 in 300 steps, same answers in the exam | learn.py |
| 611 | 11 binary digits, 96.95 % | learn.py: float64, 32, 16 the same |
| 612 | short numbers, loss scaling | Micikevicius et al., arXiv:1710.03740 |
| 713 | Ellen Fetter thanked | Lorenz 1963, p. 141; Quanta Magazine 2019 on Fetter and Hamilton |

Our choices: the accident is repeated in the model of 1963, not in the larger model of 1961 (said in the notes); the pictures of rolls are drawings.

Do not claim: that .506127 stands in the 1963 paper; that the difference is an exact straight line (it swings about one); that descent forgets everything in every direction (factors between -.73 and 1.00 at eta = .04, so a difference never grows, but some directions fade slowly); that the sums used 16 bits (only the kept numbers did); that climate averages are unpredictable too.
