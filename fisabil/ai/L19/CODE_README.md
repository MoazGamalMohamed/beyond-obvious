# Lecture 19: what is the next word? (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about three and a half hours (two of them are the learning of the networks)
    python run_all.py out stored     no simulation: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pyarrow, and about 12 GB of memory for the counting. No graphics card. The text (Arabic Wikipedia, 1 November 2023) is downloaded once. For the PDF also XeLaTeX (the Arabic font is in notes/fonts, SIL Open Font License).

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/get.py, sim/text.py | bring the text; make it one line of 38 signs | which letters are kept |
| sim/count.py | the counting model, context length k = 0 to 10, on 10^6, 10^7, 10^8 signs | K, sizes |
| sim/write.py | Shannon's way of writing with a book opened at random | k |
| sim/net.py | the two networks and their learning | sizes, minutes |
| sim/probe.py | both networks are asked: surprise, feminine and masculine, writing alone | nouns, adjectives, words between |
| sim/code.py | the text becomes one number and comes back | how many signs |
| sim/cut.py | words found from the surprise, spaces removed | k, how the threshold is chosen |
| sim/facts.py | what the text says after a few beginnings | the beginnings |
| sim/problems.py | numbers of the solved problems | |
| notes/figs.py | the figures | colours, ranges |
| notes/notes.tex | the written lecture with all proofs and solutions | |

## What you should see

| Check | Program | Expected |
|---|---|---|
| no knowledge | 5.248 bits | log2 38 = 5.248 |
| best counting model | 2.171 bits at k = 6 | |
| the text after compression and back | the same text, sign for sign | the same |
| length of the compressed text | sum of the surprises | at most 2 bits more (theorem 3) |
| Markov chain run for 400 000 steps | vowels .432 | .432 |

The learning goes by the clock, so the networks and their last digits change a little from computer to computer.
