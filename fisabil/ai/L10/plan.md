# Lecture 10: overfitting and generalization
Message: do not ask whether it matches the past, ask what it says about what it has not seen. Zero loss says that the parameters were enough. Every parameter takes one share of the noise.
Order: puzzle (Dyson, Fermi, von Neumann's elephant, 500 digits with answers by lot) - polynomials, Lagrange, overfitting - training, test, validation, the lucky student - bias, variance, sigma^2 d/n, equipartition, more data - spring h/(h+lambda), prior, early stop - double descent, shortest solution - board.
Debt paid: many parameters and few examples (L9). New: questions that the machine learns itself (L11). Also L11: exclusive or (L1).

## Sources, with the exact part
- F. Dyson, Nature 427, 297 (2004): the meeting of 1953, the quotation (its first ten words are set in type).
- Mayer, Khairy, Howard, Am. J. Phys. 78, 648 (2010): the four complex numbers, the fifth for the eye and the trunk. The trunk is moved by our own rule (points beyond 40 are tilted).
- Zhang et al. arXiv:1611.03530, abstract: "easily fit a random labeling of the training data".
- Belkin et al. arXiv:1812.11118: double descent.

## Do not claim
- that four real numbers draw the elephant: four complex numbers are eight real ones.
- that Fermi's judgement was only about the parameters: he also asked for a clear physical picture.
- sigma^2 d/n between the points: it holds on the average over the points themselves; between them it is larger, most of all at the edges.
- "parameters" of the spring picture are the coefficients in a balanced (Legendre) way of writing the same polynomials; with bare powers the spring would hold them differently.
- that the test set is untouched if we look at it twice.
- that a spring always helps much: a third of a percentage point here.
- that double descent always appears, or that more parameters are always better: shown on random questions and 1000 digits; a small spring removes the mountain.
- that we know why deep networks generalize. Theorem 6 is for models that are linear in the weights, from zero.
