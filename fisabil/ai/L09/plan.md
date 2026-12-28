# Lecture 9: how does a neuron give a probability? (logistic regression, cross entropy, softmax)
Message: the sum of a neuron is the logarithm of the odds; the loss of a probability is the cross entropy (the surprise of what happened), and its derivative with respect to the sum is the probability minus the correct answer. A probability is tested by counting (calibration), and only for inputs like those of the training.
Order: puzzle (Challenger, two plots of the same data) - odds, logarithm, sigmoid, why this function (Bayes' theorem, two normal distributions, Fermi-Dirac) - likelihood, cross entropy, three losses compared, derivative p - y, saturation, convexity - noise with a normal distribution gives the square - the 23 flights, confidence interval, extrapolation, selection bias - softmax, Boltzmann distribution, digits, calibration, pictures of noise, language models - board.
Debts paid: why the square (L7, L8). Open: many parameters and few examples (L10).

## Sources, with the exact part
- Rogers Commission, vol. 1, pp. 145-146, Figures 6 and 7 and the sentence "The managers compared ..."; vol. 2, Appendix F, last sentence (Feynman).
- Dalal, Fowlkes, Hoadley, JASA 84, 945 (1989), abstract: at least 13 % at 31 F, at least 2 % at 60 F (probability of a catastrophic failure).
- Table of the 23 flights: UCI repository (Draper 1993); checked against the published fit 15.0429, -.2322.
- Cox 1958; Guo et al. 2017 (arXiv:1706.04599).

## Do not claim
- that damage of a ring is the catastrophe: seven flights had damage and came home. 80 % is the lower end for damage, not for the loss of the ship.
- that 80 % is certain: it is the end of the confidence interval of a curve with one parameter for the temperature, used 12 degrees below the coldest flight.
- "24 flights": the commission counts 24, the motors of 23 were recovered.
- that the managers hid the drawing: the report says the comparison was not made. Speak with respect of the seven.
- that the neuron would have been asked the same question that night; we know now which question matters.
- that the ten neurons are calibrated everywhere: only on digits like those of the training. Large networks are often too sure (Guo), not always.
- that p = sigmoid(sum) is always true: exact for independent measurements whose factors have a logarithm linear in x, or for two normal distributions with the same standard deviation; otherwise a model.
