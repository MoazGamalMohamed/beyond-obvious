# Lecture 30: search and tools. Facts checked on the web Dec 27 2026
- Lewis et al., NeurIPS 2020 (arXiv:2005.11401), RAG: Wikipedia of Dec 2018 cut into about 21 million passages of 100 words; score = dot product of two vectors (question, passage); Natural Questions exact match 44.5 % (RAG-Sequence) against 34.5 % for a closed-book T5 with 11 billion parameters.
  Index swap: 82 heads of state changed between 2016 and 2018. Index of the right year: 70 % (2016) and 68 % (2018) right. Index of the wrong year: 12 % and 4 %. The memory is changed without training.
- Liu et al., TACL 2024 (arXiv:2307.03172), Lost in the Middle: GPT-3.5-Turbo, 20 passages: 75.8 % if the right one is first, 53.8 % in the middle, 63.2 % last; without any passage 56.1 %.
- Schick et al., NeurIPS 2023 (arXiv:2302.04761), Toolformer: a call is kept only if it lowers the surprise of the text that follows (threshold 1.0; 0.5 for the calculator); GPT-J 6.7B: ASDiv 7.5 -> 40.4 %, SVAMP 5.2 -> 29.4 %, MAWPS 9.9 -> 44.0 %; GPT-3 175B: 14.0, 10.0, 19.8 %.
- Yao et al., ICLR 2023 (arXiv:2210.03629), ReAct: thought, action, observation in one text; ALFWorld +34 points, WebShop +10 points over imitation and reinforcement learning.
- Greshake et al. 2023 (arXiv:2302.12173): indirect prompt injection; the page mixes data and orders.
- Weller et al., ICLR 2026 (arXiv:2508.21038), limits of one vector per passage: if every pair (k-subset) out of n passages must be found by some question with margin g, then d >= log C(n,k) / log(1 + 1/g). LIMIT data: single-vector models stay under 20 % recall@100 with 50 000 passages, BM25 almost perfect.
- Spaerck Jones 1972 (J. Documentation 28, 11): rare words weigh more, idf = log N/n; BM25 (Robertson et al.).
