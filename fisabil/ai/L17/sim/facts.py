"""facts.py DIR VECTORS.npz OUT.json : what the counts say about one word before and after they are divided by what chance gives; how much of the capitals comes from the subtraction; the flat picture of capitals and countries; the vectors against the counts"""
import json, sys
import numpy as np
from ask import CAP, U, W, Z, ix, w
N = np.load(sys.argv[1] + '/pairs.npy', mmap_mode='r'); C = Z['C']; R = {}; n = np.load(sys.argv[1] + '/pairs.npy', mmap_mode='r')[:, :10000].sum(0).astype(float); q = n / n.sum(); tot = n.sum()
for k in ('القهوة', 'القمر'): r = np.array(N[ix[k], :10000]); s = np.where(r >= 20, r / (r.sum() * q), 0); R[k] = dict(count=[(w[i], int(r[i])) for i in np.argsort(-r)[:8]], ratio=[(w[i], round(float(s[i]), 1), int(r[i])) for i in np.argsort(-s)[:8]], total=int(r.sum()))
R['one'] = {f'{a}|{b}': [int(N[ix[a], ix[b]]), round(float(N[ix[a], ix[b]] / (N[ix[a], :10000].sum() * q[ix[b]])), 2)] for a, b in (('القهوة', 'في'), ('القهوة', 'فنجان'), ('القهوة', 'الشاي'), ('القهوة', 'المحيط'), ('القهوة', 'شرب'))  if a in ix and b in ix}
c = np.array([ix[a] for a, _ in CAP]); l = np.array([ix[b] for _, b in CAP]); P = len(CAP); plain = add = 0
for j in range(P):
    s = U @ U[l[j]]; s[l[j]] = -9; plain += np.argmax(s) == c[j]
R['plain'] = plain / P; D = U[c] - U[l]; D /= np.linalg.norm(D, axis=1, keepdims=True); G = D @ D.T; R['parallel'] = float(G[~np.eye(P, dtype=bool)].mean()); r = np.random.default_rng(0); a, b = r.integers(2000, 20000, (2, 4000)); E = U[a] - U[b]; E /= np.linalg.norm(E, axis=1, keepdims=True) + 1e-9; R['parallel_lot'] = float(np.abs(E[:2000] * E[2000:]).sum() and (E[:2000] * E[2000:]).sum(1).mean()); R['parallel_lot_sd'] = float((E[:2000] * E[2000:]).sum(1).std())
X = U[np.r_[c, l]]; X0 = X - X.mean(0); g = X0[:P].mean(0) - X0[P:].mean(0); g /= np.linalg.norm(g); Y = X0 - np.outer(X0 @ g, g); u = np.linalg.svd(Y, full_matrices=False)[2][0]; R['flat'] = dict(cap=[[round(float(v @ g), 3), round(float(v @ u), 3)] for v in X0[:P]], land=[[round(float(v @ g), 3), round(float(v @ u), 3)] for v in X0[P:]], names=CAP)
S = np.random.default_rng(1).choice(np.arange(100, 10000), 3000, replace=False); A = np.array(N[np.ix_(np.sort(S), np.sort(S))]).astype(float); nw = np.array([N[i, :10000].sum() for i in np.sort(S)], float); qq = n ** .75; qq = (qq / qq.sum())[np.sort(S)]; ok = A >= 50; want = np.log(A[ok] / (nw[:, None] * qq)[ok]) - np.log(5); got = (W[np.sort(S)] @ C[np.sort(S)].T)[ok]
R['big'] = dict(n=int(ok.sum()), corr=float(np.corrcoef(want, got)[0, 1]), rms=float(np.sqrt(((want - got) ** 2).mean())), spread=float(want.std()), cloud=[[round(float(x), 2), round(float(y), 2)] for x, y in list(zip(want, got))[::max(1, int(ok.sum()) // 1500)]])
def lnr(a, b): return round(float(np.log(N[ix[a], ix[b]] / (N[ix[a], :10000].sum() * q[ix[b]]))), 2)
R['profile'] = {b: [lnr('القهوة', b), lnr('الشاي', b)] for b in 'شرب الحليب المشروبات السكر الخبز الذي كان عام سنة'.split()}
f, h = ((W[ix[a]] - W[ix[b]]) @ C.T for a, b in (('باريس', 'فرنسا'), ('القاهرة', 'مصر'))); R['metro'] = {k: [round(float(f[ix[k]]), 2), round(float(h[ix[k]]), 2)] for k in ('مترو', 'الأوبرا', 'بجامعة', 'مستشفى')}; R['same_step'] = float(np.corrcoef(f, h)[0, 1])
R['cos'] = {f'{a}|{b}': round(float(U[ix[a]] @ U[ix[b]]), 2) for a, b in (('القهوة', 'الشاي'), ('القهوة', 'القمر'), ('الفيزياء', 'الكيمياء'), ('أزرق', 'أحمر'), ('بارد', 'حار'))}
R['mean_cos'] = float((U[r.integers(0, 20000, 4000)] * U[r.integers(0, 20000, 4000)]).sum(1).mean()); print({k: v for k, v in R.items() if k not in ('flat', 'big')}); print({k: v for k, v in R['big'].items() if k != 'cloud'}); json.dump(R, open(sys.argv[3], 'w'), ensure_ascii=False)
