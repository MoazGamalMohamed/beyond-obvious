"""check.py OUT.json : every number of problem video 10 (Lectures 20, 21 and 22), made by programs that do not use the formula of the solution. Needs only NumPy; about ten seconds."""
import itertools, json, math, sys
import numpy as np
q = np.random.default_rng(10); R = {}
# 1, 2  attention without the exponential: a ball that jumps between three drawers by Metropolis' rule, energy of a drawer = minus its score
def hop(s, beta, n=300_000):
    t, c = 0, np.zeros(len(s)); j = q.integers(len(s), size=n); u = q.random(n)
    for a, b in zip(j, u):
        if math.log(b) < beta * (s[a] - s[t]): t = a
        c[t] += 1
    return c / n
Q, K, V = np.array([1., 1]), np.array([[1., 1], [1, -1], [-1, -1]]), np.array([[4., 0], [0, 4], [2, 2]])
s = K @ Q / math.sqrt(2); a = np.exp(s) / np.exp(s).sum(); m = hop(s, 1); R['drawers'] = dict(score=s.tolist(), power=np.exp(s).tolist(), total=float(np.exp(s).sum()), weight=a.tolist(), answer=(a @ V).tolist(), jumps=m.tolist(), jumps_answer=(m @ V).tolist(), scale1=(np.exp(K @ Q) / np.exp(K @ Q).sum()).tolist())
g = np.array([2., 1, 0]); mean = lambda b: float((np.exp(b * g) @ g) / np.exp(b * g).sum()); w = hop(g, 1.)
R['heat'] = dict(weight=(np.exp(g) / np.exp(g).sum()).tolist(), mean=mean(1), slope=(mean(1 + 1e-4) - mean(1 - 1e-4)) / 2e-4, jumps_mean=float(w @ g), jumps_spread=float(w @ g ** 2 - (w @ g) ** 2), small=mean(1e-6), large=mean(50), curve=[[round(float(b), 2), *(np.exp(b * g) / np.exp(b * g).sum()).round(4).tolist()] for b in np.arange(0, 5.01, .1)], bend=[[round(float(b), 2), (mean(b + 1e-4) - mean(b - 1e-4)) / 2e-4] for b in np.arange(0, 5.01, .1)])
# 3  positional encoding as two clock hands: write down what they show at 200 positions and look for the first repetition
R['hands'] = {f'{p},{r}': next(t for t in range(1, 200) if (t % p, t % r) == (0, 0)) for p, r in ((4, 6), (5, 6), (4, 4), (6, 9))}
R['seen'] = len({(t % 4, t % 6) for t in range(200)})
# 4  opinions that melt (rank collapse): the worst weight matrix with every weight >= .1, and 20 000 random weight matrices
A = np.full((3, 3), .1) + .7 * np.eye(3); x = np.array([0., 5, 10]); L = [x]
for _ in range(10): L.append(A @ L[-1])
worst, slow = 0, 0
for _ in range(20_000):
    B = .1 + .7 * q.dirichlet(np.ones(3) * .2, 3); y = q.random(3); r = np.ptp(B @ y) / np.ptp(y); worst = max(worst, r)
R['melt'] = dict(opinions=[v.round(3).tolist() for v in L], width=[float(np.ptp(v)) for v in L], worst=float(worst), alone=float(np.ptp(np.linalg.matrix_power(np.eye(3), 10) @ x)))
H = [x]                                                                                           # residual connection: everyone keeps half of his opinion
for _ in range(10): H.append(.5 * H[-1] + .5 * A @ H[-1])
R['melt']['half'] = [float(np.ptp(v)) for v in H]
# 5  the roads of the gradient through layers with residual connections: open the product of (1 + J_i) with matrices, then follow the roads one by one
J = q.normal(size=(3, 4, 4)); I = np.eye(4); left = (I + J[2]) @ (I + J[1]) @ (I + J[0]); roads = [np.linalg.multi_dot([I, I, *[J[i] for i in (2, 1, 0) if c[i]]]) for c in itertools.product((0, 1), repeat=3)]
size = np.zeros(49); size[0] = 1.                                                                # total contribution of all roads that crossed k layers so far
for _ in range(48): size[1:] += .1 * size[:-1].copy()
k = np.arange(49); R['roads'] = dict(open=float(abs(left - sum(roads)).max()), number=len(roads), singles=[int(sum(sum(c) == n for c in itertools.product((0, 1), repeat=3))) for n in range(4)], total=float(size.sum()), mean=float(size @ k / size.sum()), upto10=float(size[:11].sum() / size.sum()), all48=.1 ** 48, count=2. ** 48, share=(size / size.sum())[:14].round(4).tolist())
# 6  self-attention in three lines, and the test of the shuffled words (permutation equivariance), without and with positional encoding
def attention(X, W):
    S = (X @ W[0]) @ (X @ W[1]).T / math.sqrt(X.shape[1]); A = np.exp(S - S.max(1, keepdims=True)); return A / A.sum(1, keepdims=True) @ X @ W[2]
X, W, P = q.normal(size=(6, 8)), q.normal(size=(3, 8, 8)), np.array([3, 0, 5, 1, 4, 2]); T = np.arange(6)[:, None] * np.array([1.57, .39, .1, .025]); C = np.concatenate([np.sin(T), np.cos(T)], 1)
R['shuffle'] = dict(plain=float(abs(attention(X[P], W) - attention(X, W)[P]).max()), clocks=float(abs(attention(X[P] + C, W) - attention(X + C, W)[P]).max()), size=float(abs(attention(X, W)).mean()), perm=P.tolist())
print(json.dumps({a: b for a, b in R.items()}, indent=0)[:6000]); json.dump(R, open(sys.argv[1], 'w'))
