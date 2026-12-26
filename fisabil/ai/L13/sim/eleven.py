"""eleven.py DATADIR OUT.json : problem 8 of the notes: an eleventh answer, "this is no digit", taught with pure noise. Does the network then know every picture that is no digit?"""
import json, sys
import numpy as np
from back import start, slopes, walk
from data import load
XT, yT, _, _, Z, t = load(sys.argv[1]); q = np.random.default_rng(4); R = {}
noise = lambda n: q.uniform(size=(784, n)).astype(np.float32)
W, b = start([784, 128, 11], 0); X, y = np.concatenate([XT, noise(5000)], 1), np.concatenate([yT, np.full(5000, 10)])
for e in range(6):
    o = q.permutation(55000)
    for i in range(0, 55000, 100):
        j = o[i:i + 100]; gW, gb = slopes(W, b, X[:, j], y[j])
        for A, G in zip(W + b, gW + gb): A -= np.float32(.3) * G
say = lambda X: walk(W, b, X.astype(np.float32))[1][-1].argmax(0)
r, c = np.mgrid[:28, :28]; stripes = np.stack([((r * np.cos(a) + c * np.sin(a) + f) % p < p / 2).ravel() for a, f, p in zip(q.uniform(0, 3.14, 1000), q.uniform(0, 9, 1000), q.uniform(3, 12, 1000))], 1)
mix = Z[q.permuted(np.tile(np.arange(784)[:, None], (1, 1000)), axis=0), np.arange(1000)]   # the dots of a digit in a mixed order: ink like a digit, no form
R = dict(test=float((say(Z) != t).mean()), noise=float((say(noise(1000)) == 10).mean()), dim=float((say(.3 * noise(1000)) == 10).mean()), stripes=float((say(stripes) == 10).mean()), mixed=float((say(mix) == 10).mean()), black=int(say(np.zeros((784, 1)))[0])); print(R); json.dump(R, open(sys.argv[2], 'w'))
