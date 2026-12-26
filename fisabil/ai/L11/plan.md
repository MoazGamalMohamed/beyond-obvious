# Lecture 11: from one neuron to a network
Message: the neuron draws a line; the network changes the world in which the line is drawn. The bend is what makes many layers more than one.
Order: puzzle (lamp of the stairs, 0 of 1000, then a bend, 68 %) - two questions, hidden layer, exclusive or by hand, new coordinates - layers without a bend merge, activation function, rectifier - every curve is bends, the thrown ball M h^2/8, universal approximation - depth folds, 2^k pieces - learned fence, sleeping rectifier, random questions on the digits, price of the slope - board.
Debts paid: exclusive or (L1), questions that the machine learns (L10). New: price of the slope (L12), sleeping rectifier (L14).

## Sources, with the exact part
- M. Minsky, S. Papert, Perceptrons (1969), pp. 231-232: "our intuitive judgment that the extension is sterile". They called it an important research problem to prove or refute it. Wording checked at quoteinvestigator.com.
- G. Cybenko, Math. Control Signals Syst. 2, 303 (1989); Hornik, Stinchcombe, White, Neural Networks 2, 359 (1989): the theorem for many inputs.
- M. Telgarsky, arXiv:1602.04485: depth against width with the tent map.
- D. Yarotsky, arXiv:1610.01145: the square from tents (problem 6).
- MADBase digits. Moon distance 384400 km (mean); paper of .1 mm folded 42 times is 439800 km.

## Do not claim
- that Minsky and Papert proved networks useless, or that they alone stopped the field.
- that the smallest fence is a triangle: with three neurons it has up to six corners.
- that depth always helps: the tent is made for folding.
- that the theorem tells how many neurons or how to find the weights.
- that ten neurons are always 10 % wrong: with least squares 9.6 %; with the loss of L9 3.7 %.
- that a sleeping rectifier can never wake up in every network: if it sleeps for all examples and what comes before it does not change.
- that 28 % is a law: it depends on how the starts are drawn (net.py).
- that the price of two weeks is exact: measured on one computer (.026 s for one run over 60000 pictures).
