# Lecture 25: sampling and temperature (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about two hours on four cores
    python run_all.py out stored     no model runs: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib. No graphics card. The model runs need the model of Lecture 24
(`MODEL=.../big.pt`, made by `../L24/run_all.py`) and its letters (`WIKI=folder` with `letters.npy`); without them the stored
`results/*.json` are used. For the PDF also XeLaTeX.

## What each file does, and what to change

| file | what it does | what you can change |
|---|---|---|
| sim/puzzle.py | the puzzle: one beginning of the test text (number 1 of sample.py's draw), five texts of 100 letters at tau = 1 (seed 9), the greedy text, the next-letter distribution after the beginning at tau = 0.3, 0.5, 1, 2 | the beginning (`which`), the seed |
| sim/dist.py | the next-letter distribution on 400 windows of the test text (44 800 positions): test loss L(tau) (surprise of the real letter) and entropy H(tau) at 15 temperatures, accuracy, dH/dtau by central differences against Var(s)/(tau^3 ln 2), the tail (letters under 0.01) and the number of letters top-p keeps, by position | WINDOWS (run_all), the temperatures TAUS, the tail threshold, p of the nucleus |
| sim/sample.py | the model generates 300 letters after 200 beginnings of the test text in 14 ways (tau = 0 ... 3, top-k 3 and 10, top-p 0.5 and 0.9) and real text is measured the same way: correct words w (they occur in real text), different words kappa, repeated 12-letter strings rho, the model's own surprise S | BEGINNINGS (run_all), the ways in the last loop |
| sim/coin.py | the coin q = 0.6, N = 100, exactly: the sequence with the largest probability against the typical ones, surprise against N H, the typical set for eps = 0.05 at N = 100, 1000, 10000 with Chebyshev's bound | q, N, eps |
| sim/gpt.py | the model of Lectures 23 and 24 (the same file) | nothing |
| sim/pack.py | what the boards and notes need, and six checks: the coin's sums; temperature is Boltzmann (p_tau / p_1^(1/tau) the same for every letter); dH/dtau = Var(s)/tau^3; the test loss is smallest at tau = 1; the tail product; sampling with a uniform random number (10^6 of them) | nothing |
| notes/figs.py | the three figures: temperature (L and H; w and rho against tau), coin (one sequence and their number; P(K)), ways (every way on the plane rho, w) | colours, sizes |
| notes/notes.tex | the written notes with the theorems and their proofs, problems and solutions | |

## What the numbers say (stored run)

* The same model and beginning gave five different texts: four began with ta (p = 0.55), one with a space (p = 0.36).
* Greedy decoding repeats 0.88 of its 12-letter strings (real text 0.054); its surprise for the model is 0.55 bits per letter, real text 1.93.
* The coin: all heads is the sequence with the largest probability (6.5e-23), but 55 to 65 heads come in 0.74 of the runs; surprise 73.7 bits against N H = 97.1.
* Temperature: H grows with tau, and dH/dtau matches Var(s)/(tau^3 ln 2) to 5e-9. The test loss is smallest at tau = 1 (1.93 bits per letter); the accuracy is 0.617 at every tau.
* The tail (about 29 letters under 0.01 each) holds 0.034 of the probability on average; 300 letters contain no letter of it with probability 3.1e-5.
* top-p 0.9: correct words 0.958 (tau = 1: 0.870), repetition 0.008. On average it keeps 17 letters after «ال» at the start of a word, inside a word 3.7.

The methods are those of Fan et al. 2018 (top-k), Holtzman et al. 2020 (nucleus sampling), Meister et al. 2023 (locally typical sampling);
the typical set is Shannon's (1948). Text: Arabic Wikipedia, dump of 1 November 2023, CC BY-SA.
