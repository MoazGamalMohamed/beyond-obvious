# Lecture 10: overfitting and generalization
Message: judge a model by its error on new examples, not by its training loss. A training loss of zero says that the parameters are enough to match the examples. Every parameter adds sigma^2/n to the variance.
Order: puzzle (Dyson, Fermi, the elephant of four complex numbers, 500 digits with random answers) - polynomials, Lagrange interpolation, overfitting and underfitting - training, test, validation set, a thousand students and a coin (selection bias) - bias-variance decomposition, sigma^2 d/n, equipartition of energy, more data - penalty on the weights, h/(h+lambda), prior distribution, early stopping - interpolation threshold, double descent, minimum-norm solution - board.
Debt paid: many parameters and few examples (L9). New debt: our features are random here; how does a model learn its features? (L11). Also L11: exclusive or (L1).

## Sources, with the exact part
- F. Dyson, Nature 427, 297 (2004): the meeting of 1953, the quotation (its first ten words are set in type).
- Mayer, Khairy, Howard, Am. J. Phys. 78, 648 (2010): the four complex numbers, the fifth for the eye and the trunk. The trunk is moved by our own rule (points beyond 40 are tilted).
- Zhang et al. arXiv:1611.03530, abstract: "easily fit a random labeling of the training data".
- Belkin et al. arXiv:1812.11118: double descent.

## Do not claim
- that four real numbers draw the elephant: four complex numbers are eight real ones.
- that Fermi's judgement was only about the parameters: he also asked for a clear physical picture.
- sigma^2 d/n between the points: it holds on the average over the points themselves; between them it is larger, most of all at the edges.
- the penalty is put on the coefficients of normalized Legendre polynomials (the same curves as the powers of x, other weights; the board of lines 408 says so). With bare powers the same lambda would give another curve.
- that the test set is untouched if we look at it twice.
- that a penalty always helps much: a third of a percentage point here.
- that double descent always appears, or that more parameters are always better: shown with random features and 1000 digits; a small penalty removes the maximum at the threshold.
- that we know why deep networks generalize. Theorem 6 is for models that are linear in the weights, from zero.
