"""pack.py DATADIR RESULTS NET.npz OUT.json : what the drawings need, in one small file. A picture is [height, width, bytes in base64]; signed maps have their zero at byte 128."""
import base64, json, sys
import numpy as np
from data import load
from walk import Walker, page, patches
X, y = load(sys.argv[1])[4:]; J = lambda n: json.load(open(f'{sys.argv[2]}/{n}.json')); b64 = lambda a: [*a.shape, base64.b64encode(np.clip(a, 0, 255).round().astype(np.uint8).tobytes()).decode()]
ink = lambda a: b64(np.asarray(a, float) * 255)
def signed(a, top=None): a = np.asarray(a, float); return b64(128 + 127 * a / (top or np.abs(a).max()))
E, Q, W, P = [J(n) for n in ('edge', 'find', 'walk', 'price')]; S = Q['show']; pg = np.array(S['page']); sg = S['sigma']
out = dict(seven=ink(E['digit']), moved=ink(E['moved']), side=signed(E['maps']['side'], 3), down=signed(E['maps']['down'], 3), blur=ink(E['maps']['blur']), kinds=E['kinds'], five=signed(S['w']), clean=ink(np.clip(np.array(S['w']) - np.min(S['w']), 0, 1)),
           noise=b64(128 + 127 * pg / (3 * sg)), answers=np.array(S['answers'])[::1, ::1].round(1).tolist(), found=Q['found'], wall=Q['wall'], show={k: S[k] for k in ('at', 'best', 'top', 'far', 'sigma')}, place=W['place'], loss=W['loss'], test=W['test'], halves=P['halves'], ring=E['ring'], shift=json.load(open(f'{sys.argv[2]}/../../L13/results/fool.json'))['shift'])
out['waves'] = {k: [round(v, 5) for v in x] for k, x in J('waves').items() if k in ('k', 'diff', 'mean', 'chain')}   # what each wave becomes, and the frequency of the row of atoms
# two digits with the same ink (a three and a seven), and the errors of the three ways to sum up a map
sm = X[:, :2000].sum(0); I, J2 = np.where(y[:2000] == 3)[0], np.where(y[:2000] == 7)[0]; D_ = np.abs(sm[I][:, None] - sm[J2][None]); D_[np.abs(sm[I] - np.median(sm)) > 12] = 9e9; n_ = np.unravel_index(D_.argmin(), D_.shape); pair = [int(I[n_[0]]), int(J2[n_[1]])]; out['same'] = [[ink(X[:, i].reshape(28, 28)), round(float(sm[i]), 2)] for i in pair]
out['pool'] = {k: [v['first'], v['lot']] for k, v in J('pool').items()}
out['right'] = np.round(np.array(E['maps']['side']), 2).tolist()
# the theory: the right place is louder than all the others, places taken as independent
from math import erf
def theory(r): v = np.linspace(-8, r + 9, 6001); G = np.array([.5 * (1 + erf(t / 2 ** .5)) for t in v]); return float((np.exp(-(v - r) ** 2 / 2) / np.sqrt(2 * np.pi) * G ** (Q['places'] - 1)).sum() * (v[1] - v[0]))
out['line'] = [[round(r, 2), round(theory(r), 5)] for r in np.arange(0, 8.61, .2)]
N = Walker(0); Z = np.load(sys.argv[3]); N.P = [Z[k] for k in 'WbVc']; U, u = X[:, :2000], y[:2000]
# one digit at two places of a page of 64 x 64, the map of one walker, its loudest answer
i = int(np.where(u == 3)[0][4]); A = page(np.repeat(U[:, i:i + 1], 2, 1), 64, [(11, 12), (24, 25)]); C = patches(A, 64) @ N.P[0].T; h = C.max(1); k = int(np.argsort(-(h[0] * np.abs(N.P[2]).sum(0)))[1]); m = C[:, :, k].reshape(2, 54, 54); top = np.abs(m).max()
out['walk'] = dict(k=k, filter=signed(N.P[0][k].reshape(11, 11)), page=[ink(A[:, v].reshape(64, 64)) for v in (0, 1)], map=[signed(np.maximum(m[v], 0), top) for v in (0, 1)], peak=[float(m[v].max()) for v in (0, 1)], at=[[int(t) for t in np.unravel_index(m[v].argmax(), (54, 54))] for v in (0, 1)])
# digits at places drawn by lot, and what the network says
q = np.random.default_rng(12); J_ = q.choice(2000, 8, replace=False); at = [tuple(v) for v in q.integers(10, 27, (8, 2))]; B = page(U[:, J_], 64, at); s = N.forward(B, 64).argmax(1); out['lot'] = [dict(p=ink(B[:, n].reshape(64, 64)), y=int(u[J_[n]]), s=int(s[n])) for n in range(8)]
def cut(i, gap): a = U[:, i].reshape(28, 28); Z = np.zeros((64, 64)); t = 18 - gap // 2; Z[t:t + 14, 18:46] = a[:14]; Z[t + 14 + gap:t + 28 + gap, 18:46] = a[14:]; return Z
i = next(i for i in np.where(u == 5)[0][3:] if N.forward(cut(i, 16).reshape(-1, 1).astype(np.float32), 64).argmax() == 5); out['cut'] = [ink(cut(i, g)) for g in (0, 4, 8, 12, 16)]
i = int(np.where(u == 7)[0][3]); a = U[:, i].reshape(28, 28); out['turn'] = [ink(a), ink(a[::-1]), int(N.forward(np.pad(a[::-1], 18).reshape(-1, 1).astype(np.float32), 64).argmax())]
q = np.random.default_rng(3); out['pics'] = [ink(U[:, i].reshape(28, 28)) for i in q.choice(2000, 12, replace=False)]
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':')); print(len(json.dumps(out)), out['walk']['peak'], out['walk']['at'], [(d['y'], d['s']) for d in out['lot']], out['turn'][2])
