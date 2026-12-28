"""cards.py : can any pair of written cards win more often than three times out of four? (Lecture 7, steps 2, 4 and 8)
python3 cards.py OUT.json
A card holds one outcome (+1 or -1) for each direction of measurement. Station 1 chooses the direction x = 0, 1 and station 2 the direction y = 0, 1.
A trial is won when the two outcomes agree, except for x = y = 1, where they must differ.
Nothing in this file knows Bell's inequality: the program only counts won trials. The counts of the laboratory are read from B. Hensen et al., Nature 526, 682 (2015)."""
import itertools, json, sys
import numpy as np

rng = np.random.default_rng(7)
TRIALS, WON = 245, 196                                                           # Delft 2015
COUNTS = {'11': (46, 7), '12': (63, 16), '21': (46, 16), '22': (10, 41)}         # Delft 2015: trials with equal and with different outcomes for each pair of directions
REPEAT = 1_000_000                                                               # how many times the whole Delft experiment is repeated with cards
STARTS, STORY, CHOICES = 1000, 64, 2                                             # search: number of random starts, number of different days (values of the hidden variable), directions at each station

out = {'trials': TRIALS, 'won': WON}
# 1. every possible pair of cards, one after the other
table = []
for a0, a1, b0, b1 in itertools.product((1, -1), repeat=4):
    p = [[a0 * b0, a0 * b1], [a1 * b0, a1 * b1]]; table.append([a0, a1, b0, b1, p[0][0] + p[0][1] + p[1][0] - p[1][1], (p[0][0] > 0) + (p[0][1] > 0) + (p[1][0] > 0) + (p[1][1] < 0)])
out['table'] = table; print('16 pairs of cards: S takes the values', sorted({r[4] for r in table}), ' won combinations', sorted({r[5] for r in table}))

# 2. a blind search: 64 pairs of cards with unknown weights are changed at random, every change that does not lower the share of won trials is kept
want = np.array([[1, 1], [1, -1]]); ends, paths = [], []
for s in range(STARTS):
    A, B = rng.choice((1, -1), (STORY, CHOICES)), rng.choice((1, -1), (STORY, CHOICES)); w = rng.random(STORY); w /= w.sum()
    score = lambda: float(np.einsum('k,kx,ky,xy->', w, A, B, want)); best = score(); path = [best]
    for step in range(1500):
        M = A if rng.random() < .5 else B; k, d = rng.integers(STORY), rng.integers(CHOICES); M[k, d] *= -1; new = score()
        if new >= best: best = new
        else: M[k, d] *= -1
        if step % 25 == 24: path.append(best)
    ends.append(best)
    if s < 40: paths.append([round(x, 4) for x in path])
out['search'] = {'paths': paths, 'every': 25, 'largest': max(ends), 'smallest': min(ends), 'starts': STARTS}
print('search from %d random starts: S ends between %.4f and %.4f' % (STARTS, min(ends), max(ends)))

# 3. the Delft experiment repeated with the best cards: random directions, 245 trials
best_cards = np.array([r[:4] for r in table if r[5] == 3]); wins = np.empty(REPEAT, int)
for i in range(0, REPEAT, 20000):
    n = min(20000, REPEAT - i); c = best_cards[rng.integers(len(best_cards), size=(n, TRIALS))]; x, y = rng.integers(2, size=(2, n, TRIALS))
    a, b = np.where(x == 0, c[..., 0], c[..., 1]), np.where(y == 0, c[..., 2], c[..., 3]); wins[i:i + n] = (a * b == np.where(x & y, -1, 1)).sum(1)
h = np.bincount(wins, minlength=TRIALS + 1); out['hist'] = {'from': 150, 'count': [int(v) for v in h[150:221]]}; out['share'] = float((wins >= WON).mean()); out['mean'] = float(wins.mean() / TRIALS)
print('%d repetitions with the best cards: won trials on average %.4f, at least %d of %d in a share %.4f of the experiments' % (REPEAT, out['mean'], WON, TRIALS, out['share']))

# 4. the laboratory
E = {k: (u - v) / (u + v) for k, (u, v) in COUNTS.items()}; err = {k: ((1 - E[k] ** 2) / sum(COUNTS[k])) ** .5 for k in E}; S = E['11'] + E['12'] + E['21'] - E['22']
out['lab'] = {'E': E, 'err': err, 'S': S, 'dS': sum(e * e for e in err.values()) ** .5}; print('Delft: E =', {k: round(v, 3) for k, v in E.items()}, ' S = %.2f +- %.2f' % (S, out['lab']['dS']))
json.dump(out, open(sys.argv[1], 'w'))
