# Lecture 14: making training work
Message: every layer multiplies its outputs by a factor, and delta by a factor; keep both factors close to one.
Order: puzzle (three networks, one number: the standard deviation of the first weights) - multiplication factor, mean square of a layer, the two of 2/n, the same factor in the backward pass, nine standard deviations - batch normalization: the length of the weight vector cancels, all nine values succeed, one picture alone, why it speeds up the training (two explanations, both measured in our networks) - dead rectifier: cause, how many, small steps do not help, batch normalization helps, no guarantee, leaky rectifier - units, derivative over its root mean square, two moving averages, signal-to-noise ratio, loss times 100, three methods - learning rate schedule, all methods, dropout, three checks - board.
Debts paid: dead rectifier (L11), vanishing gradient (L12), a step that suits each parameter (L8). Open: a neuron that does not care about the place (L15).

## Sources, with the exact part
- He, Zhang, Ren, Sun, arXiv:1502.01852: the initialization for rectifiers.
- Ioffe, Szegedy, arXiv:1502.03167, abstract: "Batch Normalization allows us to use much higher learning rates and be less careful about initialization." Figure 1: percentiles of the inputs of one neuron during training (measured again in our networks, sim/smooth.py).
- Santurkar, Tsipras, Ilyas, Madry, arXiv:1805.11604, abstract: the smoother landscape, not the shift of the inputs, as the reason. Their test of the loss along the gradient is repeated in our networks (sim/smooth.py).
- Kingma, Ba, arXiv:1412.6980: Adam; section 2.1 calls the ratio of the averages a signal-to-noise ratio.
- Srivastava et al., JMLR 15, 1929 (2014), Figure 10: benefit of dropout against the number of training pictures, values read off the figure.

## Do not claim
- that Adam is always better (with its best learning rate each, the three methods are close), or that every large model uses exactly Adam ("or methods close to it").
- that the reason why batch normalization helps is settled.
- that the learning rate schedule gained much here (1.6 to 1.5 %); the speed came from the large steps.
- that a rectifier can never be dead under batch normalization: two were.
- that the bias made the neuron dead: its weights did.
- that learning a hundred pictures proves the program right: a wrong backward pass passes it too (problem 8). Failure is the sign.
- that a first loss of ln 10 proves good first weights: the first network has it too.
- the range .7 to 1.2 belongs to this network, eta = .05 and 500 steps.
- in the run with all the methods the learning rate increases during the first 200 steps; the board shows it, the voice speaks only of the decrease.
- the test pictures had been used once before, for the network of Lecture 13; nothing was chosen with them.
- the first loss of the second network is about 1300 (an earlier version of the program cut it at 63).
