# Lecture 20: attention, a weighted average chosen by a query
Message: keep a vector for every word and learn how to search among them. A query, keys, values, a weighted average.
Order: puzzle (79 is read nine first; one fixed-length vector fails with eight numbers) - query, key, value, softmax, Boltzmann - the root of d, covariance, the matrix of products - attention in a network, units before tens - the short path of the gradient - Hopfield, capacity, cost, order is not seen - board.
Debts paid: how the network goes back to a far word without one vector for the whole text (L18, L19); the matrix of products between words (L3). Open: how attention knows the order of the words (L21).

## Sources, with the exact part
- Bahdanau, Cho, Bengio 2014 (arXiv 1409.0473): one fixed-length vector fails for long sentences, attention does not. Title only on the board.
- Vaswani et al. 2017 (1706.03762), section 3.2.1: scaled dot-product attention and the reason for the root (footnote on the variance).
- Nadaraya, Theory Probab. Appl. 9, 141 (1964); Watson, Sankhya A 26, 359 (1964): a value between measured points as an average, the nearer the heavier. With keys of one length the weights of a Gaussian of width l are those of attention at temperature l^2 (theorem 2 of the notes).
- Sentence "what does not fluctuate does not respond": linear response, the covariance of keys and values over the root of d (theorem 5 of the notes, checked by moving the query).
- Hopfield, PNAS 79, 2554 (1982). Ramsauer et al. 2020 (2008.02217): attention is one step of a Hopfield network with an exponential.
- Jain, Wallace 2019 (1902.10186): weights are not always an explanation.

## Do not claim
- that one vector can never learn eight numbers: 6000 steps, 64 numbers in the hidden state, three starts.
- that attention solves length altogether: with nine numbers (learned up to eight) it falls to 87 %.
- that Bahdanau's score is the dot product: theirs is a small network; the dot product with the root is Vaswani's.
- that Hopfield's network is only one step: his repeats it. We measure one step.
- that attention stores more in the same place: it keeps all keys, n x d numbers.
- the distance does not enter the equation of attention; the network can still depend on it through the query.
