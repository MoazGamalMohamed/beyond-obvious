"""roundoff.py OUT.json: the question of Linnainmaa (1970). The weather machine of Lecture 5 runs with short numbers (24 binary digits). Every operation makes its own small error e_i, measured here one by one.
One pass back gives the impact of every one of them on the last x. The sum of impact times error is compared with the true error of the answer, which comes from a second run with exact enough numbers (long double)."""
import json, sys, time
import numpy as np
F, D, Q = np.float32, np.float64, np.longdouble


class Tape:
    def __init__(s): s.v, s.a, s.b, s.da, s.db, s.e = [], [], [], [], [], []
    def put(s, v, a=-1, b=-1, da=0., db=0., e=0.): s.v.append(v); s.a.append(a); s.b.append(b); s.da.append(da); s.db.append(db); s.e.append(e); return len(s.v) - 1
    def add(s, a, b, k=1): x, y = s.v[a], s.v[b]; r = D(x) + k * D(y); f = F(r); return s.put(f, a, b, 1., float(k), float(D(f) - r))
    def mul(s, a, b): x, y = s.v[a], s.v[b]; r = D(x) * D(y); f = F(r); return s.put(f, a, b, float(y), float(x), float(D(f) - r))      # a product of two short numbers is exact in double
    def back(s, last):
        g = np.zeros(len(s.v)); g[last] = 1
        for i in range(last, -1, -1):
            if s.a[i] >= 0: g[s.a[i]] += g[i] * s.da[i]; g[s.b[i]] += g[i] * s.db[i]
        return g


def run(steps):
    t = Tape(); c = {k: t.put(F(v), e=float(D(F(v)) - v)) for k, v in dict(s=10., r=28., b=8 / 3, h=.01, half=.5).items()}; x, y, z = (t.put(F(v)) for v in (0., 1., 0.)); mark = []
    def flow(x, y, z): return t.mul(c['s'], t.add(y, x, -1)), t.add(t.mul(x, t.add(c['r'], z, -1)), y, -1), t.add(t.mul(x, y), t.mul(c['b'], z), -1)
    def euler(p): return [t.add(u, t.mul(c['h'], f)) for u, f in zip(p, flow(*p))]
    for n in range(steps): p = [x, y, z]; q = euler(euler(p)); x, y, z = (t.mul(c['half'], t.add(u, v)) for u, v in zip(p, q)); mark.append(x)
    return t, x, mark


def exact(steps):
    s, r, b, h = Q(10), Q(28), Q(8) / Q(3), Q(1) / Q(100); p = np.array([0, 1, 0], Q); fl = lambda p: np.array([s * (p[1] - p[0]), p[0] * (r - p[2]) - p[1], p[0] * p[1] - b * p[2]]); eu = lambda p: p + h * fl(p)
    for n in range(steps): p = (p + eu(eu(p))) / 2
    return p[0]


out = {'rows': []}
for steps in (100, 200, 400, 800, 1200):
    t, x, mark = run(steps); t0 = time.time(); g = t.back(x); sec = time.time() - t0; e = np.array(t.e); e0 = e.copy(); pred = float((g * e).sum()); true = float(Q(t.v[x]) - exact(steps)); h01 = .01; ops = sum(a >= 0 for a in t.a)
    out['rows'].append([steps, ops, pred, true]); print('%5d steps, %6d operations: impact times error, summed: %+.4e   true error: %+.4e   ratio %.4f   (one pass back %.2f s)' % (steps, ops, pred, true, pred / true, sec))
    if steps == 800:
        S = np.array(g * e); per = [float(np.abs(g[a:b]).max()) for a, b in zip([8] + mark[:-1], mark)]; out['impact'] = per; i = int(np.argmax(abs(S[8:]))) + 8; kind = 'copy' if t.a[i] < 0 else 'operation'; out['worst'] = [i, float(S[i]), sum(m < i for m in mark) + 1]; o = np.sort(abs(S[8:]))[::-1]; print('largest single share: number %d in step %d, share %+.2e of a total %+.2e' % (i, out['worst'][2], S[i], pred)); print('half of the sum of sizes comes from the first %d of %d operations' % (int(np.searchsorted(np.cumsum(abs(S[8:])), abs(S[8:]).sum() / 2)), ops))
json.dump(out, open(sys.argv[1], 'w'))
