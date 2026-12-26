"""lorenz.py: the program of the lecture (Lorenz 1963, eqs. 25-27, sigma = 10, r = 28, b = 8/3, step 0.01, "double approximation"), compared with the two tables printed in 1963; his
accident of 1961 repeated; how fast a small difference grows; what one more digit buys."""
import json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def flow(s):                                                   # s: 3 numbers, or 3 rows with one column for every copy
    x, y, z = s; return np.array([10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z])


def step(s, h=.01): a = s + h * flow(s); b = a + h * flow(a); return (s + b) / 2


def run(s, n):
    S = [np.array(s, float)]
    for k in range(n): S.append(step(S[-1]))
    return np.array(S)


if __name__ == '__main__':
    t0 = time.perf_counter(); S = run([0, 1, 0], 6000); sec = time.perf_counter() - t0; P = np.trunc(10 * S).astype(int); out = {'seconds6000': sec}
    t1, t2 = (np.loadtxt(f'{HERE}/data/table{k}.txt', dtype=int) for k in (1, 2)); d = P[t1[:, 0]] - t1[:, 1:]
    print('Table 1:', d.size, 'numbers;', (d == 0).sum(), 'the same,', (abs(d) == 1).sum(), 'differ by one unit of the last figure; others:', [(int(t1[i, 0]), 'XYZ'[j], int(t1[i, j + 1]), int(P[t1[i, 0], j])) for i, j in np.argwhere(abs(d) > 1)])
    print('  the largest Z between steps 86 and 145 (ours):', P[86:146, 2].max(), '; Table 2 of the paper itself: maximum at', t2[1]); fine = 10 * S[t1[:, 0]]; off = np.where(d != 0)
    z = S[:, 2]; pk = np.array([n for n in range(1, 6000) if z[n] > z[n - 1] and z[n] >= z[n + 1]]); n = min(len(pk), len(t2)); sg = np.sign(S[pk[:n], 0]) == np.sign(t2[:n, 1]); far = abs(pk[:n] - t2[:n, 0]); first = int(np.argmax(far > 5))
    print('Table 2: peaks agree within 2 steps up to N =', t2[first - 1, 0], '; first difference of more than 5 steps at N =', t2[first, 0], '; first peak on the other side: N =', t2[np.argmin(sg), 0], '; right side by chance later:', sg[first:].mean().round(2))
    out.update(peaks=pk[:n].tolist(), theirs=t2.tolist(), first=int(t2[first - 1, 0]), S=np.round(S[:3000], 3).tolist())
    A = run([1, 1, 20], 6000)[2000:]                           # the accident: from a state on the attractor, typed again with three decimals
    s0 = A[0]; r0 = np.round(s0, 3); a, b = run(s0, 4000), run(r0, 4000); D = np.linalg.norm(a - b, axis=1); print('accident:', s0, '->', r0, 'difference at the start', D[0], '; first larger than 1 at t =', .01 * np.argmax(D > 1), ', larger than 10 at', .01 * np.argmax(D > 10)); out.update(acc=[s0.tolist(), r0.tolist()], a=a[:2400].round(2).tolist(), b=b[:2400].round(2).tolist(), D=[float(f'{v:.3g}') for v in D[:2400]], ours=np.c_[t1[:, 0], P[t1[:, 0]]].tolist(), table1=t1.tolist())
    rng = np.random.default_rng(5); W = run(rng.normal(0, 1, (3, 2000)) + np.array([[1], [1], [25]]), 3000)[-1]; e = rng.normal(0, 1, W.shape); e *= 1e-9 / np.linalg.norm(e, axis=0); V = np.concatenate([W, W + e], 1); L = [np.log(1e-9)]
    for k in range(1500): V = step(V); L.append(np.log(np.linalg.norm(V[:, :2000] - V[:, 2000:], axis=0)).mean())
    q = np.polyfit(np.arange(300, 1501) * .01, L[300:], 1)[0]; print('growth rate of the logarithm of a small difference: %.3f per unit of time (literature 0.906); ten times larger every %.2f, twice every %.2f' % (q, np.log(10) / q, np.log(2) / q)); out.update(rate=q, L=(np.array(L[::10]) / np.log(10)).round(4).tolist())
    H = []                                                     # digits against the time until the difference is 10 (the size of the swing)
    for g in range(1, 13):
        V = np.concatenate([W, np.round(W, g)], 1); T = np.zeros(2000)
        for k in range(1, 6001):
            V = step(V); far = np.linalg.norm(V[:, :2000] - V[:, 2000:], axis=0) > 10; T[(T == 0) & far] = k * .01
            if (T > 0).all(): break
        H.append(float(np.median(T)))
    print('decimals kept 1..12: time until the runs are apart (median):', np.round(H, 1), '; one more decimal buys %.2f' % np.polyfit(np.arange(1, 13), H, 1)[0]); out['H'] = H
    if len(sys.argv) > 1: json.dump(out, open(sys.argv[1], 'w'))
