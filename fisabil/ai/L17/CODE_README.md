# Lecture 17: words as vectors, from scratch (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything: reads the text, counts, trains (about forty minutes, 5 GB of memory, 3 GB of disk)
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pyarrow. No graphics card. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License). The first run brings the text (Arabic Wikipedia, 1 November 2023, first file, CC BY-SA) from its source into data/.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/words.py | cuts the articles into words, gives every word a number | size of the vocabulary (20000) |
| sim/pairs.py | N(w, c): neighbours at most four places away | the four |
| sim/vectors.py | the training: vectors w and c, k random pairs for every pair of the text | d, k, power, steps |
| sim/small.py | theorem 1 where nothing is compressed: 60 words, d = 60, then 20, 10, 5, 2 | the words, d |
| sim/stiff.py | every pair as a spring: its constant against the second difference of the loss; pairs of small K against pairs of large K; the vectors found from the springs alone | the words, d |
| sim/ask.py | nearest vectors, sums and differences, all 1190 questions about 35 capitals | the list CAP |
| sim/facts.py | neighbours of coffee against chance, the flat picture, the vectors against the counts | |
| sim/twin.py | the invented words: half the places of 100 words rewritten, everything counted and learned again | K, the seed |
| sim/problems.py | numbers of the solved problems, found without the formulas | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| w.c + ln k against the counts, d = 60 | differ by .0003 | 0 (theorem 1) |
| the same with d = 2 | 1.1 | 1.13 = spread of the counts, nothing kept |
| constant of the spring N kE/(N + kE) against the second difference, 3575 pairs | differ by 1e-7 of its size | 0 |
| vectors of the springs alone against the trained vectors, d = 5, 10, 20, 40 | correlation .954, .982, .992, .999 | towards 1 |
| capitals, words of the question forbidden / allowed | 55 % / 34 % | |
| nearest word to the country alone | 0 % | |
| invented word, original first | 100 of 100 | |

Times are for four cores.
