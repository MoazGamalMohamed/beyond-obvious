"""read.py DATADIR OUT.json NET.npz : the network 784-128-10, steps with 100 pictures, 20 passes; the validation set chooses the pass (and shows the choice of the width); the test set is opened once at the end."""
import json, sys, time
import numpy as np
from back import start, slopes, walk
from data import load
XT, yT, XV, yV, Z, t = load(sys.argv[1]); R = {}; err = lambda W, b, X, y: float((walk(W, b, X)[1][-1].argmax(0) != y).mean())


def train(n, passes, seed=0, eta=.3, B=100, each=None, see=lambda X, q: X):
    W, b = start([784, n, 10], seed); q = np.random.default_rng(seed + 1)
    for e in range(passes):
        o = q.permutation(50000)
        for i in range(0, 50000, B):
            j = o[i:i + B]; gW, gb = slopes(W, b, see(XT[:, j], q), yT[j])
            for A, G in zip(W + b, gW + gb): A -= np.float32(eta) * G
        if each: each(e + 1, W, b)
    return W, b


def note(e, W, b):
    global best; v = err(W, b, XV, yV); R['passes'].append([e, err(W, b, XT, yT), v])
    if v < best[0]: best = (v, e, [w.copy() for w in W + b])


if __name__ == '__main__':
    R['widths'] = [[n, *[err(*train(n, 6, s), XV, yV) for s in range(3)]] for n in (8, 32, 128)]; print(R['widths'], flush=True)
    R['passes'] = []; best = (1, 0, None); T0 = time.time(); train(128, 20, each=note); R['seconds'] = time.time() - T0; v, e, P = best; W, b = P[:2], P[2:]
    s = walk(W, b, Z)[1][-1]; C = np.zeros((10, 10), int); np.add.at(C, (t, s.argmax(0)), 1); R.update(chosen=e, validation=v, test=err(W, b, Z, t), table=C.tolist(), parameters=sum(w.size for w in P)); print({k: R[k] for k in ('seconds', 'chosen', 'validation', 'test', 'parameters')}, C[0], C[5])
    np.savez(sys.argv[3], W0=W[0], W1=W[1], b0=b[0], b1=b[1], start=start([784, 128, 10], 0)[0][0])
    # the same network, every picture moved at random by up to 2 dots in each direction before every step
    def moved(X, q): I = X.reshape(28, 28, -1); d = q.integers(-2, 3, 2); return np.roll(I, d, (0, 1)).reshape(784, -1)
    W, b = train(128, 20, see=moved); I = Z.reshape(28, 28, -1); R['moved'] = [[d, float(np.mean([err(W, b, np.roll(I, k, a).reshape(784, -1), t) for k, a in ((d, 0), (-d, 0), (d, 1), (-d, 1))]))] for d in range(7)]; print('trained on moved pictures', R['moved'])
    json.dump(R, open(sys.argv[2], 'w'))
