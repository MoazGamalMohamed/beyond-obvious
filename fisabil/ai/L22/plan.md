# Lecture 22: the transformer block
Message: do not erase what you heard, add to it. A tower that adds can be high, and two floors are enough to learn a name from the page.
Order: puzzle (Zarambuq the barber, a made-up name) - who thinks (feed-forward part = questions and answers) - whispering against a notebook (residual) - the sound engineer (layer norm) - the whole block, GPT-2's weights, Zarambuq with one and two floors - what is left: the answer lies in front of every word.
Debt paid: a tower of looks (L21). Open: how to cover the future (L23).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), section 3.1 and 3.3.
- He et al. 2015 (1512.03385), Fig. 1 and introduction: 56 layers have a larger TRAINING error than 20; not overfitting; the constructed solution of identity layers.
- Ba, Kiros, Hinton 2016 (1607.06450); Xiong et al. 2020 (2002.04745): levelling before the parts needs no long warm-up.
- Geva et al. 2021 (2012.14913), abstract: key-value memories, two thirds of the parameters.
- Olsson et al. 2022 (2209.11895), abstract: induction heads; causal evidence for small attention-only models, correlational for large ones.
- Hendrycks, Gimpel 2016 (1606.08415): GELU(x) = x Phi(x); GPT-2 uses it. Elhage et al. 2021 (transformer-circuits.pub): the arrow as a shared board, "residual stream".
- Veit et al. 2016 (1605.06431): paths; Chen et al. 2018 (1806.07366): the Euler step.

## Do not claim
- attention cannot keep facts: it kept 73 % of 4000, 99 % of 600.
- a tower that replaces can never learn; or adding without levelling can never learn 32 floors: 500 lessons, one step size.
- our trained network uses the previous-word head of the proof: its first floor hears a quarter LESS from the word before, and cutting that link makes it better (79 to 99 %).
- our curve jumps like the one of the large models: it is flat for about 1500 lessons, then climbs.
- it understands what a barber is: the answer is a sign that it knows, the name is an arrow by lot.
