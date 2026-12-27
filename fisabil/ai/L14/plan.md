# Lecture 14: making training work
Message: what passes through many layers is multiplied many times, so keep every factor close to one.
Order: puzzle (three networks, one number) - chain reaction, loudness, the two of 2/n, same factor backward, nine starts - levelling, scale drops out, both walls gone, price, honest "why" - sleepers: who, counting, small steps do not wake, levelling wakes, no guarantee - units, slope over its usual size, two memories, signal over noise, loss times 100, three walks - cooling, all tools, three checks - board.
Debts paid: sleeping rectifier (L11), fading message (L12), a step for each parameter (L8). Open: a neuron that does not care about the place (L15).

## Sources, with the exact part
- He, Zhang, Ren, Sun, arXiv:1502.01852: the start for rectifiers.
- Ioffe, Szegedy, arXiv:1502.03167, abstract: "Batch Normalization allows us to use much higher learning rates and be less careful about initialization."
- Santurkar, Tsipras, Ilyas, Madry, arXiv:1805.11604, abstract: the smoother landscape, not the shift of the inputs, as the reason.
- Kingma, Ba, arXiv:1412.6980: Adam.

## Do not claim
- that Adam is always better (well tuned, the three are close), or that every large model uses exactly Adam ("or its sisters").
- that the reason why levelling helps is settled.
- that cooling gained much here (1.6 to 1.5 %); the speed came from the large step.
- that a sleeper can never return under levelling: two did.
- that the bias put the neuron to sleep: its weights did.
- that learning a hundred pictures proves the program right: a wrong walk back passes it too (problem 8). Failure is the sign.
- that a first loss of ln 10 proves a good start: the dead network has it too.
- the window .7 to 1.2 belongs to this network, eta = .05 and 500 steps.
- the full run warms the step up over the first 200 steps (notes, section 5); the lecture shows only the cooling.
- the test envelope had been opened before, for the network of Lecture 13; nothing was chosen with it.
