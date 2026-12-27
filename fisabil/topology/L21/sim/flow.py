"""flow.py OUT.json : where the filled electrons sit in the wire of every momentum k, and what the border makes of it.
Two crystals drawn by lot, both with bridges that turn the arrow and without a centre of symmetry: one odd, one even; and two sheets joined into one.
lines  : places y(k) of the packets in cells, followed without a jump from k = -pi to pi; the middle between the partners
ramp   : the filled states of an endless sheet see a height f(y) that rises from 0 to 1 over w cells: the numbers of P f P. w = 0 is the wall (cut sheet, flat bands).
border : Schroedinger's equation for the cut sheet with its true energies"""
import itertools, json, sys
import numpy as np
from model import *


def odd():
    x = chance(np.random.default_rng([2, 0]), 2, size=.7); h = sandwich(-1.3, 1., 1.4, bia=.25, rashba=.5); return {d: h.get(d, 0) + .55 * x[d] for d in x}


def even_():
    rng = np.random.default_rng([77, 378]); x = chance(rng, 2, size=rng.uniform(.5, 1.2)); a = rng.uniform(.3, 1.2); b = sandwich(rng.uniform(-.6, 1.6) * a, a, 1.4 * a, bia=.3 * a, rashba=.5 * a); return {d: x[d] + b.get(d, 0) for d in x}


def two(c=.28, t=.1):
    """two odd sheets; c = the bridge from sheet to sheet that turns the arrow, t = the one that does not."""
    return stack([sandwich(-1.4, 1., 1.3, bia=.2, rashba=.35), sandwich(-1.7, 1., 1.3, bia=.15, rashba=.25)], t * kr(s0, s0) + 1j * c * kr(sx, sz))


def follow(Y):
    L = [np.array(Y[0], float)]
    for y in Y[1:]:
        p = L[-1]; best = min(((lambda c: (np.abs(c - p).sum(), tuple(c)))(y[list(q)] - np.rint(y[list(q)] - p)) for q in itertools.permutations(range(len(y)))), key=lambda z: z[0]); L.append(np.array(best[1]))
    return np.array(L)


def ramp(h, k, w, W=40):
    """numbers of P f P near the ramp, for a closed ring of W cells across; f falls back to 0 on the other side of the ring, far away, and those numbers are left out."""
    n = next(iter(h.values())).shape[0]; k1 = 2 * np.pi * np.arange(W) / W; u = filled(h, k1, k); m = u.shape[-1]; y = np.arange(W)
    B = (np.exp(1j * k1[None, :, None, None] * y[:, None, None, None]) * u[None]).transpose(0, 2, 1, 3).reshape(W * n, W * m) / np.sqrt(W)      # columns = filled waves
    y0 = W // 4; f = np.clip((y - y0 + .5) / w + .5, 0, 1) if w else (y >= y0).astype(float); g = np.where(y < 3 * W // 4, f, 0.); G = np.repeat(g, n); e, v = np.linalg.eigh(B.conj().T @ (G[:, None] * B)); p = (abs(B @ v) ** 2).reshape(W, n, -1).sum(1)
    c = (p * y[:, None]).sum(0); keep = (p[:W // 2].sum(0) > .5); return e[keep]


def border(h, k, W=30, shift=.8):
    q = next(iter(h.values())).shape[0]; e, v = np.linalg.eigh(strip(h, k, W, {W - 1: shift * np.eye(q)})); p = (abs(v) ** 2).reshape(W, q, -1).sum(1); return e, p[:5].sum(0)


def bands(h, k, M=64):
    E = np.linalg.eigvalsh(bloch(h, 2 * np.pi * np.arange(M) / M, k)); n = E.shape[-1] // 2; return float(E[:, n - 1].max()), float(E[:, n].min())


def levels(h, K, W=24, shift=.8, n=6):
    """n levels below and n above the middle of the gap, in order of energy, with the share of each state in the first five cells of the upper border (for moving pictures)"""
    E, P = [], []
    for k in K: e, u = border(h, k, W, shift); m = len(e) // 2; E.append(np.round(e[m - n:m + n], 3).tolist()); P.append(np.round(u[m - n:m + n], 2).tolist())
    return dict(E=E, P=P)


def edge_gap(h, K, W=24, shift=.8):
    """distance between the filled and the empty states of the upper border, smallest over k: grid first, then a finer and finer search round the best place"""
    e0 = np.array([bands(h, k) for k in K]); mid = (e0[:, 0].max() + e0[:, 1].min()) / 2

    def g(k):
        e, u = border(h, k, W, shift); e = e[u > .5]; a, b = e[e < mid], e[e > mid]; return (b.min() if len(b) else 9) - (a.max() if len(a) else -9)
    G = [g(k) for k in K]; i = int(np.argmin(G)); k, d, best = K[i], K[1] - K[0], G[i]
    for _ in range(9):
        d /= 2
        for q in (k - d, k + d):
            if K[0] <= q <= K[-1] and g(q) < best: k, best = q, g(q)
    return float(best)


def align(F):
    """F[w][k] = sorted numbers strictly between 0 and 1. Fill up with zeros below and ones above so that every line keeps its place in the list from one k and one w to the next."""
    n = max(len(x) for f in F for x in f) + 6; pad = lambda x, s: np.array([0.] * s + list(x) + [1.] * (n - s - len(x))); out = []; first = None
    for f in F:
        row = []
        for x in f:
            ref = row[-1] if row else first; s = min(range(max(0, n - len(x) + 1)), key=lambda s: np.abs(pad(x, s) - ref).sum()) if ref is not None else (n - len(x)) // 2; row.append(pad(x, s))
        first = row[0]; out.append(row)
    A = np.array(out); keep = [j for j in range(n) if ((A[..., j] > .004) & (A[..., j] < .996)).any()]; return A[..., keep]


def lines(h, K, W=30, shift=.8):
    """border states of the upper border inside the gap, and the two edges of the bulk bands"""
    lo, hi, L = [], [], []
    for k in K:
        a, b = bands(h, k); e, u = border(h, k, W, shift); lo.append(round(a, 4)); hi.append(round(b, 4)); L.append([round(float(x), 4) for x, p in zip(e, u) if a + .004 < x < b - .004 and p > .55])
    return dict(lo=lo, hi=hi, L=L)


if __name__ == '__main__':
    out = {}; K = np.linspace(-np.pi, np.pi, 241); H = np.linspace(0, np.pi, 81)
    for name, h in (('odd', odd()), ('even', even_()), ('two', two())):
        Y = [places(h, k, 60) for k in K]; L = follow(Y[120:]); back = follow(Y[120::-1])[::-1]; n = L.shape[1]
        r = dict(gap=round(float(gap(h)[0]), 3), k=np.round(K[120:], 4).tolist(), y=np.round(L.T, 4).tolist(), yneg=np.round(back.T, 4).tolist(), mid=np.round(L.mean(1), 4).tolist() if n == 2 else None, nu=crossings(Y[120:])[0], formula=midpoint(h)[0])
        r['turns'] = round(max(float(np.abs(x[:x.shape[0] // 2, x.shape[0] // 2:]).max()) for x in h.values()), 2); r['kramers'] = float(max(np.abs(np.exp(2j * np.pi * a[::2]) - np.exp(2j * np.pi * a[1::2])).max() for a in (np.sort(Y[120]), np.sort(Y[240]))) if name != 'two' else -1)
        r['border'] = dict(k=np.round(H, 4).tolist(), **lines(h, H))
        if name != 'two': r['ramp'] = {str(w): [np.round([x for x in ramp(h, k, w) if .002 < x < .998], 4).tolist() for k in H] for w in (10, 5, 2, 0)}
        out[name] = r; print(name, 'gap', r['gap'], 'odd (1) or even (0) by crossings', r['nu'], 'by the formula', r['formula'], '; pair at k = 0:', np.round(np.mod(L[0], 1), 3), ' at pi:', np.round(L[-1], 3), '; distance of the partners at 0 and pi %.1e' % r['kramers'], '; turning part of the bridges', r['turns'], flush=True)
    for c in np.round(np.linspace(0, .48, 17), 3):                          # two sheets: the bridge between them grows
        h = two(c, .1 * c / .28); q = dict(c=float(c), **lines(h, H[::2], 24), **{'lv_' + x: y for x, y in levels(h, H[::2], 24, n=7).items()}); q['open'] = round(edge_gap(h, H[::2]), 3); out.setdefault('join', []).append(q)
    print('two sheets: bridge and gap of the upper border', [(q['c'], q['open']) for q in out['join'][::4]], flush=True)
    for name, h in (('odd', odd()), ('even', even_())):
        w = [12, 10, 8.5, 7, 6, 5, 4.2, 3.5, 3, 2.5, 2, 1.6, 1.3, 1]; A = align([[[x for x in ramp(h, k, v) if .002 < x < .998] for k in H[::2]] for v in w]); out[name]['fall'] = dict(w=w, n=A.shape[2], x=np.round(A, 3).tolist()); out[name]['levels'] = levels(h, H[::2], 24)
        print(name, 'lines on the ramp', A.shape[2], '; largest step of a line from one steepness to the next %.2f, from one k to the next %.2f' % (np.abs(np.diff(A, axis=0)).max(), np.abs(np.diff(A, axis=1)).max()), flush=True)
    out['join_k'] = np.round(H[::2], 4).tolist(); json.dump(out, open(sys.argv[1], 'w'))
