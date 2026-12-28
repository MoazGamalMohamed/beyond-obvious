# Lecture 21: self-attention, positional encoding, heads, two layers
Message: the vector of a word is computed from all the words of its sentence, for all words at the same time; the position is written with sine and cosine; two answers need two heads; a query that must depend on other words needs two layers.
Order: puzzle (the bag and the car) - self-attention, matrix of weights, add do not replace - positional encoding, rotation - previous and next name, two heads - the bag solved by two layers - the cost - board.
Debt paid: order (L20), one vector for several meanings (L17). Open: how to put a hundred layers so that training stays possible, and the nonlinear function applied to each vector (L22).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), sections 3.2.1, 3.2.2, 3.5 (sines and cosines; "for any fixed offset k, PE(pos+k) can be represented as a linear function of PE(pos)").
- Levesque, Davis, Morgenstern, KR 2012: the exam. Our sentence is the Arabic form of their trophy and suitcase.
- Kocijan et al. (2201.02387): when machines passed it (large language models, about 2019).
- Dong, Cordonnier, Loukas 2021 (2103.03404): attention without adding loses the differences.
- Su et al. (2104.09864): rotating query and key by the angle of the position. Touvron et al. 2023 (2302.13971), section 2.2: LLaMA uses it.
- Clark, Khandelwal, Levy, Manning 2019 (1906.04341): heads of BERT (12 x 12). Head 8-10: direct objects to their verbs, 86.8 %; head 8-11: determiners to nouns, 94.3 %; head 5-4: mentions to what they refer to, 65 % (nearest mention 27 %, rules 69 %). "There is no single attention head that does well at syntax".

## Do not claim
- one layer can never solve the example: proved for ONE head. Eight heads found a way round after thousands of training steps (99 %, seed 2); four heads did not (four tries). Theorem and problem 7 say it.
- one head can never tell before from after: proved for weights that depend on the positions only and with a name outside the sentence (problem 5 shows the trick without it).
- our network understands bags: one form of sentence, things are numbers.
- it always solves the example this way: in one of three starts the word "it" gathers the adjective itself in the first layer.
- "nine in a hundred" is 1/11, the other names of the sentence.
- attention is always more expensive than a recurrent network: the scores need n^2 d against n d^2.
- one attention step with the untrained vectors separates the two meanings of «عين»: it only leans. The numbers are in sim/more.py; in the encyclopedia the word is mostly «عُيِّن» (appointed).
