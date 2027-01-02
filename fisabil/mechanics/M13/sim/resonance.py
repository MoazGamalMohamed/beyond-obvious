"""resonance.py OUT.json: every simulation of Lecture 13 (resonance, and a motion that feeds itself). Needs numpy; the measurements are in the folder data beside it.
The programs step Newton's law forward and measure the motion; the formulas of the lecture are used only for the comparison.
 1 swing     short pushes: in step with the swing, out of step, and with no friction
 2 curve     a steady rhythm of any speed: size and delay of the answer, read off the motion
 3 kicks     the motion under a random force, and the same motion as a sum of kicks (Green function); width against memory
 4 glass     a wineglass, 630 Hz, quality factor 3900 (measured range 3500 to 4200), under three tones
 5 zboson    the peak of the Z boson for 2, 3 and 4 kinds of neutrino, with the light that the electrons lose before the collision, beside the counts of OPAL
 6 bridge    a deck that twists; eddies are born when it passes the level and drift over it with a quarter of the wind speed; growth against the wind, beside the wind tunnel"""
import json, os, sys
import numpy as np
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r = lambda a, n=4: np.round(np.asarray(a, float), n).tolist(); rng = np.random.default_rng(1940); TAU = 2 * np.pi
def load(f): return np.array([[float(x) for x in l.split(',')] for l in open(os.path.join(DATA, f)) if l[0] != '#'])

def run(F, w0=1., Q=10., x0=0., v0=0., h=.01, T=100., shape=()):
    """x'' + (w0/Q) x' + w0^2 x = F(t) (force for each unit of mass), Runge-Kutta; returns t, x, v"""
    n = int(round(T / h)); x = np.broadcast_to(np.asarray(x0, float), shape).copy(); v = np.broadcast_to(np.asarray(v0, float), shape).copy(); X = np.empty((n + 1,) + shape); V = X.copy(); X[0], V[0] = x, v; g = w0 / Q
    a = lambda t, x, v: F(t) - g * v - w0 * w0 * x
    for i in range(n):
        t = i * h; k1, l1 = v, a(t, x, v); k2, l2 = v + h / 2 * l1, a(t + h / 2, x + h / 2 * k1, v + h / 2 * l1); k3, l3 = v + h / 2 * l2, a(t + h / 2, x + h / 2 * k2, v + h / 2 * l2); k4, l4 = v + h * l3, a(t + h, x + h * k3, v + h * l3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v = v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4); X[i + 1], V[i + 1] = x, v
    return np.arange(n + 1) * h, X, V


if __name__ == '__main__':
    R = {}
    # 1: a swing of period 3 s; a push of .15 s once in every round of the pusher; time in seconds, displacement in units of the swing of one push without friction
    w0 = TAU / 3; pulse = lambda t, P: float((t % P) < .15) / .15
    def sw(P, Q, T=90): t, x, v = run(lambda t: pulse(t, P), w0, Q, h=.01, T=T); return r(x[::10] * w0, 3)
    R['swing'] = dict(dt=.1, step=sw(3., 15.), off=sw(3.6, 15.), free=sw(3., 1e9, 45)); R['swing']['top'] = r(max(R['swing']['step'])); R['swing']['top_law'] = r(1 / (1 - np.exp(-np.pi / 15)), 3); R['swing']['off_top'] = r(np.max(np.abs(R['swing']['off'])))
    # 2: w0 = 1, k = 1, F0 = 1: size in units of the stretch that the same force makes when it stands still; delay as a share of a round
    w = np.r_[np.linspace(.1, .8, 8), np.linspace(.84, 1.16, 17), np.linspace(1.25, 2.5, 11)]; C = {}
    for Q in (3., 10., 30.):
        T = max(60, 12 * Q); h = .02; t, x, v = run(lambda t: np.cos(w * t), 1., Q, h=h, T=T + 60, shape=w.shape); m = t > T - 1e-9; c = []
        for j, wj in enumerate(w):
            M = np.stack([np.cos(wj * t[m]), np.sin(wj * t[m])], 1); a, b = np.linalg.lstsq(M, x[m, j], rcond=None)[0]; c.append([np.hypot(a, b), np.arctan2(b, a)])
        c = np.array(c); law = 1 / np.sqrt((1 - w * w) ** 2 + (w / Q) ** 2); C[str(int(Q))] = dict(size=r(c[:, 0]), delay=r(c[:, 1]), err=r(np.abs(c[:, 0] / law - 1).max(), 5))
    R['curve'] = dict(w=r(w), **C)
    # 3: a random force held for .5 each time, Q = 10; sum of kicks against the direct motion; width of the peak (half of the energy) against the memory of the free swing
    f = rng.normal(size=400); t, x, v = run(lambda t: f[min(int(t / .5 + 1e-9), 399)], 1., 10., h=.01, T=80.); q = np.sqrt(1 - 1 / 400); G = np.exp(-t / 20) * np.sin(q * t) / q; ff = f[np.minimum((t / .5 + 1e-9).astype(int), 399)]
    y = np.convolve(ff, G)[:len(t)] * .01; R['kicks'] = dict(dt=.2, x=r(x[::20]), sum=r(y[::20]), err=r(np.abs(x - y).max() / np.abs(x).max(), 4), f=r(f[:160], 2)); wd = []
    for Q in (5., 10., 20., 40.):
        z = np.linspace(1 - 1.2 / Q, 1 + 1.2 / Q, 61); T = 14 * Q; t, x, v = run(lambda t: np.cos(z * t), 1., Q, h=.03, T=T + 7, shape=z.shape); m = t > T; E = np.array([(np.linalg.lstsq(np.stack([np.cos(c_ * t[m]), np.sin(c_ * t[m])], 1), v[m, j], rcond=None)[0] ** 2).sum() for j, c_ in enumerate(z)]); i = np.argmax(E); e = E / E.max() - .5; a = np.interp(0, e[:i + 1], z[:i + 1]); b = np.interp(0, -e[i:], z[i:])
        t, x, v = run(lambda t: 0., 1., Q, v0=1., h=.03, T=6 * Q); en = np.log(x * x + v * v); sl = np.polyfit(t, en, 1)[0]; wd.append([Q, b - a, -2 / sl, (b - a) * -2 / sl])
    R['width'] = r(wd)
    # 4: the glass: tones 630, 629.5 and 625 Hz with the same strength; displacement in units of the stretch that the same steady pressure makes
    f0, Q = 630., 3900.; w0 = TAU * f0; d = np.array([0, .5, 5.]); h = 1 / (f0 * 32); T = 6.; w = TAU * (f0 - d); t, x, v = run(lambda t: w0 * w0 * np.sin(w * t), w0, Q, h=h, T=T, shape=(3,)); nb = int(round(.02 / h)); k = len(x) // nb; env = np.abs(x[:k * nb]).reshape(k, nb, 3).max(1)
    R['glass'] = dict(dt=r(nb * h, 5), env=r(env.T, 0), width=r(f0 / Q, 3), memory=r(2 * Q / w0, 2), last=r(env[-1], 0))
    # 5: the Z boson: widths (GeV) of the theory for quarks, each charged lepton, each neutrino; sum = width of the peak
    al, me, mz = 1 / 137.036, .000510999, 91.187; Gh, Gl, Gn = 1.7423, .08398, .16722; z2, z3 = np.pi ** 2 / 6, 1.2020569; nbarn = .3893794e6
    def born(s, N): W = Gh + 3 * Gl + N * Gn; return 12 * np.pi / mz ** 2 * Gl * Gh / W ** 2 * s * W * W / ((s - mz * mz) ** 2 + (s * W / mz) ** 2) * nbarn
    def seen(E, N):
        """the electrons lose a share z of the square of the energy as light before they meet (Kuraev and Fadin; second order)"""
        s = np.asarray(E, float)[..., None] ** 2; L = np.log(s / me ** 2); b = 2 * al / np.pi * (L - 1); u = (np.arange(6000) + .5) / 6000; z = (u ** (1 / b)) * .99; J = .99 ** b / 6000
        d = al / np.pi * (1.5 * L + np.pi ** 2 / 3 - 2); d2 = (al / np.pi) ** 2 * ((9 / 8 - 2 * z2) * L ** 2 - (45 / 16 - 5.5 * z2 - 3 * z3) * L - 1.2 * z2 ** 2 - 4.5 * z3 - 6 * z2 * np.log(2) + .375 * z2 + 4.75); soft = (born(s * (1 - z), N) * (1 + d + d2) * J).sum(-1)
        y = (np.arange(6000) + .5) / 6000; zz = .99 * y ** 3; Jz = .99 * 3 * y * y / 6000; hard = -b * (1 - zz / 2) * (1 + d) + b * b / 8 * (4 * (2 - zz) * np.log(1 / zz) - (1 + 3 * (1 - zz) ** 2) / zz * np.log(1 - zz) - 6 + zz); return soft + (born(s * (1 - zz), N) * hard * Jz).sum(-1)
    D = load('opal_z.csv'); E = np.linspace(87.5, 95, 121); chi = lambda N: float((((D[:, 1] - seen(D[:, 0], N)) ** 2) / (D[:, 2] ** 2 + (.002 * D[:, 1]) ** 2)).sum()); NN = np.linspace(2.9, 3.1, 21); cc = np.array([chi(n) for n in NN]); p = np.polyfit(NN, cc, 2)
    R['z'] = dict(E=r(E), pts=r(D), curves={str(n): r(seen(E, n), 3) for n in (2, 3, 4)}, bare=r(born(E ** 2, 3), 3), width={str(n): r(Gh + 3 * Gl + n * Gn, 3) for n in (2, 3, 4)}, chi2={str(n): r(chi(n), 0) for n in (2, 3, 4)}, best=r(-p[1] / 2 / p[0], 3), memory=r(6.582e-25 / (Gh + 3 * Gl + 3 * Gn) * 1e25, 2), hidden=r((Gh + 3 * Gl + 3 * Gn) - Gh - 3 * Gl, 3))
    # 6: the twist of the deck: angle a, period 5 s, width 11.9 m. Every time the deck passes the level an eddy is born at the edge that faces the wind, on the side that moves away from the air; it drifts with v/4 and pulls the deck towards itself
    P, W = 5., 11.9; w0 = TAU / P; zeta = .003
    def deck(v, turns=40, h=.01, a0=1., c=.00011, keep=False):
        a, b = a0, 0.; ed = []; n = int(turns * P / h); X = np.empty(n + 1); X[0] = a; rows = []
        for i in range(n):
            tq = sum(s * (1 - 2 * y / W) for y, s in ed); acc = -w0 * w0 * a - 2 * zeta * w0 * b + w0 * w0 * c * v * v * tq; b += h * acc; o = a; a += h * b; ed = [(y + h * v / 4, s) for y, s in ed if y + h * v / 4 < W]
            if o * a < 0 or a == 0: ed.append((0., b / w0))
            X[i + 1] = a
            if keep and i % 10 == 0: rows.append([round(a, 3), [[round(y / W, 3), 1 if s > 0 else -1] for y, s in ed]])
        k = int(P / h); pk = np.array([np.abs(X[j * k:(j + 1) * k]).max() for j in range(turns)]); return X, np.polyfit(np.arange(4, turns), np.log(pk[4:]), 1)[0], rows
    vs = np.linspace(2, 28, 53); gr = np.array([deck(v)[1] for v in vs]) + TAU * zeta; B = load('wind_tunnel.csv'); q = B[:, 0] > 0; q2 = q & (B[:, 0] < 20); m = np.interp(B[:, 0], vs, gr); sc = (B[q2, 1] * m[q2]).sum() / (m[q2] ** 2).sum(); up = np.flatnonzero((gr[:-1] < 0) & (gr[1:] >= 0)); vc = [vs[i] - gr[i] * (vs[i + 1] - vs[i]) / (gr[i + 1] - gr[i]) for i in up]
    X, g1, rows = deck(19., 60, a0=1., keep=True); X2, g2, rows2 = deck(7.5, 30, a0=10., keep=True); f = .111 * 18 / 2.44
    R['bridge'] = dict(v=r(vs), growth=r(gr * sc, 3), vc=r(vc, 2), vc_law=r(4 * W / P, 2), tunnel=r(B, 2), a19=r(X[::10], 2), a7=r(X2[::10], 2), g19=r(g1, 3), g7=r(g2, 3), eddies19=rows[:600], eddies7=rows2[:600], shed=r(f, 2), shed_ratio=r(f * P, 1), wrong=r(1 / abs(1 - (f * P) ** 2), 3))
    json.dump(R, open(OUT, 'w'), separators=(',', ':'))
    for k_, v in R.items(): print(k_, {a: (b if len(str(b)) < 160 else '...') for a, b in v.items()} if isinstance(v, dict) else v)
