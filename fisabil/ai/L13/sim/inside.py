"""inside.py DATADIR NET.npz OUT.json : what the hidden neurons learned to ask, what happens when some are cut out, and how far apart the ten digits are before and after the hidden layer"""
import json, sys
import numpy as np
from back import walk
from data import load
XT, yT, XV, yV, Z, t = load(sys.argv[1]); N = np.load(sys.argv[2]); W, b = [N['W0'], N['W1']], [N['b0'], N['b1']]; R = {}; h = walk(W, b, Z)[1][1]; hT = walk(W, b, XT)[1][1]; out = lambda H: W[1] @ H + b[1][:, None]; D = W[0] - N['start']
R['dark'] = dict(count=int((XT.max(1) == 0).sum()), moved=float(np.abs(D[XT.max(1) == 0]).max()) if D.shape[0] == 784 else float(np.abs(D[:, XT.max(1) == 0]).max())); R['awake'] = float((h > 0).mean())
mean = np.array([[float(h[k][t == d].mean()) for d in range(10)] for k in range(128)]); use = np.abs(W[1]).max(0) * h.std(1); R['order'] = np.argsort(-use).tolist(); R['mean'] = mean.round(3).tolist(); q = np.random.default_rng(3); R['cut'] = []
for k in (0, 1, 4, 8, 16, 32, 64, 96, 120):
    E = [float((out(h * np.isin(np.arange(128), q.permutation(128)[:k], invert=True)[:, None]).argmax(0) != t).mean()) for _ in range(20)]; R['cut'].append([k, float(np.mean(E)), min(E), max(E)])
one = [float((out(h * (np.arange(128) != k)[:, None]).argmax(0) != t).mean()) for k in range(128)]; R['one'] = [min(one), max(one), int(np.argmax(one))]; print(R['dark'], R['awake'], R['cut'], R['one'])
def nearest(A, B): m = np.stack([A[:, yT == d].mean(1) for d in range(10)], 1); return float((((B[:, None] - m[:, :, None]) ** 2).sum(0).argmin(0) != t).mean())
R['nearest'] = [nearest(XT, Z), nearest(hT, h)]; print('nearest mean, dots and hidden answers', R['nearest'])
def spread(A):  # squared distance between the means of two digits over the scatter inside a digit
    m = np.stack([A[:, t == d].mean(1) for d in range(10)], 1); w = np.mean([((A[:, t == d] - m[:, d:d + 1]) ** 2).sum(0).mean() for d in range(10)]); B = ((m[:, :, None] - m[:, None]) ** 2).sum(0)[np.triu_indices(10, 1)].mean(); return float(B / w)
R['spread'] = [spread(Z), spread(h)]; R['flat'] = {}
S = np.isin(t, (0, 5, 7)); i = np.where(S)[0][q.permutation(S.sum())[:240]]
for name, A in (('dots', Z), ('hidden', h)): M = A[:, S] - A[:, S].mean(1, keepdims=True); U = np.linalg.eigh(M @ M.T)[1][:, -2:]; P = U.T @ (A[:, i] - A[:, S].mean(1, keepdims=True)); R['flat'][name] = (P / np.abs(P).max()).round(3).T.tolist()
R['flat']['digit'] = t[i].tolist(); print(R['spread']); json.dump(R, open(sys.argv[3], 'w'))
if len(sys.argv) > 4: json.dump([dict(k=k, learnt=D[k].round(4).tolist(), mean=(mean[k] / mean[k].max()).round(3).tolist()) for k in (99, 86, 79)], open(sys.argv[4], 'w'))
