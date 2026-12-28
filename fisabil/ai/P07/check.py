"""check.py DATADIR OUT.json : the six sick networks of problem video 7, made sick on purpose, examined and cured. Every number and every curve of the video comes from here.
Uses the network of Lecture 14 (L14/sim/deep.py). Six parts that do not depend on each other run side by side; about a minute."""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ.setdefault(v, '1')
import json, sys, warnings
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'L14', 'sim')); warnings.filterwarnings('ignore')
from deep import Net, Step, train
from data import load
S, DEEP = [784, 128, 10], [784] + [100] * 10 + [10]; r4 = lambda T: [round(float(t), 4) for t in T if np.isfinite(t)]; thin = lambda T, k=5: r4([np.mean(T[i:i + k]) for i in range(0, len(T), k)])
def picture_bytes(x): import base64; return base64.b64encode((np.clip(x, 0, 1) * 255).round().astype(np.uint8).tobytes()).decode()


def silent():
    """1: all initial weights drawn from a normal distribution with standard deviation .01, in ten hidden layers"""
    N = Net(DEEP, 0); q = np.random.default_rng(0); N.W = [(q.normal(size=k.shape) * .01).astype(np.float32) for k in N.W]; N.forward(XT[:, :1000]); loud = [float((h ** 2).mean()) for h in N.H[:-1]]; law = [loud[0], loud[0] * .5 * 784 * 1e-4]
    for _ in range(9): law.append(law[-1] * .5 * 100 * 1e-4)
    T = train(N, Step(N.parameters(), eta=.05), XT, yT, 1000); M = Net(DEEP, 0); U = train(M, Step(M.parameters(), eta=.05), XT, yT, 1000); M = Net(DEEP, 0); M.forward(XT[:, :1000]); return dict(loud=loud, law=law, sick=thin(T), cured=thin(U), cured_end=float(np.mean(U[-100:])), error=[N.error(XV, yV)], ok=[float((h ** 2).mean()) for h in M.H[:-1]], right=float(np.sqrt(2 / 100)))


def summed():
    """2: the gradients of the batch are added and not averaged"""
    class Sum(Net):
        def slopes(s, X, y): L, G = super().slopes(X, y); return L, [g * X.shape[1] for g in G]
    out = {}
    for B in (1, 10, 100): N = Sum(S, 0); T = train(N, Step(N.parameters(), eta=.1), XT, yT, 600, B=B); out[f'sick {B}'] = r4(T) if B == 100 else thin(T); out[f'error {B}'] = N.error(XV, yV)
    N = Net(S, 0); T = train(N, Step(N.parameters(), eta=.1), XT, yT, 600); out['cured'] = thin(T); out['cured error'] = N.error(XV, yV); X, y = XT[:, :10], yT[:10]
    for name, C in (('sum', Sum), ('mean', Net)): a, b = [C(S, 0).slopes(np.tile(X, k), np.tile(y, k))[1][0] for k in (1, 10)]; out['ten copies ' + name] = float((a * b).sum() / (a * a).sum())
    return out


def sign():
    """3: a wrong sign in the first layer only; the change of the loss in one small step against - eta |g|^2, layer by layer"""
    class Bad(Net):
        def slopes(s, X, y): L, G = super().slopes(X, y); G[0] = -G[0]; G[2] = -G[2]; return L, G
    out = {}
    for name, C in (('sick', Bad), ('cured', Net)):
        N = C(S, 0); T = train(N, Step(N.parameters(), eta=.1), XT, yT, 600); out[name] = thin(T); out[name + ' error'] = N.error(XV, yV); N = C(S, 0, dtype=np.float64); X, y = XT[:, :200].astype(float), yT[:200]; out['test ' + name] = []
        for i in (0, 1): L0, G = N.slopes(X, y); g = G[i].copy(); N.W[i] -= 1e-3 * g; L1 = N.slopes(X, y)[0]; N.W[i] += 1e-3 * g; out['test ' + name].append([L1 - L0, -1e-3 * float((g * g).sum())])
    return out


def leak():
    """4: 1000 pictures by 10 people, five copies of each shifted by one pixel, then mixed and split; against splitting pictures, against splitting people, against a hundred new people"""
    n = 1000; q = np.random.default_rng(0); A = XT[:, :n].reshape(28, 28, n); Z = np.concatenate([np.roll(A, d, (0, 1)).reshape(784, n) for d in ((0, 0), (0, 1), (1, 0), (0, -1), (-1, 0))], 1); t = np.tile(yT[:n], 5); copies = lambda g: np.concatenate([g + j * n for j in range(5)]); fit = lambda R, s=0: (lambda N: (train(N, Step(N.parameters(), eta=.3), Z[:, R], t[R], 1000, seed=s + 1), N)[1])(Net(S, s))
    out = dict(leaky=[], truth=[], pictures=[], people=[], twin=[])
    for s in range(3): o = q.permutation(5 * n); V, R = o[:n], o[n:]; N = fit(R, s); src = set((R % n).tolist()); out['leaky'].append(N.error(Z[:, V], t[V])); out['truth'].append(N.error(XV, yV)); out['twin'].append(float(np.mean([v % n in src for v in V])))
    for k in range(5): g = q.permutation(n); N = fit(copies(g[200:]), k); out['pictures'].append(N.error(XT[:, g[:200]], yT[g[:200]]))
    for k in range(5): v = np.arange(200 * k, 200 * k + 200); N = fit(copies(np.setdiff1d(np.arange(n), v)), k); out['people'].append(N.error(XT[:, v], yT[v]))
    out['pics'] = [picture_bytes(Z[:, 6 + j * n]) for j in range(5)]; return out


def shuffled():
    """5: the pictures were shuffled and the labels were not"""
    q = np.random.default_rng(0); bad = yT[q.permutation(len(yT))]; N = Net(S, 0); T = train(N, Step(N.parameters(), eta=.3), XT, bad, 1500); M = Net(S, 0); U = train(M, Step(M.parameters(), eta=.3), XT[:, :100], bad[:100], 1500); K = Net(S, 0); C = train(K, Step(K.parameters(), eta=.3), XT, yT, 1500)
    return dict(sick=thin(T, 10), heart=thin(U, 10), cured=thin(C, 10), error=N.error(XV, yV), end=float(np.mean(T[-300:])), heartend=float(U[-1]), cured_error=K.error(XV, yV), agree=float((bad == yT).mean()), pics=[[picture_bytes(XT[:, i]), int(bad[i]), int(yT[i])] for i in range(20, 32)])


def neighbours():
    """6: a network with batch normalization that takes the mean and the standard deviation of the exam batch instead of the stored moving averages"""
    N = Net([784] + [100] * 3 + [10], 0, level=True); T = train(N, Step(N.parameters(), eta=.3), XT, yT, 1500); q = np.random.default_rng(1); store = [[a.copy() for a in r] for r in N.run]
    def err(groups):
        w = n = 0
        for g in groups: s = N.forward(X[:, g], True); w += int((s.argmax(0) != y[g]).sum()); n += len(g)
        N.run = [[a.copy() for a in r] for r in store]; return w / n
    o = q.permutation(len(y)); by = [np.where(y == c)[0] for c in range(10)]; five = by[5][:100]; s = N.forward(X[:, five], True); reads = np.bincount(s.argmax(0), minlength=10).tolist(); N.run = [[a.copy() for a in r] for r in store]; kept = np.bincount(N.forward(X[:, five]).argmax(0), minlength=10).tolist()
    return dict(train=thin(T), stored=N.error(X, y), mixed=err(np.array_split(o, 100)), same=err([g[i:i + 100] for g in by for i in range(0, len(g), 100)]), ones=err(np.array_split(o[:2000], 2000)), five=reads, kept=kept, pics=[[picture_bytes(X[:, i]) for i in g[40:44]] for g in by])


PARTS = (silent, summed, sign, leak, shuffled, neighbours)
def go(i): return PARTS[i].__name__, PARTS[i]()
XT, yT, XV, yV, X, y = load(sys.argv[1])
if __name__ == '__main__':
    with Pool(4) as p: R = dict(p.imap_unordered(go, (4, 3, 5, 0, 1, 2)))
    json.dump(R, open(sys.argv[2], 'w'), separators=(',', ':'))
    for k, d in R.items(): print(k, {a: (b if len(str(b)) < 160 else (str(b[:3]) + ' .. ' + str(b[-1]))[:200]) for a, b in d.items() if a != 'pics'})
