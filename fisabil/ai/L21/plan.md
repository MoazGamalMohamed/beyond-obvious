# Lecture 21: self-attention, places, heads, two looks
Message: a word does not carry its meaning with it, it asks its neighbours. All ask all in one step; the place is a clock; two questions need two heads; a question that waits for an answer needs two looks.
Order: puzzle (the bag and the car) - meeting round a table, table of weights, add do not replace - seats, clocks - neighbours game - the bag solved by two looks - the bill - board.
Debt paid: order (L20). Open: how do we build a tower of looks, who thinks about what was heard (L22).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), sections 3.2.1, 3.2.2, 3.5 (sines and cosines; "for any fixed offset k, PE(pos+k) can be represented as a linear function of PE(pos)").
- Levesque, Davis, Morgenstern, KR 2012: the exam. Our sentence is the Arabic form of their trophy and suitcase.
- Kocijan et al. (2201.02387): when machines passed it (large language models, about 2019).
- Dong, Cordonnier, Loukas 2021 (2103.03404): attention without adding loses the differences.
- Su et al. (2104.09864): turning query and key by the place.

## Do not claim
- one look can never solve the riddle: proved for ONE head. Eight heads found a way round after thousands of lessons (99 %, seed 2); four heads did not (four tries). Theorem and problem 7 say it.
- one head can never tell before from after: proved for weights that depend on the places only and with a name outside the sentence (problem 5 shows the trick without it).
- our network understands bags: one mould of sentence, things are numbers.
- it always solves the riddle this way: in one of three starts the word "it" gathers the adjective itself in the first look.
- "nine in a hundred" is 1/11, the other names of the sentence.
- attention is always more expensive than a memory: n^2 d against n d^2.
