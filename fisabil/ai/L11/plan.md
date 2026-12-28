# Lecture 11: from one neuron to a network
Message: one neuron separates with a straight line; the hidden layer learns coordinates in which one straight line is enough. A nonlinear activation function after every sum is what makes many layers more than one.
Order: puzzle (lamp of the stairs, 0 of 1000 trainings, then negative sums set to zero, 684 of 1000) - why one neuron fails, two features, hidden layer, exclusive or by hand, new coordinates - layers without an activation function are one layer, rectifier, equation of the network, one kink per rectifier - linear interpolation as a sum of rectifiers, bound d^2/8 max|f''| compared with the height of a ball, universal approximation - tent map, 2^k pieces, width and depth - a decision boundary around a circle, dead rectifier, random features on the digits, cost of the gradient - board.
Debts paid: exclusive or (L1), the nonlinear function (L3), how a model learns its features (L10). New: cost of the gradient (L12), dead rectifier (L14).

## Sources, with the exact part
- M. Minsky, S. Papert, Perceptrons (1969), pp. 231-232: "our intuitive judgment that the extension is sterile". They called it an important research problem to prove or refute it. Wording checked at quoteinvestigator.com.
- G. Cybenko, Math. Control Signals Syst. 2, 303 (1989); Hornik, Stinchcombe, White, Neural Networks 2, 359 (1989): the theorem for many inputs.
- M. Telgarsky, arXiv:1602.04485: depth against width with the tent map.
- D. Yarotsky, arXiv:1610.01145: the square from tents (problem 6).
- MADBase digits. Moon distance 384400 km (mean); paper of .1 mm folded 42 times is 439800 km.

## Do not claim
- that Minsky and Papert proved networks useless, or that they alone stopped the field.
- that the smallest closed boundary is a triangle: with three neurons it has up to six corners.
- that depth always helps: the tent map is a special example.
- that the theorem tells how many neurons or how to find the weights.
- that ten neurons are always 10 % wrong: with least squares 9.6 %; with the loss of L9 3.7 %.
- that a dead rectifier stays dead in every network: it does if its sum is negative for all examples and nothing before it changes.
- that 28 % is a law: it depends on how the starts are drawn (net.py).
- that the cost of two weeks is exact: measured on one computer (.026 s for one run over 60000 pictures).
