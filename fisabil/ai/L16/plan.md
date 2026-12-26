# Lecture 16: a network that recognizes pictures
Message: the meaning is in the arrangement; the large is built from the small, layer upon layer.
Order: puzzle (ba and nun) - the bag of patches, proof that the old network is blind - walk over the maps, a neuron made by hand, channels, small pooling - receptive field, rule and measurement - the way back, the network, halves exchanged, moved digits - opened: edges, tuning as in the cat, pieces, honest test, 2012 - board.
Debt paid: a network that knows how the pieces fit together (L15). Open: how does it read a word (L17).

## Sources, with the exact part
- Krizhevsky, Sutskever, Hinton, NeurIPS 25 (2012), abstract: 60 million parameters; a variant won ILSVRC-2012 with a top-5 test error of 15.3 % against 26.2 % of the second. Title and numbers only, no figure.
- Hubel, Nobel Lecture 1981: neurons that prefer a direction.

## Do not claim
- that the first layer HAD to learn edges: with a first layer from the lot (not trained) the test error is the same (0.95 % against 1.01 % and 0.88 %).
- that the bowl and dot are real handwriting: they are drawn by the program, with the dot far from the bowl. With a dot close to the bowl a patch sees both and the bag network can learn.
- that the layered network is invariant: its last step looks at fixed places. Moved by four points it errs in 32 %; after training on moved pictures 1.5 %.
- that saying "the old digit" on exchanged halves is an error in itself: the exchanged picture is no digit, or another one. It shows only who noticed.
- that every filter is an edge: 12 of 16 prefer a direction, three answer to any light, one is in between.
- that the network of 2012 was the first of its kind, or that its 60 million were trained on digits.
- test error with two starts: 1.01 % and 0.88 %. "ten in a thousand".
