# Lecture 29 «خطوة خطوة: لماذا يصيب أكثر إذا كتب؟»: plan, sources, what not to claim

**Question of the lecture:** the same machine, the same weights, the same question; it is right far more often if it writes its steps before the answer. The steps bring no information from outside. What do they bring?

## Sections
- S0 puzzle: Kojima et al. 2022 (NeurIPS, arXiv:2205.11916): "Let's think step by step" before the answer; MultiArith 17.7 % -> 78.7 %, GSM8K 10.4 % -> 40.7 % (text-davinci-002). Wei et al. 2022 (NeurIPS, arXiv:2201.11903): eight worked examples, PaLM 540B on GSM8K 17.9 % -> 56.9 %; no gain for small models.
- S1 the game of the cups: 5 cups, one ball, K = 24 swaps, a page of 16 different pieces. Same tower (Lecture 23), same labels; `direct` says the place after every swap but does not write it, `steps` writes it and reads it (sim/cups.py, sim/direct.py).
  A swap that nobody followed halves what we know: eigenvalue 1 - (4/10)(5/4) = 1/2 (sim/theory.py).
- S2 information or time? Steps are made from the question, so I(answer; steps | question) = 0 (data-processing inequality). What they bring is serial depth: L floors for each written piece; the written piece is the only way from the roof back to the ground floor.
  Shortcut: composition is associative, so a tree needs log2 k floors, but a table of 60 x 60 = 3600 pairs instead of 5 x 10 = 50. Theorems: Li, Liu, Zhou & Ma, ICLR 2024 (arXiv:2402.12875); Merrill & Sabharwal, ICLR 2024 (arXiv:2310.07923); Feng et al., NeurIPS 2023 (arXiv:2305.15408);
  Liu et al., ICLR 2023 (arXiv:2210.10749), shortcuts of depth O(log T); word problem of S5 is NC1-complete (Barrington 1989). Brown-Cohen, Lindner & Shah 2026 (arXiv:2603.09786): long serial computation must pass through the written chain.
- S3 errors and votes. A road of k steps is right with (1 - e)^k (Problems 13). The answer's chance is the sum over all roads that end there; a vote of n chains measures it. Wang et al. 2022 (arXiv:2203.11171): GSM8K +17.9 points. o1 (OpenAI, 12 Sep 2024): AIME 2024 74 % with one sample, 83 % with 64.
  Own test (sim/votes.py): the vote repairs the dice, not the ignorance (variance and bias of Lecture 10).
- S4 learning from the last answer alone. Careless teacher, e0 = 0.2. Imitation copies his error. Keep the chains whose last place is right, learn them, repeat: ε' = ε (1 − λ^(k−1)) / (1 + 4 λ^k), λ = 1 − 5ε/4 (a step keeps the place with chance λ, else forgets it and draws one of the 5 cups) (sim/theory.py exact, sim/learn.py with the network).
  STaR: Zelikman, Wu, Mu & Goodman, NeurIPS 2022 (arXiv:2203.14465). Policy gradient: Williams 1992. DeepSeek-R1-Zero: AIME 2024 15.6 % -> 77.9 % (Nature 645, 633-638, 2025; first preprint 71.0 %), reward = right or wrong answer and form only.
- S5 is the written reason the real reason? Change a written place by hand: the end follows the page (sim/touch.py). Large models: Turpin et al., NeurIPS 2023 (arXiv:2305.04388): answers moved to (A), accuracy down by up to 36 points, the explanation does not say why.
  Chen et al. 2025 (arXiv:2505.05410): the hint that was used is named in often fewer than 20 % of cases.
- S6 board, three questions, next lecture (search and tools).

## Do not claim
- That the steps bring information about the question, or that the machine "thinks" as we do.
- That a fixed number of floors can never do long questions: this rests on a conjecture of complexity theory (TC0 != NC1) that nobody has proved.
- That one floor joins only two pieces: the tree is one way, not a bound on what a trained tower does.
- That chain of thought helps every model and every question: Wei et al. see no gain below roughly 100 billion parameters.
- That votes always help: they lead to the machine's own most probable answer, right or wrong.
- That R1-Zero learned to reason from nothing: it started from a pretrained model of 671 billion parameters.
