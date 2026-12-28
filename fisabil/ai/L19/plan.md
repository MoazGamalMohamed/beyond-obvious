# Lecture 19: what is the next word?
Message: a language model gives every possible next word its probability, and the mean surprise says which model is better. A counting model gets worse when the context is long, because most long contexts are new; a network goes on, because similar words have similar vectors.
Order: puzzle (three sentences to finish, the language model) - Markov and Shannon, a model that counts - mean surprise, entropy, relative entropy, free energy, compression - a longer context - a language model with a network, what it learned unasked - the limits of the model - board.
Open debts, both for L20: how to go back to a far word without one vector for the whole text (from L18); the matrix of products between the words (from L3).

## Sources, with the exact part
- Hayes, Am. Sci. 101, 92 (2013): Markov's count of 1913: 20 000 letters, 8638 vowels, 1104 pairs of vowels, hence .128 and .663.
- Shannon, BSTJ 27, 379 (1948), section 3: the book opened at random. BSTJ 30, 50 (1951): .6 to 1.3 bits per letter for English.
- Bengio et al., JMLR 3, 1137 (2003): word vectors, network, probabilities. Title only on the board.
- Saffran, Aslin, Newport, Science 274, 1926 (1996): 8 months, two minutes, 1.0 inside a word and 1/3 across.
- Text: Arabic Wikipedia, dump of 1 November 2023, first file.

## Do not claim
- that every chat model learns only this way (they are also trained afterwards, L26).
- that the text says the sun goes round the earth: all three places deny it. Four places are an example, not statistics.
- that the cutting finds all words: 64 % of the borders, 40 % of the cuts are right, against 32 % and 20 % at random; "al" is cut off alone.
- that a counting model can never do better than ours (better smoothing exists), only that ours stops at k = 6 with this text.
- that the next letter is the next word: the theorems are the same, the numbers are for letters.
- that infants carry a count table.
- the entropy of Arabic: we do not know it, we only have numbers above it.
