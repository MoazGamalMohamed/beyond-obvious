# Lecture 30: search, then answer (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about an hour and a half on four cores (430 MB of texts are brought once)
    python run_all.py out stored     no training: figures and notes from the results kept in results/

And a complete small Arabic search engine for your own texts, which needs nothing but Python:

    python sim/engine.py FOLDER "your question"

Needed: Python 3 with numpy, scipy, torch, matplotlib, pyarrow. No graphics card. For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/engine.py | the search engine: words without vowels and glued pieces, index, score BM25 | K1, B, SIZE (words of a page) |
| sim/get.py | brings Arabic Wikipedia (dump of 1 November 2023, CC BY-SA) and the Arabic questions of TyDi QA (Apache 2.0) | |
| sim/words.py, pairs.py, vectors.py | the word vectors of Lecture 17, made again | steps |
| sim/library.py | 262 144 pages of about 100 words, 14 805 training questions, 921 test questions, the right page of each | PAGES, SIZE |
| sim/law.py | how many words does a question need to point at one page? measured against exp(−exp(−x)) | N, m (words) |
| sim/search.py | the right page first of N: by words (BM25), by vectors before and after training, by both | k1, b, batch, steps |
| sim/ranks.py | the place of the right page of every question in the whole library | |
| sim/merge.py | longer and longer pieces, one vector each | pieces, m |
| sim/wall.py | vectors drawn by lot: how many facts does one vector carry? against the exact chance | d, N, m |
| sim/curve.py | four numbers per page find every pair of pages; how tiny is the margin; what noise does | n, noise |
| sim/reader.py | a machine that knows nobody learns to read a page, with one floor and with two; exact ceiling of the one-floor answer | m (people), steps, h (heads) |
| sim/calls.py | a machine that learns by itself when to ask the library (the rule of Toolformer) | cost c = 1, S (how unequal the people are), seed |
| sim/gpt.py | the machine of Lecture 23 (GPT-2 architecture) | V, T, d, h, L |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| one floor, pages of 8 people, new names | 0.2825: says the most common month of the page (exact) | R1NEW |
| two floors, new names | reading is possible (notes, theorem 4) | R2NEW |
| the library is exchanged | the answers follow the new pages | SWAP |
| words dealt to the pages by lot | exp(−exp(−x)), x = Σ ln(N/n_w) − ln N, for N = 10³, 10⁴, 10⁵ | on one curve, no fitted number; real pages a little lower |
| right page first of 262 144, 921 questions | | words 0.34, vectors 0.28, both 0.40; among the first 20: 0.71, 0.58, 0.77 |
| m facts in one vector, d = 100 | exact chance (cap of the sphere); rule m* = d/(2 ln N) | counts within 0.02 of the exact chance |
| loudest of N wrong pages | sqrt(2 ln N / d), first term only | 0.248, 0.317, 0.373, 0.421 against 0.303, 0.372, 0.429, 0.480 |
| four numbers per page, all pairs of 1000 pages | smallest margin 0.0858 (2π/n)⁴ = 1.34e-10 | 1.34e-10, every pair found; with noise 1e-5 only 0.41 of them |
| people never met in the first text | N₁/N = 8.15 % (Good and Turing) | 8.15 % |
| asks the library, right answers | asks about the unknown only | CALLS |
