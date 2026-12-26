"""gop2.py : the same check as gop.py, exact but far faster. Every «one sound changed / left out / added» variant shares its beginning and its end with the written line,
so the forward (al) and backward (be) sums of the written line are computed once and only the changed sound itself is run through time.
    [LINES=full.json TH=4] python gop2.py OUT.json file.wav:LINE [...]      (TEST=1 compares with gop.py)"""
import json, os, sys
import numpy as np, torch, soundfile as sf, librosa
from gop import Ear, ear, fam, score
LA = np.logaddexp; NI = -1e30
def fast(e, E, exp):
    E = E.double().numpy(); T, V = E.shape; q = [e.ix.get(p) or e.ix.get(ear.base(p)[0]) for p in exp]; n = len(q); names = list(e.ix.items()); J = np.array([j for _, j in names]); ql = [-1] + q + [-1]
    bl = E[:, 0]; tk = E[:, q]                                   # T x n
    # forward: at[t,i] = in sound i, ab[t,i] = in the pause before sound i (i = 0..n)
    at = np.full((T, n), NI); ab = np.full((T, n + 1), NI); at[0, 0] = tk[0, 0]; ab[0, 0] = bl[0]; nd = np.array([False] + [q[i] != q[i - 1] for i in range(1, n)])
    for t in range(1, T):
        a = LA(at[t - 1], ab[t - 1, :n]); s = np.concatenate([[NI], at[t - 1, :-1]]); a = np.where(nd, LA(a, s), a); at[t] = a + tk[t]
        b = ab[t - 1].copy(); b[1:] = LA(b[1:], at[t - 1]); ab[t] = b + bl[t]
    # backward: bt[t,i] = everything after frame t when in sound i at t; bb the same for the pause before sound i
    bt = np.full((T, n), NI); bb = np.full((T, n + 1), NI); bt[-1, -1] = 0; bb[-1, -1] = 0
    for t in range(T - 2, -1, -1):
        x = bt[t + 1] + tk[t + 1]; y = bb[t + 1] + bl[t + 1]; a = LA(x, y[1:]); s = np.concatenate([x[1:], [NI]]); s = np.where(np.concatenate([nd[1:], [False]]), s, NI); bt[t] = LA(a, s); b = y.copy(); b[:n] = LA(b[:n], x); bb[t] = b
    full = LA(at[-1, -1], ab[-1, -1])
    # A[t, i]: ready to enter a new sound at frame t+1 from the pause / from the sound before; row -1 = before the first frame
    st = lambda M: np.concatenate([np.full((1, M.shape[1]), NI), M[:-1]])   # value one frame earlier
    pa = st(ab); pa[0, 0] = 0                                   # T x (n+1): pause before position i one frame earlier (0 = start)
    pt = np.concatenate([np.full((T, 1), NI), st(at)], 1)       # T x (n+1): sound i-1 one frame earlier
    # B: after the changed sound at frame t -> pause before sound k, or sound k itself, at t+1 (k = n: the end)
    nx = lambda M: np.concatenate([M[1:], np.full((1, M.shape[1]), NI)])
    sb = nx(bb + bl[:, None]); sb[-1, -1] = 0                   # T x (n+1): into the pause before k (or finished, for k = n)
    sk = np.concatenate([nx(bt + tk), np.full((T, 1), NI)], 1)  # T x (n+1): straight into sound k
    def run(L, K):                                              # L = position whose left context is used, K = position that follows
        qp = np.array([ql[i] for i in L])[:, None] == J; qn = np.array([ql[k + 1] for k in K])[:, None] == J; x = np.full((len(L), len(J)), NI); tot = x.copy(); L = np.array(L); K = np.array(K)
        for t in range(T):
            a0 = pa[t, L][:, None]; a1 = np.where(qp, NI, pt[t, L][:, None]); x = LA(LA(x, a0), a1) + E[t, J][None]; tot = LA(tot, x + LA(sb[t, K][:, None], np.where(qn, NI, sk[t, K][:, None])))
        return tot
    sub = run(range(n), range(1, n + 1)); ins = run(range(1, n + 1), range(1, n + 1)); m = [(1e9, '')] * n; mq = [(1e9, '')] * n; bz = [ear.base(p)[0] for p in exp]; nb = [fam(t) for t, _ in names]
    for i in range(n):
        for z, (t, j) in enumerate(names):
            if j == q[i]: continue
            for v, tg in ((sub[i, z], t), (ins[i, z], '+' + t)):
                if tg[0] == '+' and i + 1 < n and j == q[i + 1]: continue
                d = full - v
                if (nb[z] == bz[i]) if tg[0] != '+' else (fam(t) == bz[i]): mq[i] = min(mq[i], (d, tg))
                else: m[i] = min(m[i], (d, tg))
        if i + 1 < n: en = LA(pa[:, i], np.where(ql[i] == q[i + 1], NI, pt[:, i])); de = np.logaddexp.reduce(en + tk[:, i + 1] + bt[:, i + 1])
        else: de = LA(ab[-1, i], at[-1, i - 1]) if i else ab[-1, 0]
        m[i] = min(m[i], (full - de, '-'))
    return m, mq
if __name__ == '__main__':
    import time
    J = {l[0]: l for l in json.load(open(os.environ.get('LINES', 'full.json')))['lines']}; out = sys.argv[1]; ears = [Ear(0), Ear(1)]; R = json.load(open(out)) if os.path.exists(out) else {}; TE = os.environ.get('TEST'); DEC = [[], []]; inv = [{v: t for t, v in e.ix.items()} for e in ears]; torch.set_num_threads(int(os.environ.get('TH', '4')))
    for a in sys.argv[2:]:
        w, i = a.rsplit(':', 1); i = int(i)
        if a in R: continue
        y, sr = sf.read(w, dtype='float32'); y = y if y.ndim == 1 else y.mean(1); y = librosa.resample(y, orig_sr=sr, target_sr=16000) if sr != 16000 else y
        W = ear.g2p_line(J[i][2]); exp = [p for _, ph in W if ph for p in ph]; own = [k for k, (_, ph) in enumerate(W) if ph for p in ph]; r = []
        for e in ears:
            t0 = time.time(); E = e.emit(y); t1 = time.time(); r.append(fast(e, E, exp)); t2 = time.time(); o = []; p = 0; k = ears.index(e)
            for x in E.argmax(-1).tolist():
                if x != p and x: o.append(inv[k][x])
                p = x
            DEC[k].append((w, ' '.join(o)))
            if TE: o = score(e, E, exp); t3 = time.time(); df = [abs(x[0] - y_[0]) for k in (0, 1) for x, y_ in zip(o[k], r[-1][k]) if x[0] < 1e8]; dn = sum(x[1] != y_[1] for k in (0, 1) for x, y_ in zip(o[k], r[-1][k])); print('sec: listen %.2f fast %.2f old %.2f | biggest difference %.4f, other letter %d of %d' % (t1 - t0, t2 - t1, t3 - t2, max(df), dn, 2 * len(exp)), flush=True)
        rows = [[W[own[k]][0], exp[k]] + [[round(float(r[n][z][k][0]), 2), r[n][z][k][1]] for n in (0, 1) for z in (0, 1)] for k in range(len(exp))]; R[a] = rows; json.dump(R, open(out, 'w'), ensure_ascii=False)
        s = sorted(((x[2][0] + x[4][0]) / 2, x[0], x[1], x[2], x[4]) for x in rows)[:4]; print(a, ' | '.join(f'{v:.1f} {wd} {p}->{x[1]}/{y_[1]}' for v, wd, p, x, y_ in s), flush=True)
    print('== dec'); [print(k, w, o) for k in (0, 1) for w, o in DEC[k]]
