"""coin.py OUT.json : the coin of the lecture, exactly. Heads with probability 0.6, 100 tosses.
The sequence with the largest probability (all heads) against the sequences one usually sees (about 60 heads): their probabilities, how many there are, surprise in bits against the entropy;
and the typical set for eps = 0.05 at N = 100, 1000, 10000: its range of heads, its probability (exact and Chebyshev's bound), its size against 2^(N(H +- eps))."""
import json, math, sys
p, N = .6, 100; lg = lambda v: math.log10(v)
C = lambda k: math.comb(N, k); one = lambda k: p ** k * (1 - p) ** (N - k)
H = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
O = dict(p=p, N=N, all_heads=one(N), one_60=one(60), count_60=C(60), exactly_60=C(60) * one(60), band_55_65=sum(C(k) * one(k) for k in range(55, 66)),
         surprise_all=-math.log2(one(N)), surprise_60=-math.log2(one(60)), NH=N * H, H=H, ratio=one(N) / one(60), dist=[C(k) * one(k) for k in range(N + 1)])
# the typical set A = {sequences whose surprise per toss is within eps of H}. For k heads the surprise per toss is H + (p - k/N) log2(p/(1-p)),
# so A = {|k - pN| < eps N / log2(p/(1-p))}. Chebyshev: P(A) >= 1 - s2 / (N eps^2), s2 = variance of the surprise of one toss = p (1-p) log2(p/(1-p))^2.
eps, a = .05, math.log2(p / (1 - p)); s2 = p * (1 - p) * a * a; O['typical'] = dict(eps=eps, s2=s2)
for n in (100, 1000, 10000):
    ks = [k for k in range(n + 1) if abs((k / n - p) * a) < eps]; lp = lambda k: math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * math.log(p) + (n - k) * math.log(1 - p)
    O['typical'][str(n)] = dict(k_lo=ks[0], k_hi=ks[-1], P=sum(math.exp(lp(k)) for k in ks), chebyshev=1 - s2 / (n * eps * eps), log2_size=math.log2(sum(math.comb(n, k) for k in ks)), lo=n * (H - eps), hi=n * (H + eps))
    assert O['typical'][str(n)]['lo'] < O['typical'][str(n)]['log2_size'] < O['typical'][str(n)]['hi'] and O['typical'][str(n)]['P'] >= O['typical'][str(n)]['chebyshev']
assert abs(sum(O['dist']) - 1) < 1e-12 and abs(O['surprise_60'] - O['NH']) < 1e-9     # a sequence with exactly 60 heads has surprise N H
print({k: (f'{v:.4g}' if isinstance(v, float) else v) for k, v in O.items() if k != 'dist'}); json.dump(O, open(sys.argv[1], 'w'))
