# Lecture 9: how does a neuron say "maybe"? (logistic regression, cross entropy, softmax)
Message: the sum of a neuron is the logarithm of the odds; the loss is the surprise, and its slope is what we said minus what happened. A probability is a promise, tested by counting, and only for the world it was learned from.
Order: puzzle (Challenger, two drawings of the same table) - odds, logarithm, sigmoid, why this curve (evidence adds, two bells, Fermi-Dirac) - likelihood, cross entropy, honest losses, slope p - y, the confident wrong neuron - Gauss gives the square - the flights, range, extrapolation, the seven alone - softmax, Boltzmann, digits, calibration, noise - board.
Debts paid: why the square (L7, L8). Open: many parameters and few examples (L10).

## Sources, with the exact part
- Rogers Commission, vol. 1, pp. 145-146, Figures 6 and 7 and the sentence "The managers compared ..."; vol. 2, Appendix F, last sentence (Feynman).
- Dalal, Fowlkes, Hoadley, JASA 84, 945 (1989), abstract: at least 13 % at 31 F, at least 2 % at 60 F (probability of a catastrophic failure).
- Table of the 23 flights: UCI repository (Draper 1993); checked against the published fit 15.0429, -.2322.
- Cox 1958; Guo et al. 2017 (arXiv:1706.04599).

## Do not claim
- that damage of a ring is the catastrophe: seven flights had damage and came home. 80 % is the lower end for damage, not for the loss of the ship.
- that 80 % is certain: it is the likelihood range of a curve with one parameter for the temperature, used 12 degrees below the coldest flight.
- "24 flights": the commission counts 24, the motors of 23 were recovered.
- that the managers hid the drawing: the report says the comparison was not made. Speak with respect of the seven.
- that the neuron would have been asked the same question that night; we know now which question matters.
- that the ten neurons are calibrated everywhere: only on digits like those of the training. Large networks are often too sure (Guo), not always.
- that p = sigmoid(sum) is always true: exact for independent evidence, or two bells of one width; otherwise a model.
