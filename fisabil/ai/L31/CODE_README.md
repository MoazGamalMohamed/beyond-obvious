# Lecture 31: how a machine draws (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four hours on four cores (the pictures of digits are brought once)
    python run_all.py out short      the same without the ten machines of the two halves: about an hour
    python run_all.py out stored     no training: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pillow, pyarrow. No graphics card. For the PDF also XeLaTeX.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/ink.py | a word written in ink spreads and comes back: 1500 grains, exact force of a sum of bells | WORD, STEPS, TOP (largest sigma) |
| sim/step.py | one step back counted over 10^8 grains; equal kicks; the world of two pictures | b (variance of a kick), heaps |
| sim/get.py | brings the handwritten Arabic digits MADBase | |
| sim/cloud.py | the cloud of the digits: largest variances, no network | |
| sim/net.py | the machine (a U-Net of 708 641 weights), its lesson, and the way back from noise | c (maps), LOW, HIGH (noise), drop (hidden wishes) |
| sim/draw.py | trains the machine that draws | steps |
| sim/reader.py | a network that reads digits in noise, for every strength of noise | steps |
| sim/roads.py | the questions: see, new, decide, wish, bayes, fool | numbers of pictures and steps, w |
| sim/exact.py | the best possible pupil: the formula of attention over all lessons | |
| sim/halves.py | two machines, lessons from people with nobody in common, the same noise | N, steps |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| 100 equal kicks | distance 10 kicks (square root) | 10.03 |
| one step back at seven places | beta d/dx ln p(x) | the count agrees to within 0.002 |
| ink that comes back | shares of the word's parts as in the ink itself: distance 0.063 for 1500 grains by lot | 0.066 |
| two pictures, gone back twice from sigma | mean of (1 + tanh^2(x/sigma^2))/2 | within 0.004 at fifteen places |
| digits read at noise sigma = 60 | at most 1/10 + 14/sigma = 0.33 (Pinsker); luck 0.10 | 0.13 |
| moment of choice | begins at sigma^2 = largest variance of the cloud, sigma = 9.6; whole curve: mean of sum_c q_c^2 from the reader | DECIDE |
| the wished digit comes | | 0.988 with w = 0; every time from w = 0.5 on; variety 0.89, then 0.82 at w = 2 |
| the best possible pupil | copies a lesson | 200 of 200 drawings are lessons |
| two machines with different lessons | the same picture when N is large, copies when N is small | HALVES |
