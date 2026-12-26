"""digits.py DATADIR OUT.json [quick] : handwritten Arabic digits as arrows with 784 numbers.
1. The rule of the nearest average, in two ways: by distances, and as neurons (weights = average, bias = -|average|^2 / 2). Both must agree on every picture.
2. The same two digits with the learning rule of Lecture 1: does learning beat the average?
3. The trap of distance: a picture against itself moved by three points."""
import json, sys
import numpy as np

D, OUT = sys.argv[1:3]; QUICK = len(sys.argv) > 3; tr, te = np.load(D + '/train.npz'), np.load(D + '/test.npz')
X, y, T, t = tr['X'].reshape(-1, 784) / 255., tr['y'].astype(int), te['X'].reshape(-1, 784) / 255., te['y'].astype(int)
M = np.array([X[y == d].mean(0) for d in range(10)]); R = dict(train=len(X), test=len(T), points=784)
far = ((T[:, None] - M[None]) ** 2).sum(2); s = T @ M.T - (M * M).sum(1) / 2
R['all_ten'] = dict(right=round(100 * float((far.argmin(1) == t).mean()), 2), same_answer_as_neurons=bool((far.argmin(1) == s.argmax(1)).all()))
C = np.zeros((10, 10), int); np.add.at(C, (t, far.argmin(1)), 1); R['answers'] = C.tolist(); R['right_per_digit'] = (100 * C.diagonal() / C.sum(1)).round(1).tolist()


def pair(a, b, rounds=30):
    """a = yes, b = no: the average neuron and the neuron that learns from its mistakes (Lecture 1, averaged weights), both on the pictures of new writers."""
    k, q = (y == a) | (y == b), (t == a) | (t == b); w, c = M[a] - M[b], ((M[b] ** 2).sum() - (M[a] ** 2).sum()) / 2; x1, y1, x2, y2 = X[k], np.where(y[k] == a, 1, -1), T[q], np.where(t[q] == a, 1, -1)
    near = np.where(((x2 - M[a]) ** 2).sum(1) < ((x2 - M[b]) ** 2).sum(1), 1, -1); neuron = np.where(x2 @ w + c > 0, 1, -1); r = dict(pictures=len(x2), wrong_average=int((near != y2).sum()), neuron_agrees=bool((near == neuron).all()))
    rng = np.random.default_rng(0); x1 = np.c_[x1, np.ones(len(x1))]; x2 = np.c_[x2, np.ones(len(x2))]; v = np.zeros(785); S = np.zeros(785); n = 0
    for e in range(rounds):
        bad = 0
        for i in rng.permutation(len(x1)):
            if y1[i] * (v @ x1[i]) <= 0: v = v + y1[i] * x1[i]; bad += 1
            S += v; n += 1
        if not bad: break
    r.update(rounds=e + 1, wrong_in_last_round=bad, wrong_learned=int((np.where(x2 @ S > 0, 1, -1) != y2).sum()), wrong_learned_last_weights=int((np.where(x2 @ v > 0, 1, -1) != y2).sum())); return r


P = [(7, 8), (2, 3)] + ([] if QUICK else [(0, 9), (5, 7)]); R['pairs'] = {f'{a}{b}': pair(a, b, 5 if QUICK else 30) for a, b in P}
# Moved by three points to the right: how far is the picture from its old self, from another picture of the same digit, from a picture of another digit?
rng = np.random.default_rng(3); I = X.reshape(-1, 28, 28); r = []
for d in range(10):
    Z = I[y == d][:1500]; o = I[y != d]; o = o[rng.permutation(len(o))[:1500]]; dist = lambda a, b: float(np.sqrt(((a - b) ** 2).sum((1, 2))).mean()); mv = np.zeros_like(Z); mv[:, :, 3:] = Z[:, :, :-3]
    r.append([round(dist(Z, mv), 2), round(dist(Z, Z[rng.permutation(len(Z))]), 2), round(dist(Z, o), 2), round(float((np.sqrt(((Z - mv) ** 2).sum((1, 2))) > np.sqrt(((Z - o) ** 2).sum((1, 2)))).mean()), 3)])
R['moved_by_3'] = dict(columns=['to itself moved', 'to another picture of the same digit', 'to a picture of another digit', 'share of pictures farther from their moved self than from another digit'], per_digit=r)
Tm = np.zeros((len(T), 28, 28)); Tm[:, :, 3:] = T.reshape(-1, 28, 28)[:, :, :-3]; Tm = Tm.reshape(-1, 784); R['test_moved_by_3'] = round(100 * float((((Tm[:, None] - M[None]) ** 2).sum(2).argmin(1) == t).mean()), 2)
lost = float((T.reshape(-1, 28, 28)[:, :, -3:].sum()) / T.sum()); R['light_lost_by_moving'] = round(lost, 4)
json.dump(R, open(OUT, 'w'), indent=1); print(json.dumps(R, indent=None)[:3000])
