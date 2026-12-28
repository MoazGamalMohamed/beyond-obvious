"""trust.py DATADIR NET.npz OUT.json : is "90 in 100" right 90 times out of 100? The pictures are put into bins by the largest answer of the softmax; in each bin the mean of that
answer is compared with the share of right readings. One number T (scores divided by T before the softmax) is fitted on the validation set and tried on the test set.
growth : the same training once more; after every epoch: error on the training pictures, mean largest answer and share of right readings on the validation pictures, best T, length of all weights."""
import json, sys
import numpy as np
from back import walk
from data import load
from read import train
XT, yT, XV, yV, Z, t = load(sys.argv[1]); N = np.load(sys.argv[2]); W, b = [N['W0'], N['W1']], [N['b0'], N['b1']]; sv, st = walk(W, b, XV)[1][-1].astype(float), walk(W, b, Z)[1][-1].astype(float); R = {}


def soft(s, T=1.): p = np.exp((s - s.max(0)) / T); return p / p.sum(0)
def loss(s, y, T): return float(-np.log(soft(s, T)[y, np.arange(len(y))]).mean())
def bins(p, y, edges=(0, .5, .6, .7, .8, .9, .95, .99, .999, 1.0000001)):
    c, good = p.max(0), p.argmax(0) == y; return [[float(c[m].mean()), float(good[m].mean()), int(m.sum())] for a, z in zip(edges, edges[1:]) if (m := (c >= a) & (c < z)).sum()]
def gap(B): n = sum(k for _, _, k in B); return sum(k * abs(c - g) for c, g, k in B) / n   # expected calibration error


def best(s, y, lo=.2, hi=5.):
    """the temperature with the smallest loss: the loss has one valley in 1/T, so thirds are enough"""
    a, z = 1 / hi, 1 / lo
    for _ in range(80):
        u, v = a + (z - a) / 3, z - (z - a) / 3
        if loss(s, y, 1 / u) < loss(s, y, 1 / v): z = v
        else: a = u
    return 2 / (a + z)


T = best(sv, yV); one, two = bins(soft(st), t), bins(soft(st, T), t); p = soft(sv, T); mean = lambda s, y, T: (float((soft(s, T) * s).sum(0).mean()), float(s[y, np.arange(len(y))].mean()))
R = dict(T=T, before=one, after=two, gap=[gap(one), gap(two)], loss=[loss(st, t, 1.), loss(st, t, T)], error=[float((st.argmax(0) != t).mean())] * 2, mean_c=[float(soft(st).max(0).mean()), float(soft(st, T).max(0).mean())], right=float((st.argmax(0) == t).mean()), rule=mean(sv, yV, T))
q = np.random.default_rng(3); noise = q.uniform(size=(784, 10000)).astype(np.float32); sn = walk(W, b, noise)[1][-1].astype(float); R['noise'] = [float(np.median(soft(sn, u).max(0))) for u in (1., T)]; R['noise_mean'] = [float(soft(sn, u).max(0).mean()) for u in (1., T)]
G = []


def note(e, W, b):
    a, v = walk(W, b, XT)[1][-1], walk(W, b, XV)[1][-1].astype(float); G.append([e, float((a.argmax(0) != yT).mean()), float(soft(v).max(0).mean()), float((v.argmax(0) == yV).mean()), best(v, yV), float(np.sqrt(sum((w ** 2).sum() for w in W))), loss(v, yV, 1.)]); print([round(x, 4) for x in G[-1]], flush=True)


train(128, 20, each=note); R['growth'] = G
json.dump(R, open(sys.argv[3], 'w')); print({k: v for k, v in R.items() if k not in ('before', 'after', 'growth')}); print('before', one); print('after', two)
