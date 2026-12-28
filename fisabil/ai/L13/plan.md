# Lecture 13: a network that reads handwriting
Message: the network learns from its training data alone. A large confidence does not show that a picture resembles these data.
Order: puzzle (five read as zero; the size was lost when every digit was scaled to one box) - batch size, gradient noise proportional to 1/sqrt(B), error against pictures and against time, Brownian motion and effective temperature - three sets of different writers, network, loss and delta, code, validation set for width and stopping, one test, confusion matrix - weights as pictures, their change as a sum of training pictures, 57 pixels without ink, neurons removed, distributed representation, new coordinates - derivative with respect to the picture, signs, random signs against signs of the derivatives, lamp and laser, adversarial example - shift, data augmentation, confidence, noise pictures, calibration, overconfidence, temperature scaling, limit on the confidence, checks - board.
Debts paid: none of the ledger; answers the question of Lecture 9 whether a hidden layer lowers the confidence on noise pictures (no: 89 to 97 per cent). Open: dead rectifier, vanishing gradient (L14), a neuron that does not care about the place (L15).

## Sources, with the exact part
- Goodfellow, Shlens, Szegedy, arXiv:1412.6572, abstract: "the primary cause of neural networks' vulnerability to adversarial perturbation is their linear nature".
- LeCun, Bottou, Bengio, Haffner, Proc. IEEE 86, 2278 (1998), abstract: the check reader "is deployed commercially and reads several million checks per day". Section on rejection: business checks 82 % correct, 1 % errors, 17 % rejected.
- Guo, Pleiss, Sun, Weinberger, ICML 2017: modern (deep) networks are poorly calibrated, mostly overconfident; temperature scaling = one number chosen on the validation set.
- MADBase, datacenter.aucegypt.edu/shazeem: 700 writers, "Writers of training set and test set are exclusive"; digits normalized to a box of 20 x 20.

## Do not claim
- that .95 or .1 are laws: they are for this network. Mean confidence on the noise pictures 97 per cent (median 99); after temperature scaling 96.
- that every neuron detects a feature that we can name; for most we find no simple description.
- that the linear picture explains every adversarial example; it is the explanation of the 2014 paper, and later work adds others.
- that the full gradient is never useful, or that gradient noise is always good.
- that T proportional to eta/B is a real temperature: it holds near a minimum, for small eta (proof for one parameter in the notes).
- the picture of the new coordinates shows three digits (0, 5, 7) in the two widest directions only.
- that the network trained on shifted pictures works for every shift: at six pixels its error is 55 % again.
- the 1998 bank machine is not our network: it had convolutions and a graph for whole amounts.
