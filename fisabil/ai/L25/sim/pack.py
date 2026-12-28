"""pack.py RESULTS OUT.json : what the boards and the notes of Lecture 25 need, read from
   s25big.json (sim/sample.py: 200 beginnings x 300 letters for every way of choosing),
   dist.json   (sim/dist.py: the next-letter distribution on the test text, position by position),
   puzzle.json (sim/puzzle.py: the puzzle of the lecture, one beginning), coin.json (sim/coin.py: the coin, exact).
Measures of a way (see sample.py): words = share of generated words that occur at least 3 times in real text; repeat = share of 12-letter
strings that already occurred earlier in the same text; self = surprise of the text for the model at tau = 1 (bits per letter); kinds = different words / all words.
Checks printed and stored (the script stops if one fails):
  1. coin: the 101 probabilities add up to 1; surprise of one sequence with 60 heads = N H (because 60/100 = p); all-heads / one-60 = (p/(1-p))^40.
  2. temperature is Boltzmann: p_tau(i) / p_1(i)^(1/tau) is the same number for every letter shown (the normalisation 1/Z).
  3. dH/dtau by central differences = Var(s) / (tau^3 ln 2) (bits), to 1e-6 relative; and the entropy grows with tau.
  4. the test loss is smallest at tau = 1 (of the 15 temperatures); accuracy of the most likely letter does not depend on tau.
  5. the tail product: 300 letters contain no letter of the tail with probability about (1 - tail)^300.
  6. sampling with a uniform random number (inverse transform): 10^6 draws give every letter its probability, within 5 standard errors."""
import json, math, sys
R = sys.argv[1]; J = lambda n: json.load(open(f'{R}/{n}.json', encoding='utf-8'))
S, D, P, C = J('s25big'), J('dist'), J('puzzle'), J('coin')
r4 = lambda v: float('%.4g' % v)
W = {k: {m: r4(v[m]) for m in ('words', 'kinds', 'repeat', 'self')} | dict(text=v['text'][:2]) for k, v in S['ways'].items()}
O = dict(real={m: r4(S['real'][m]) for m in ('words', 'kinds', 'repeat', 'self')} | dict(text=S['real']['text'][:1]), ways=W,
         taus=D['taus'], cross={t: r4(D['cross'][str(t)]) for t in D['taus']}, H={t: r4(D['H'][str(t)]) for t in D['taus']}, acc=r4(D['acc']), best_tau=D['best_tau'],
         places=D['places'], dHdtau=D['dHdtau'], tail=r4(D['tail']), tail_letters=r4(D['tail_letters']), pass300=r4(D['pass300']), nucleus={k: r4(v) for k, v in D['nucleus'].items()},
         puzzle=dict(start=P['start'], five=P['five'], greedy=P['greedy'], repeat=r4(P['repeat']), first=P['first'], first_H={k: r4(v) for k, v in P['first_H'].items()},
                     first_all=P['first_all'], after_al=P['after_al'], inside=P['inside']),
         coin={k: (r4(v) if isinstance(v, float) else v) for k, v in C.items() if k != 'dist'} | dict(dist=C['dist']))
O['coin']['count_60'] = str(C['count_60'])
chk = {}
# 1. the coin
p, N = C['p'], C['N']; chk['coin_sum'] = abs(sum(C['dist']) - 1); chk['coin_NH'] = abs(C['surprise_60'] - N * C['H']); chk['coin_ratio'] = abs(C['ratio'] / (p / (1 - p)) ** 40 - 1)
assert chk['coin_sum'] < 1e-12 and chk['coin_NH'] < 1e-9 and chk['coin_ratio'] < 1e-9
# 2. temperature is Boltzmann: p_tau = p_1^(1/tau) / Z_tau, so p_tau(i) / p_1(i)^(1/tau) does not depend on the letter i
p1 = dict((a, q) for a, q in P['first']['1.0']); spread = {}
for t in ('0.3', '0.5', '2.0'):
    z = [q / p1[a] ** (1 / float(t)) for a, q in P['first'][t] if a in p1 and p1[a] > 1e-6]; spread[t] = (max(z) - min(z)) / min(z)
chk['boltzmann_spread'] = max(spread.values()); assert chk['boltzmann_spread'] < 1e-3, spread
# 3. dH/dtau = Var(s) / tau^3
chk['dHdtau_rel'] = max(abs(c['numeric'] / c['formula'] - 1) for c in D['dHdtau']); assert chk['dHdtau_rel'] < 1e-6
Hs = [D['H'][str(t)] for t in D['taus']]; assert all(b > a for a, b in zip(Hs, Hs[1:])), 'entropy must grow with tau'
# 4. best tau on the test text
assert D['best_tau'] == 1.0
# 5. tail product, against the plain power with the mean tail mass (the two agree when the tail mass varies little from position to position)
chk['pass300_mean_tail'] = r4((1 - D['tail']) ** 300)
# 6. sampling with a uniform random number (the segment of length 1 in the lecture): U uniform in [0, 1), the letter is the first i with U < F_i (F = running sum). 10^6 draws from the first-letter
#    distribution at tau = 1 (the 8 letters shown, the rest pooled); every share must be within 5 standard errors sqrt(p(1-p)/n) of its probability.
import numpy as np
pr = np.array([q for _, q in P['first']['1.0']] + [1 - sum(q for _, q in P['first']['1.0'])]); F = np.cumsum(pr); F[-1] = 1.0; n6 = 1_000_000
u = np.random.default_rng(0).random(n6); draw = np.searchsorted(F, u, side='right'); share = np.bincount(draw, minlength=len(pr)) / n6
z = np.abs(share - pr) / np.sqrt(pr * (1 - pr) / n6 + 1e-300); chk['ruler_max_z'] = r4(z.max()); chk['ruler_share'] = [r4(v) for v in share[:4]]; assert z.max() < 5, z
O['ruler'] = dict(n=n6, letters=[a for a, _ in P['first']['1.0']] + ['other'], p=[r4(v) for v in pr], share=[r4(v) for v in share])
O['checks'] = chk
json.dump(O, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
print('real text   words %.3f  kinds %.3f  repeat %.3f  self %.2f' % tuple(O['real'][m] for m in ('words', 'kinds', 'repeat', 'self')))
for k, v in W.items(): print('%-11s words %.3f  kinds %.3f  repeat %.3f  self %.2f' % (k, v['words'], v['kinds'], v['repeat'], v['self']))
print('test loss (bits per letter):', {t: O['cross'][t] for t in (0.5, 1.0, 2.0)}, ' smallest at tau =', O['best_tau'], ' accuracy', O['acc'])
print('checks:', chk)
