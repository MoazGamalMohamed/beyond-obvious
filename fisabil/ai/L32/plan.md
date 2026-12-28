# Lecture 32: smaller and cheaper. Facts checked on the web Dec 27 2026
- Rounding to a grid of step D adds an error of variance D^2/12 (Bennett 1948, Bell Syst. Tech. J. 27, 446): 4 times smaller error power for every bit, 6 dB.
- Dettmers & Zettlemoyer, ICML 2023 (arXiv:2212.09720): more than 35 000 experiments, 19 million to 176 billion parameters: for a fixed number of bits, 4 bits per weight is almost always the best.
- Hinton, Vinyals & Dean 2015 (arXiv:1503.02531): MNIST test errors: large net 67, small net alone 146, the same small net taught by the large net's probabilities at temperature 20: 74. Without a single picture of the digit 3 in its lessons: 206 errors, 133 on the 1010 threes; after raising one bias by 3.5: 109 errors, 14 on the threes.
- Shazeer et al., ICLR 2017 (arXiv:1701.06538), mixture of experts: gate = softmax of the k largest scores; balance losses; up to 131 072 experts, 137 billion parameters.
- DeepSeek-V3, Dec 2024 (arXiv:2412.19437): 671 billion parameters, 37 billion used for each piece, 14.8 trillion pieces of text, 2.788 million hours of H800 cards.
- Leviathan, Kalman & Matias, ICML 2023 (arXiv:2211.17192), speculative decoding: keep the draft x with chance min(1, p(x)/q(x)), otherwise draw from the normalised max(0, p - q): the result is distributed exactly as p; alpha = sum min(p, q); pieces per run (1 - alpha^(g+1))/(1 - alpha); T5-XXL 2.3 to 3.4 times faster with the same outputs.
- Horowitz, ISSCC 2014: energy of an operation against energy of fetching a number from the main memory (table to be read from the figure before use).

# Structure (Dec 28): one law of cost, then one section for each of its four numbers
Time of one letter when the weights must come from memory (roofline model, memory side): t = b N / (W m)
  b = bits of a weight, N = weights read for a letter, W = bits per second that memory delivers, m = letters served by one reading.
S0 opening: GPT-3 175e9 weights x 16 bits = 350 GB; Apple's on-device model ~3e9 weights at 2 bits (arXiv:2507.13575); three questions.
S1 where the cost goes: Han et al. 2015 Fig. 1 (45 nm, after Horowitz 2014): 32-bit float multiply 3.7 pJ, 32-bit DRAM read 640 pJ (170x).
   Our computer: W and F measured (sim/roof.py), one layer of 8192 x 8192 weights for B = 1 ... 2048 letters against max(2 n^2 B / F, 4 n^2 / W).
S2 rounding (quantization, knob b): Delta^2/12 (Bennett 1948), 6 dB per bit; outputs: variances add; exam rise = g.e + e.H.e/2 (Taylor; exact HVPs),
   law K/(2(2^b-1)^2): x4 per bit; groups of 64 against one grid per matrix; six models of L27 + big of L24: surprise against memory for b = 2 ... 16.
   Dettmers & Zettlemoyer 2023: 4 bits best for fixed total bits. Apple 2 bits by quantization-aware training.
S3 teacher and student (distillation, knob N): gradient p - q; hard gradient p - e_y has variance 1 - sum q^2 (sum q^2 = chance two draws agree, L31);
   student 0.35M weights, 1M letters: hard / soft / plenty (sim/teach.py). Hinton 2015 MNIST numbers; Salimans & Ho 2022: 8192 -> 4 steps (FID 3.0 CIFAR-10).
S4 experts (knob N read < N): Switch top-1, balance E sum f_i P_i >= 1 when f = P (Cauchy-Schwarz), 1/sum f^2 = effective number (participation ratio);
   dense 110 720 weights 267 008 ops/letter; experts 574 976 weights 269 056 ops/letter (torch counter). DeepSeek-V3 671B total, 37B active. Memory still holds all.
S5 draft and check (speculative decoding, knob m): keep with min(1, p/q), else max(0, p - q): exactly p (proof); kept share = sum min(p, q) = 1 - TV;
   letters per pass (1 - a^(g+1))/(1 - a); exactness test on ". في ال" 1e6 draws, lazy rule biased by TV 0.21; Chen et al. 2023: Chinchilla 70B, 4B draft, 2-2.5x.
S6 board, three questions, physics floor: Landauer kT ln 2 = 2.9e-21 J at 300 K (Berut et al. 2012), DRAM 2e-11 J per bit; brain ~1/5 of the body's
   energy at rest (Raichle & Gusnard 2002) = about 20 W of ~100 W; course ending.
Facts: Google 0.24 Wh median Gemini text prompt May 2025, 33x less than May 2024 (23x models, 1.4x utilization), arXiv:2508.15734.
