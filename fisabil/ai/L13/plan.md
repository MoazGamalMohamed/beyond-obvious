# Lecture 13: a network that reads handwriting
Message: a machine is a mirror of what we gave it. It knows what is inside, and does not know that anything is outside.
Order: puzzle (five read as zero; the size was erased when every digit was stretched to one box) - spoon and pot, mini-batch slope, root law, race, temperature - three sets of different people, code, width and pass by validation, test opened once - weights as pictures, sum of training pictures, dark dots, cutting - walk back to the picture, coherent sum, adversarial example - shift, augmentation, noise, softmax only compares, right to be silent, checks - board.
Debts paid: questions that the machine learns itself (L11). Open: sleeping rectifier, fading message (L14), a neuron that does not care about the place (L15).

## Sources, with the exact part
- Goodfellow, Shlens, Szegedy, arXiv:1412.6572, abstract: "the primary cause of neural networks' vulnerability to adversarial perturbation is their linear nature".
- LeCun, Bottou, Bengio, Haffner, Proc. IEEE 86, 2278 (1998), abstract: the check reader "is deployed commercially and reads several million checks per day". Section on rejection: business checks 82 % correct, 1 % errors, 17 % rejected.
- MADBase, datacenter.aucegypt.edu/shazeem: 700 writers, "Writers of training set and test set are exclusive"; digits normalized to a box of 20 x 20.

## Do not claim
- that .95 or .1 are laws: they are for this network. The network is sure about noise "zero 99 per cent" in the typical (median) noise picture.
- that every neuron has a question we can name; most have none.
- that the linear picture explains every adversarial example; it is the explanation of the 2014 paper, and later work adds others.
- that the exact slope is never useful, or that the trembling is always good.
- that T proportional to eta/B is a real temperature: it holds near the bottom of a valley, for small eta (proof for one dimension in the notes).
- the picture of moved points shows three digits (0, 5, 7) in the two widest directions only.
- that the network trained on moved pictures understands movement: at six dots it fails again (55 %).
- the 1998 bank machine is not our network: it had convolutions and a graph for whole amounts.
