# Lecture 17: a word is a vector
Message: the meaning of a word is measured from its neighbours. A neuron trained only to tell a pair of the text from a random pair ends with a dot product equal to the pointwise mutual information minus ln 5.
Order: puzzle (the zamhaf) - one-hot encoding carries no meaning - neighbours, chance, ln of the ratio, potential of mean force and the Boltzmann distribution - negative sampling, its gradient, its minimum proved and tried, the power 3/4 - neighbours of coffee, from a country to its capital, the condition of the test - what the embedding does not measure - board.
Debt paid: how do we put a word into a network whose inputs are numbers (L16). Open: how does the network know the order of the words (L18).

## Sources, with the exact part
- Firth 1957, p. 11: "You shall know a word by the company it keeps!"
- Levy, Goldberg, NeurIPS 27 (2014): the minimum of the loss is at ln(P/q) - ln k. We prove it again and test it.
- Mikolov et al. 2013 (N13-1090; arXiv 1310.4546): negative sampling, the power 3/4, king - man + woman.
- Linzen 2016, arXiv 1606.07736: the words of the question are usually forbidden as answers.
- Mikolov et al. 2013 (arXiv 1301.3781): the program word2vec and the direct question with a tree over the lexicon; negative sampling is in 1310.4546.
- Reimers, Gurevych 2019 (arXiv 1908.10084): one vector for a whole sentence, for search by meaning.
- Ours: sim/stiff.py. A pair met N times is a spring with 1/K = 1/N + 1/(kE); K agrees with the second difference of the loss to 1e-7; the vectors of the springs alone have the dot products of the trained vectors (correlation .954 at d = 5, .999 at d = 40).
- Arabic Wikipedia 2023-11-01, first file, CC BY-SA: named in the text of the film.

- Ours: counts of the text, wiki/vocab.json: «في» 3,087,000 and «القهوة» 1,255: ratio 2460; to the power 3/4: 349.

## Do not claim
- that sums and differences are a law: 55 % with the words of the question forbidden, 34 % otherwise. king - man + woman gives "the king" first.
- that near means the same meaning (cold and hot).
- that the vectors know the world: they know this text.
- that a product of zero means "no relation": the pair was just not counted.
- that the vectors of the large model obey the theorem exactly: correlation .83. The exact test is with 60 words.
- that the horizontal direction in the flat picture was found by the computer: we chose the mean step; only the vertical one is free.
- that an invented word is always found. 100 of 100 is one run with a hundred words that appear between 1000 and 20000 times.
- no political names in the neighbours (the vector of «الأسد» gives them): not shown.
- that the spring holds far from the bottom: the loss of a pair is a parabola only near its rest point (problem 9 of the notes shows a factor of two).
- that every vector of a rare word is longer: the lengths 2.75 and 3.50 are means of our run, over the 100 commonest and the 10,000 rarest words.
- that the search "car" -> "truck" was run on texts: we show the closeness of the two vectors (.84), and of doctor and surgeon (.75).
