# Lecture 18: why does a network forget?
Message: a network can remember, but cannot learn to: the valley that keeps a memory safe erases the message of the error. A door that is almost shut makes a level road for both.
Order: puzzle (hungry he or she; the key and the empty letters) - neurons that hear themselves - one neuron, two valleys, the magnet - the message walks back, the dilemma, measured - the door - how much fits, the queue - board.
Debt paid: how does it remember order (L17). Open: how does it look back without carrying everything (L20).

## Sources, with the exact part
- Bengio, Simard, Frasconi, IEEE Trans. Neural Netw. 5, 157 (1994), abstract: "a trade-off between efficient learning by gradient descent and latching on information for long periods". Title only on the board.
- Hochreiter, Schmidhuber, Neural Comput. 9, 1735 (1997). Title only. Hochreiter's thesis of 1991 (shown in L6) had the vanishing first.
- Cho et al. 2014, arXiv 1406.1078: the gate with one number z and 1 - z (our cell is theirs without the reset gate).

## Do not claim
- that the plain network can never learn 20 letters: ours did not in 4000 steps, three starts. Started as a rotation it learned 20 (two of three starts) and not 40.
- that the learned gates are shut: they stand at about .2 (T = 40). The memory is held by slow valleys, not by a shut door.
- that a gate cures everything: it makes the forgetting slow, tau = 1/z.
- that Bengio et al. were the first to see the vanishing (Hochreiter 1991).
- that 16 numbers can hold only 2 digits by law: the count of states is the law, the rest is what our training reached.
- that w = 1 is the Curie temperature of a real magnet: it is the mean-field equation.
- the network of line 005 is one network (seed 0): 93 % with 60 letters.
