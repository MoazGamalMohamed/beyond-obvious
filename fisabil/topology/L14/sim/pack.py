"""pack.py RESULTS OUT.json : the numbers of the six simulations of Lecture 14 in the short form that the board pages read.
Band edges are kept as 16-bit whole numbers (energy / 4 t times 32000, flux share times 32000), pictures as bytes."""
import base64, json, os, sys
from math import gcd, pi
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from butterfly import bands, chain
from gaps import rule

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist(); F, G, C, S, X = (J(n) for n in ('butterfly', 'gaps', 'combs', 'sheet', 'contest')); out = {}
b64 = lambda a: base64.b64encode(np.asarray(a).tobytes()).decode(); s16 = lambda x, k: np.clip(np.round(np.asarray(x, float) * k), -32767, 32767).astype('<i2')
rows = lambda L: dict(pq=[v for p, q, _ in L for v in (p, q)], n=[len(e) // 2 for *_, e in L], e=b64(s16(np.concatenate([e for *_, e in L]), 8000)))
# the whole butterfly, in the order in which the student may write it: q = 1, 2, 3, ...
out['rows'] = rows(sorted(F['rows'], key=lambda f: (f[1], f[0])))


def window(f0, f1, e0, e1, Q):
    """finer rows for a look from near: all fractions between f0 and f1 with q <= Q, only the bands between the energies e0 and e1"""
    L = []
    for q in range(1, Q + 1):
        for p in range(max(0, int(np.ceil(f0 * q))), int(f1 * q) + 1):
            if gcd(p, q) == 1: b = bands(p, q); b = b[(b[:, 1] > e0) & (b[:, 0] < e1)]; L.append([p, q, b.ravel().tolist()])
    return [l for l in L if l[2]]


low, third = window(.004, .131, -4.1, -1.9, 120), window(.262, .406, -3.6, 3.6, 72); out['low'], out['third'] = rows(low), rows(third)
# the wings: for each pair (C, s) its edges along the flux, cut where a fraction with a small q closes the gap (there a larger gap with other numbers opens)
E = {(p, q): np.reshape(e, (-1, 2)) for p, q, e in F['rows']}; W = {}
for p, q, k, c, s, a, b in G['gaps']: W.setdefault((c, s), []).append((p, q, k, a, b))
wings = []
for (c, s), L in sorted(W.items(), key=lambda v: (-abs(v[0][0]), v[0])):
    if not 0 < abs(c) <= 9: continue
    small = [(p, q) for q in range(1, 2 * abs(c) + 1) for p in range(0, q + 1) if gcd(p, q) == 1 and 0 <= p * c + q * s <= q]; L.sort(key=lambda v: v[0] / v[1]); cur = []

    def tip(p, q, side):
        """the point to which the wing narrows at the fraction p / q; side = -1: coming from below in flux, +1: from above"""
        k = p * c + q * s
        if k in (0, q): return float(E[p, q][0][0] if k == 0 else E[p, q][-1][1])                       # the wing begins at the edge of the whole picture
        lo, hi = E[p, q][k - 1][1], E[p, q][k][0]; m = rule(p, q, k)
        if m is None: return float((lo + hi) / 2)
        up = (c - m[0]) * side > 0; return float(hi if up else lo)

    def close():
        if len(cur) > 1: wings.append((c, s, [v for v in cur]))
        cur.clear()

    for i, (p, q, k, a, b) in enumerate(L):
        f = p / q; g = L[i - 1][0] / L[i - 1][1] if i else -1; cut = sorted(((x, y) for x, y in small if g < x / y < f), key=lambda v: v[0] / v[1])
        if cut:
            if cur: x, y = cut[0]; e = tip(x, y, -1); cur.append((x / y, e, e)); close()
            x, y = cut[-1]; e = tip(x, y, 1); cur.append((x / y, e, e))
        cur.append((f, a, b))
    cut = sorted(((x, y) for x, y in small if x / y > L[-1][0] / L[-1][1]), key=lambda v: v[0] / v[1])
    if cut and cur: x, y = cut[0]; e = tip(x, y, -1); cur.append((x / y, e, e))
    close()
out['wings'] = [[c, s, len(v)] for c, s, v in wings]; out['wv'] = b64(np.concatenate([np.stack([s16([a[0] for a in v], 32000), s16([a[1] for a in v], 8000), s16([a[2] for a in v], 8000)], 1).ravel() for *_, v in wings]))
# one third and its neighbour: 1000 bands in three groups
p, q = 333, 1000; e = np.sort(np.concatenate([np.linalg.eigvalsh(chain(p, q, x, x)) for x in (0., pi / q)])).reshape(-1, 2); g = e[1:, 0] - e[:-1, 1]; k = np.sort(np.argsort(g)[-2:]) + 1
out['near'] = dict(p=p, q=q, e=b64(s16(e.mean(1), 8000)), groups=[int(v) for v in np.diff([0, *k, q])], gaps=[r([e[v - 1, 1], e[v, 0]], 3) for v in k], third=r(bands(1, 3), 4)); print('333/1000:', out['near']['groups'], out['near']['gaps'], 'one third:', out['near']['third'])
out['width'] = dict(d=[[p, q, round(q * w, 4)] for p, q, w in F['width']], limit=round(F['limit'], 4))
# copies of the picture inside itself: edges as shares of 1.35 half widths of the middle band
Z = J('zoom'); out['zoom'] = dict(star=Z['star'], levels=[dict(h=v['h'], ends=v['ends'], pq=[x for p, q, _ in v['rows'] for x in (p, q)], n=[len(e) // 2 for *_, e in v['rows']], e=b64(s16(np.concatenate([np.asarray(e) for *_, e in v['rows']]) / (1.35 * v['h']), 32000))) for v in Z['levels']])
# two orbits, the flux that brings electrons, the two combs, the crystal that grows
sq = lambda L: b64(np.clip(np.round(255 * np.sqrt(np.asarray(L, float) / np.max(L))), 0, 255).astype(np.uint8))
o, c = S['orbits'], 8; out['orbits'] = dict(N=o['N'] - 2 * c, n=len(o['bottom']['pic']), **{k: dict(way=r(o[k]['way'], 3), d=sq(np.asarray(o[k]['pic'])[:, c:-c, c:-c])) for k in ('bottom', 'top')})          # without the empty rim
f = [v for v in S['flux'] if (v['p'], v['q']) == (1, 3)]; m = max(np.abs(np.asarray(v['pic'], float) - np.asarray(v['pic'][0], float)).max() for v in f); out['flux'] = dict(N=f[0]['N'], R=f[0]['R'], circle=f[0]['circle'], quanta=f[0]['quanta'], peak=float('%.3g' % m), cases=[])
for v in f: P = np.asarray(v['pic'], float); out['flux']['cases'].append(dict(r=v['r'], count=r(v['count'], 3), n=len(P[::2]), d=b64(np.round(127 + 127 * (P[::2] - P[0]) / m).astype(np.uint8))))
out['combs'] = dict(VA=C['VA'], VB=C['VB'], film=[dict(p=v['p'], q=v['q'], r=v['r'], dots=v['dots'], **{k: dict(n=r(v[k]['n'], 3), rho=b64(np.round(255 * np.asarray(v[k]['rho']) / np.max(v['field']['rho'])).astype(np.uint8))) for k in ('field', 'crystal')}) for v in C['film']], table=[[v['p'], v['q'], v['r'], *(round(v[k], 4) for k in ('crystal', 'field', 'both'))] for v in C['gaps']], haste=r(C['haste'], 3))
out['fan'] = dict(V=r(X['fan']['V'], 3), b=r(X['fan']['bands'], 4), close={k: round(v, 3) for k, v in X['close'].items()}, numbers=X['numbers'])
json.dump(out, open(O, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in out.items()}, len(wings), 'wings')
