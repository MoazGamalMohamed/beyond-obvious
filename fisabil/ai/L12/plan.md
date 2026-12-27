# Lecture 12: backpropagation and the chain rule
Message: do not push every parameter to see the needle; pull the needle once and feel all the parameters. Forward is motion, backward is force.
Order: puzzle (machine of levers, 25450 parameters, two weeks) - three levers, chain rule, sum over paths, 10^20 paths - one number per neuron, narrower end, order of matrix products - the lamp network with one wrong weight by hand - four lines, virtual work, check of all slopes - bill, theorem, 1000 steps in 42 s, memory, fading message, history - board.
Debts paid: price of the slope (L11). Open: sleeping rectifier (L11), message that fades (both L14).

## Sources, with the exact part
- A. Griewank, Documenta Math., Extra Volume ISMP, 389 (2012): Linnainmaa "says the idea came to him on a sunny afternoon in a Copenhagen park in 1970"; found by others; memory; small multiple of the cost.
- Rumelhart, Hinton, Williams, Nature 323, 533 (1986): title; abstract: "create useful new features".
- Baur, Strassen (1983): price of all partial derivatives. The proof in our notes is only for multiplications in a layered network (factor 3).
- MADBase digits.

## Do not claim
- that one person invented it, or that it was unknown before 1986.
- that the slope finds the guilty weight: in the example the wrong weight has the smaller share.
- that 42 s or 2.4 are laws: measured on one computer with four cores (float32). Two weeks = 1000 steps by the definition (L11).
- that sigma always fades by 4^10: only if the weights do not make up for it. The rectifier keeps its message only with well chosen weights (spread sqrt(2/n), L14).
- that the brain learns this way.
- that the walk back is numerically free: the rounding of float32 limits the check, so the check is made in 64 bits.
