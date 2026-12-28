# Lecture 18: why does a network forget?
Message: a network is able to keep a letter, but training on long texts does not reach the weights that keep it: the return to a stable fixed point protects the state from noise and makes the gradient vanish. A gate makes the state a weighted average; the factor per step gets the term 1 - z.
Order: puzzle (hungry he or she; the first letter after T letters without meaning) - recurrent network, hidden state - one neuron, fixed points, double well, mean-field magnet - backpropagation through time, vanishing and exploding gradient, clipping - gate, LSTM, GRU - fixed-length vector, pigeonhole, encoder and decoder - board.
Debt paid (words of L17): how does the network know the order of the words. Open (for L20): how does the network return to a distant word without putting the whole text in one vector.
Numbers of 407: mean z at the letters without meaning after training, T = 40: .205 (seed 0), .246 (seed 1); factor (1 - z) + z s with s about 1/6 gives about .8 and .8^20 about 1 %. T = 100: .289.

## Sources, with the exact part
- Bengio, Simard, Frasconi, IEEE Trans. Neural Netw. 5, 157 (1994), abstract: "a trade-off between efficient learning by gradient descent and latching on information for long periods". Title only on the board.
- Hochreiter, Schmidhuber, Neural Comput. 9, 1735 (1997). Title only. Hochreiter's thesis of 1991 (shown in L6) had the vanishing first.
- Cho et al. 2014, arXiv 1406.1078: the gate with one number z and 1 - z (our cell is theirs without the reset gate).

## Do not claim
- that the plain network can never learn 20 letters: ours did not in 4000 steps, three starts. Started as a rotation it learned 20 (two of three starts) and not 40.
- that the learned gates are shut: they stand at about .2 (T = 40). The state is held by stable fixed points, not by a shut gate.
- that a gate cures everything: it makes the forgetting slow, tau = 1/z.
- that Bengio et al. were the first to see the vanishing (Hochreiter 1991).
- that 16 numbers can hold only 2 digits by law: the count of states is the law, the rest is what our training reached.
- that w = 1 is the Curie temperature of a real magnet: it is the mean-field equation.
- the network of line 005 is one network (seed 0): 93 % with 60 letters.
