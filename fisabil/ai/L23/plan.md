# Lecture 23: how a GPT model generates text
Message: train the model under the conditions in which it will work: what it does not know when it generates, it must not see when it trains. The causal mask does this; the rest of the model (embedding matrix, transformer layers, softmax) is known.
Order: puzzle (two networks, one has 99 of 100 in the test and generates no words: data leakage) - the causal mask (before the softmax; energy without limit in the Boltzmann distribution; causality of a pendulum; T training examples in one computation) - from text to vectors (words, letters, pieces; bytes; positions) - from vectors to probabilities (the same matrix, four equations, probabilities after every layer) - training and generating (check before training, autoregression, stored keys and values, full window) - the number of weights (GPT-2 counted exactly, GPT-3, sparse attention, newer models, BERT).
Debt paid: "how do we make the weights of the later words zero?" (L22, same words). Open: "how does the model learn the language from text alone?" (L24, pay with the same words).

## Sources, with the exact part
- Vaswani et al. 2017 (1706.03762), section 3.2.3, third item: masking out (setting to minus infinity) all values in the input of the softmax; section 3.4: one matrix for embedding and output.
- Radford et al. 2019 (GPT-2), section 2.2 and 2.3: byte pair encoding on bytes, 50,257 pieces, context 1024, layer normalization moved to the input of each part. Text: web pages with other languages filtered.
- Gage 1994; Sennrich, Haddow, Birch 2016 (1508.07909): merging the most frequent pair.
- Press, Wolf 2017 (1608.05859): the same matrix at input and output.
- Brown et al. 2020 (2005.14165), table 2.1: 96 layers, 12288, 96 heads, 175 billion; context 2048.
- nostalgebraist 2020 (logit lens); Belrose et al. 2023 (2303.08112).
- Devlin et al. 2018 (1810.04805): uses earlier and later words, hides 15% of the pieces.
- Su et al. 2021 (2104.09864): rotation of query and key.
- Brown et al. 2020, section 2.1: alternating dense and locally banded sparse attention, as in Child et al. 2019 (1904.10509): half of the layers.
- Zhang, Sennrich 2019 (1910.07467): root mean square normalization.
- GPT-2 small: the paper says 117 million; the released model has 124 million (note of OpenAI in the repository gpt-2). We count the released model.
- OpenAI, 30 Nov 2022: ChatGPT is fine-tuned from a model in the GPT-3.5 series. Its size is not published.

## Do not claim
- a network without the mask learns nothing: at the last letter, where the answer is not in its input, it has 36 of 100.
- the first network generates no word at all: most of what it generates is not words.
- a mask after the softmax can never work: with a second division by the sum it is the same on paper, but not in the numbers of a computer.
- the pieces are prefixes and roots: "wal-m" is a piece. The program counts how often a pair comes.
- Arabic always needs four times as many pieces: 34 against 9 is one sentence and the pieces of GPT-2. In newer models the difference is smaller.
- stored keys and values make generating free: the new piece still needs a score with every earlier piece.
- today's models are GPT-2 made larger: positions, normalization and the feed-forward network have changed; the structure has not.
- how many weights ChatGPT has.
- 12 L d^2 is the number of all weights: it is the number in the layers, without the embedding.
