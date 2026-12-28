"""check.py OUT.json LETTERS.npy : every number of problem video 9 (Lectures 18 and 19), made by programs that do not use the formula of the solution.
LETTERS.npy = the text of Lecture 19 (L19/sim/get.py and text.py make it). Needs only NumPy; about two minutes."""
import itertools, json, math, os, sys
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'L19', 'sim'))
from text import write
q = np.random.default_rng(9); R = {}
# 1  one neuron whose output returns to it, h_t = tanh(w h_(t-1)): iterate to the fixed point h_*; the derivative s at h_* measured by a small push, not by s = w (1 - h_*^2); critical slowing down: steps until a push is e times smaller
def rest(w, h=.5, n=20000):
    for _ in range(n): h = math.tanh(w * h)
    return h
def life(w):
    h = rest(w); a, n = h + 1e-6, 0
    while a - h > 1e-6 / math.e: a = math.tanh(w * a); n += 1
    return n
h = [.5]
for _ in range(8): h.append(math.tanh(1.5 * h[-1]))
s = rest(1.5); R['settle'] = dict(h=h, input=[1.5 * x for x in h], rest=s, left=[s - x for x in h], ratio=[(s - b) / (s - a) for a, b in zip(h, h[1:])], push=(math.tanh(1.5 * (s + 1e-6)) - s) / 1e-6, mirror=-rest(1.5, -.5),
    life={w: life(w) for w in (1.5, 1.05, 1.01)}, slope={w: (math.tanh(w * (rest(w) + 1e-6)) - rest(w)) / 1e-6 for w in (1.05, 1.01)})
# 2  how long the gradient lives: push the first state, look at the last; without a gate (w = 2) and with a gate h_t = (1 - z) h_(t-1) + z v (z = 0.05); z for one half after 100 steps by bisection
def steps(f, h, d=1e-7):
    a, n = h + d, 0
    while abs(a - h) > 1e-3 * d: a, h, n = f(a), f(h), n + 1
    return n
v2 = rest(2.); R['life'] = dict(valley=steps(lambda x: math.tanh(2 * x), v2), slope=(math.tanh(2 * (v2 + 1e-6)) - v2) / 1e-6, door=steps(lambda x: .95 * x + .05 * .3, .7))
def after(z, x=1.):
    for _ in range(100): x *= 1 - z
    return x
lo, hi = 0., 1.
for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if after(m) > .5 else (lo, m)
R['life']['half'] = lo
# 3  the counting model with a context of one sign (k = 1) by hand: count the pairs, then let the model write 400 000 signs and count the words it makes
t = 'باب دار باب بارد '; n = {}
for a, b in zip(t, t[1:]): n.setdefault(a, {}); n[a][b] = n[a].get(b, 0) + 1
G = {a: (list(d), np.cumsum(list(d.values())) / sum(d.values())) for a, d in n.items()}; o, c = [], ' '
for u in q.random(400_000): k, p = G[c]; c = k[int(np.searchsorted(p, u, side='right'))]; o.append(c)
words = ''.join(o).split(' ')[1:-1]; R['hand'] = dict(table=n, share={w: words.count(w) / len(words) for w in ('دار', 'بار', 'باب', 'بارد', 'د', 'داب')}, words=len(words), sample=words[:14])
# 4  the surprise -log2 q of a confident player: a million throws; mean loss, cross-entropy and relative entropy D
u = q.random(1_000_000); pay = lambda say, p: float(np.where(u < p, -np.log2(say), -np.log2(1 - say)).mean()); R['sure'] = dict(honest=pay(.5, .5), nine=pay(.9, .5), ninetynine=pay(.99, .5), own=pay(.7, .7), nine7=pay(.9, .7), best=float(min(np.arange(.01, 1, .01), key=lambda s: pay(s, .7))), curve=[[round(float(s), 3), pay(s, .7)] for s in np.arange(.05, .99, .02)])
# 5  arithmetic coding: write down all words of three letters in their order on the segment [0, 1); a word starts where the words before it end; shortest binary fraction inside, and decoding
P = {'ر': Fr(1, 10), 'م': Fr(2, 10), 'ل': Fr(3, 10), 'ا': Fr(4, 10)}; at = Fr(0); L = {}
for w in itertools.product('رملا', repeat=3): p = P[w[0]] * P[w[1]] * P[w[2]]; L[''.join(w)] = (at, at + p); at += p
lo, hi = L['مال']; bits = next((m, k) for m in range(1, 20) for k in range(2 ** m) if lo <= Fr(k, 2 ** m) < hi)
R['ruler'] = dict(lo=float(lo), hi=float(hi), width=float(hi - lo), bits=bits[0], number=bits[1] / 2 ** bits[0], end=float(at), surprise=-math.log2(hi - lo), read=[w for w, (a, b) in L.items() if a <= Fr(1, 4) < b], mean=float(sum(p * -math.log2(p) for p in P.values())))
# 6  Shannon's way of writing: copy the sign that follows the context (the last k signs) at a random place of the book
B = np.load(sys.argv[2])[:100_000_000].tobytes(); R['pin'] = {}
def pin(k, n):
    i = int(q.integers(len(B) - k)); s = B[i:i + k]
    while len(s) < n:
        context = s[len(s) - k:]; j = B.find(context, int(q.integers(len(B)))); j = B.find(context) if j < 0 else j; s += B[j + k:j + k + 1]
    return s
for k in (2, 5, 12):
    s = pin(k, 200); met = [B.count(s[i - k:i]) for i in range(k, 200, 4)] if k > 4 else []; own = max((m for m in range(6, 190, 2) if any(B.find(s[a:a + m]) >= 0 for a in range(0, len(s) - m + 1, 6))), default=0) if k > 4 else 0
    R['pin'][k] = dict(text=write(np.frombuffer(s, np.int8)), once=float(np.mean([m == 1 for m in met])) if met else 0, middle=float(np.median(met)) if met else 0, own=own); print(k, R['pin'][k], flush=True)
print({k: v for k, v in R.items() if k != 'pin'}); json.dump(R, open(sys.argv[1], 'w'), ensure_ascii=False)
