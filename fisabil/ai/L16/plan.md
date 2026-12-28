# Lecture 16: a network that recognizes pictures
Message: a shape is its pieces and their arrangement; detect the pieces, then their arrangement, layer after layer.
Order: puzzle (ba and nun) - the bag of patches, proof that the old network cannot tell them apart - convolution over the maps, a neuron made by hand, channels, small pooling, padding, stride - receptive field, rule and measurement, paths, two small filters - backward pass, the network, halves exchanged, moved digits - the filters: edges, preferred orientation as in the cat, pieces, test with random filters, 2012, depth, transfer learning - board.
Debt paid: a network that knows how the pieces fit together (L15). Open: how do we put a word into a network whose inputs are numbers (L17).

## Sources, with the exact part
- Krizhevsky, Sutskever, Hinton, NeurIPS 25 (2012), abstract: 60 million parameters; a variant won ILSVRC-2012 with a top-5 test error of 15.3 % against 26.2 % of the second. Title and numbers only, no figure.
- Hubel, Nobel Lecture 1981: neurons that prefer a direction.
- Simonyan, Zisserman, arXiv:1409.1556, section 4.5: 19 weight layers, second place of ILSVRC-2014 with 7.3 % (seven networks together).
- He, Zhang, Ren, Sun, arXiv:1512.03385, introduction and section 4.1: 152 layers, 3.57 % (six networks together); Fig. 1: 56 plain layers have a larger TRAINING error than 20. The authors say that vanishing gradients are unlikely to be the cause: do not say that they are.
- Luo, Li, Urtasun, Zemel, arXiv:1701.04128: the effective receptive field; the middle of the field matters most. Our own check: sim/reach.py.
- Yosinski, Clune, Bengio, Lipson, arXiv:1411.1792: first layers are general, last layers specific.

## Do not claim
- that the first layer HAD to learn edges: with a random first layer (not trained) the test error is the same (0.95 % against 1.01 % and 0.88 %).
- that the bowl and dot are real handwriting: they are drawn by the program, with the dot far from the bowl. With a dot close to the bowl a patch holds both and the network of Lecture 15 can learn.
- that the layered network is invariant: the weights of its last layer are tied to fixed places. Moved by four points it errs in 32 %; after training on moved pictures 1.5 %.
- that saying "the old digit" on exchanged halves is an error in itself: the exchanged picture is no digit, or another one. It shows only who noticed.
- that every filter is an edge: 12 of 16 prefer a direction, three respond to any brightness, one is in between.
- that the network of 2012 was the first of its kind, or that its 60 million were trained on digits.
- that all of the gain of carried layers comes from what they learned: layers with random weights already give 7.5 % against 7.9 % from zero (fewer numbers to learn from 25 pictures); learning brings 7.5 to 5.9 %.
- that the carried layers always win by a quarter: at five pictures of each digit they won in ten trials of ten, 5.9 against 7.9 % on average; at ten pictures 3.7 against 4.8 %.
- test error with two starts: 1.01 % and 0.88 %. "ten in a thousand".
