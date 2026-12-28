# Lecture 31: how a model draws (code)

One command makes every number, every figure and the written notes:

    python run_all.py out            everything, about four hours on four cores (the pictures of digits are downloaded once)
    python run_all.py out short      the same without the ten networks of the two halves: about an hour
    python run_all.py out stored     no training: figures and notes from the results kept in results/

Needed: Python 3 with numpy, torch, matplotlib, pillow, pyarrow. No graphics card. For the PDF also XeLaTeX.

Notation (the same in the code, on the boards and in the notes): x0 a clean picture, x = x0 + sigma z a noisy one, z drawn from the normal distribution with mean 0 and variance 1,
beta the variance of one kick, sigma the standard deviation of the noise, p the probability density of the pictures, grad ln p the score function,
x0_hat the estimate of the clean picture by the network, L = |x0_hat - x0|^2 the loss, c the requested digit, w the guidance weight (the request term is multiplied by 1 + w),
Lambda the largest eigenvalue of the covariance matrix of the pictures, P(c | x) the probability of digit c that the reading network gives, N the number of training pictures.

## What each file does, and what to change

| File | What it does | Numbers to change |
|---|---|---|
| sim/ink.py | a word written in ink spreads and comes back: 1500 particles, exact score function of a mixture of normal distributions | WORD, STEPS, TOP (largest sigma) |
| sim/step.py | one step back counted over 10^8 particles; equal kicks; a data set of two pictures | b (variance beta of one kick), heaps |
| sim/get.py | downloads the handwritten Arabic digits of MADBase | |
| sim/cloud.py | the cloud of the digits: largest variances (eigenvalues of the covariance matrix), no network | |
| sim/net.py | the network that removes noise (a U-Net of 708 641 parameters), its training, and the way back from noise | c (channels), LOW, HIGH (sigma), drop (share of pictures with the request hidden) |
| sim/draw.py | trains the diffusion model | steps |
| sim/reader.py | a network that reads digits in noise, for every sigma | steps |
| sim/roads.py | what the trained model does: see, new, decide, wish, bayes, fool | numbers of pictures and steps, w |
| sim/exact.py | the optimal estimate for the training pictures: the softmax of distances, the formula of attention | |
| sim/halves.py | two networks trained on two halves of the writers, with no writer in common, given the same noise | N, steps |
| notes/figs.py, notes/notes.tex | figures; the written lecture with proofs and solved problems | |

## What you should see

| Check | Expected (theory) | Got (stored results) |
|---|---|---|
| 100 independent kicks | distance 10 kicks (square root of 100) | 10.03 |
| one step back, at seven places | mean move beta d/dx ln p(x) | the count agrees to within 0.001 |
| ink that comes back | the shares of the parts of the word as in the ink itself: distance 0.063 for 1500 particles drawn at random | 0.066 |
| two pictures, gone back twice from sigma | the same picture twice with probability mean of (1 + tanh^2(x/sigma^2))/2 | within 0.004 at fifteen values of sigma |
| digits read at sigma = 60 | at most 1/10 + 14/sigma = 0.33 (Pinsker's inequality); a random guess 0.10 | 0.13 |
| moment of choice | begins at sigma^2 = Lambda, sigma = 9.6; the whole curve: mean over x of sum_c P(c | x)^2 from the reading network | the same digit twice (400 starts per level, 23 levels): 0.11 at sigma = 31, 0.23 at 10.7, 0.53 at 4.6, 0.94 at 1.0, 0.99 at 0.4; the reading network gives 0.12, 0.24, 0.57, 0.90, 0.91; largest difference 0.08 |
| the requested digit comes | | 0.988 with w = 0; every time from w = 0.5 on; variance 0.89 of the pictures of one digit, 0.82 at w = 2 |
| the optimal estimate | copies a training picture | 200 of 200 pictures are training pictures |
| two networks with different training pictures | the same picture when N is large, copies of their own training pictures when N is small | correlation of the two drawings 0.31, 0.45, 0.83, 0.90, 0.90 for N = 10, 100, 1000, 10000, 30000 (two different real pictures: 0.21); share of copies (correlation above 0.95 with a training picture) 1.00, 0.95, 0.02, 0.02, 0.03 |
