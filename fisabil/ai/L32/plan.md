# Lecture 32: smaller and cheaper. Facts checked on the web Dec 27 2026
- Rounding to a grid of step D adds an error of variance D^2/12 (Bennett 1948, Bell Syst. Tech. J. 27, 446): 4 times smaller error power for every bit, 6 dB.
- Dettmers & Zettlemoyer, ICML 2023 (arXiv:2212.09720): more than 35 000 experiments, 19 million to 176 billion parameters: for a fixed number of bits, 4 bits per weight is almost always the best.
- Hinton, Vinyals & Dean 2015 (arXiv:1503.02531): MNIST test errors: large net 67, small net alone 146, the same small net taught by the large net's probabilities at temperature 20: 74. Without a single picture of the digit 3 in its lessons: 206 errors, 133 on the 1010 threes; after raising one bias by 3.5: 109 errors, 14 on the threes.
- Shazeer et al., ICLR 2017 (arXiv:1701.06538), mixture of experts: gate = softmax of the k largest scores; balance losses; up to 131 072 experts, 137 billion parameters.
- DeepSeek-V3, Dec 2024 (arXiv:2412.19437): 671 billion parameters, 37 billion used for each piece, 14.8 trillion pieces of text, 2.788 million hours of H800 cards.
- Leviathan, Kalman & Matias, ICML 2023 (arXiv:2211.17192), speculative decoding: keep the draft x with chance min(1, p(x)/q(x)), otherwise draw from the normalised max(0, p - q): the result is distributed exactly as p; alpha = sum min(p, q); pieces per run (1 - alpha^(g+1))/(1 - alpha); T5-XXL 2.3 to 3.4 times faster with the same outputs.
- Horowitz, ISSCC 2014: energy of an operation against energy of fetching a number from the main memory (table to be read from the figure before use).
