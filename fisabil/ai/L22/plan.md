# Lecture 22: the transformer: feed-forward network, residual connections, layer normalization, in-context learning
Message: every layer adds its output to the vector instead of replacing it; so many layers can be trained, and two layers are enough to answer about a new name.
Order: puzzle (the next word after a made-up name) - feed-forward network (nonlinear function, hidden neuron = key and value) - residual connection (gradient, paths, Euler's method, residual stream) - layer normalization (scale, scores, random walk, before or after) - the whole layer, GPT-2's weights, the new name with one and two layers, the weight set to zero - what is left: the next word is in the input.
Debt paid: a hundred layers and the nonlinear function (L21). Open: how to make the weights of the later words zero (L23).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), section 3.1 and 3.3.
- He et al. 2015 (1512.03385), Fig. 1 and introduction: 56 layers have a larger TRAINING error than 20; not overfitting; the constructed solution of identity layers.
- Ba, Kiros, Hinton 2016 (1607.06450); Xiong et al. 2020 (2002.04745): normalization before the parts needs no long warm-up.
- Geva et al. 2021 (2012.14913), abstract: key-value memories, two thirds of the parameters.
- Olsson et al. 2022 (2209.11895), abstract: induction heads; causal evidence for small attention-only models, correlational for large ones.
- Hendrycks, Gimpel 2016 (1606.08415): GELU(x) = x Phi(x); GPT-2 uses it. Elhage et al. 2021 (transformer-circuits.pub): the "residual stream".
- Veit et al. 2016 (1605.06431): paths; Chen et al. 2018 (1806.07366): the Euler step.

## Do not claim
- attention cannot keep facts: it kept 73 % of 4000, 99 % of 600.
- a network without residual connections can never learn, or one without normalization can never learn with 32 layers: 500 training steps, one learning rate.
- our trained network uses the previous-word head of the proof: in its first layer the weight of the word before is a quarter LOWER, and setting it to zero makes the network better (79 to 99 %).
- our curve jumps like the one of the large models: it is flat for about 1500 training steps, then increases.
- it understands what a barber is: the answer is a word that it knows, the name is a random vector.
