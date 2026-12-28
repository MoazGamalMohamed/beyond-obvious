# Lecture 12: backpropagation and the chain rule
Message: there are many parameters and one loss. So begin at the loss: one backward pass gives every derivative. In a machine of levers, motion passes forward and force passes backward (virtual work).
Order: puzzle (machine of levers, 25450 parameters, two weeks) - three levers, chain rule, sum over paths, 10^20 paths - sensitivity delta of a neuron, one layer back, every weight used once, order of a product of matrices - the network of the staircase lamp with one wrong weight by hand - four equations, transpose, virtual work, check of all derivatives - measured cost, bound of three, 1000 steps in 42 s, memory, vanishing gradient, history - board.
Debts paid: chain rule in a deep network (L4), cost of the gradient (L11). Open: dead rectifier (L11), vanishing gradient (both L14).

## Sources, with the exact part
- A. Griewank, Documenta Math., Extra Volume ISMP, 389 (2012): Linnainmaa "says the idea came to him on a sunny afternoon in a Copenhagen park in 1970"; found by others; memory; small multiple of the cost.
- Rumelhart, Hinton, Williams, Nature 323, 533 (1986): title; abstract: "create useful new features".
- Baur, Strassen (1983): price of all partial derivatives. The proof in our notes is only for multiplications in a layered network (factor 3).
- MADBase digits.

## Do not claim
- that one person invented it, or that it was unknown before 1986.
- that the derivative finds the wrong weight: in the example the wrong weight has the smaller derivative.
- that 42 s or 2.4 are laws: measured on one computer with four cores (float32). Two weeks = 1000 steps by the definition (L11).
- that delta always shrinks by 4^10 with the sigmoid: only if the weights do not make up for it. With rectifiers delta keeps its size only with well chosen weights (spread sqrt(2/n), L14).
- that the brain learns this way.
- that the backward pass is free of rounding: the rounding of float32 limits the check, so the check is made in 64 bits.
