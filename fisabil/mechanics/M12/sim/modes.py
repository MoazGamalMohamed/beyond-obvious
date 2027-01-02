"""modes.py OUT.json: every simulation of Lecture 12 (two tied pendulums and the natural modes). Needs numpy; the measurements are in the folder data beside it.
The programs step Newton's law forward and measure the motion; the formulas of the lecture are used only for the comparison.
 1 pair      two equal pendulums tied with a spring: together, opposite, one pushed; periods and moment of the exchange are read off the motion
 2 tie       the same with other springs: how long the exchange takes, how much is handed over
 3 unequal   one string shorter than the other: how much is handed over
 4 beads     three beads between walls, pushed at random: the spectrum of the motion; the shapes
 5 co2       oxygen, carbon, oxygen on two springs: note of each mode; carbon 12 against carbon 13; HITRAN
 6 neutrino  two tied amplitudes: what KamLAND should see from the 20 power stations, beside what it counted"""
import json, os, sys
import numpy as np
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r = lambda a, n=4: np.round(np.asarray(a, float), n).tolist(); rng = np.random.default_rng(1665)
g = 9.81

def rk4(f, s, h, n):
    S = np.empty((n + 1,) + np.shape(s), np.result_type(f(s), float)); S[0] = s
    for i in range(n):
        a = f(s); b = f(s + h / 2 * a); c = f(s + h / 2 * b); d = f(s + h * c); s = s + h / 6 * (a + 2 * b + 2 * c + d); S[i + 1] = s
    return S

def pair(a0, k, l=(1., 1.), T=60., h=.002, m=1.):
    """true pendulums (full sine and true positions of the bobs, spring of stiffness k between them, D = 2 m apart, at rest when both hang down); angles a1, a2. Lagrangian in the angles, solved step by step"""
    l = np.array(l); D = 2.
    def f(s):
        a, w = s[:2], s[2:]; x = l * np.sin(a) + [0, D]; y = -l * np.cos(a); dx, dy = x[1] - x[0], y[1] - y[0]; L = np.hypot(dx, dy); F = k * (L - np.hypot(D, l[1] - l[0])) / L * np.array([[dx, dy], [-dx, -dy]])
        tq = l * np.cos(a) * F[:, 0] + l * np.sin(a) * F[:, 1]; return np.concatenate([w, -g / l * np.sin(a) + tq / (m * l * l)])
    return rk4(f, np.array([a0[0], a0[1], 0, 0.]), h, int(T / h))
def period(x, h): i = np.flatnonzero((x[:-1] < 0) & (x[1:] >= 0)); t = (i - x[i] / (x[i + 1] - x[i])) * h; return (t[-1] - t[0]) / (len(t) - 1)
def energy(S, j, l=1.): return .5 * (l * S[:, 2 + j]) ** 2 + g * l * (1 - np.cos(S[:, j]))
def smooth(e, h, tau): n = int(round(tau / h)); c = np.convolve(e, np.ones(n) / n, 'same'); c[:n // 2 + 1] = c[n // 2 + 1]; c[-n // 2 - 1:] = c[-n // 2 - 2]; return c

if __name__ == '__main__':
    R = {}; h = .002; A = .1
    # 1
    k = 1.; th1, th2 = 2 * np.pi / np.sqrt(g), 2 * np.pi / np.sqrt(g + 2 * k)
    S = {n: pair(a, k, T=62) for n, a in dict(together=(A, A), opposite=(-A, A), one=(A, 0)).items()}
    t1, t2 = period(S['together'][:, 0], h), period(S['opposite'][:, 0], h); E1, E2 = (smooth(energy(S['one'], j), h, t1) for j in (0, 1)); swap = (np.argmin(E1[:int(18 / h)])) * h; back = (int(15 / h) + np.argmax(E1[int(15 / h):int(28 / h)])) * h
    R['pair'] = dict(k=k, tau1=r(t1), tau2=r(t2), tau1_law=r(th1), tau2_law=r(th2), swap=r(swap, 2), swap_law=r(np.pi / (2 * np.pi / th2 - 2 * np.pi / th1), 2), back=r(back, 2), left=r(E1[:int(18 / h)].min() / E1.max()), dt=.04, x1=r(S['one'][::20, 0] / A), x2=r(S['one'][::20, 1] / A), e1=r(E1[::100] / E1.max(), 3), e2=r(E2[::100] / E1.max(), 3))
    # 2
    rows = []
    for k in (.125, .25, .5, 1., 2.):
        s = pair((A, 0), k, T=1.6 * np.pi * np.sqrt(g) / k); e1, e2 = (smooth(energy(s, j), h, 2.) for j in (0, 1)); i = np.argmax(e2 > .995 * e2.max()); q = np.flatnonzero(e2 > .99 * e2.max()); q = q[q < q[0] + 3 / h * (1 + 1 / k)]; rows.append([k, q.mean() * h, e2.max() / e1[0], np.pi / (np.sqrt(g + 2 * k) - np.sqrt(g))])
    R['tie'] = r(rows, 3)
    # 3
    dl = np.linspace(-.1, .1, 21); k = .25; out = []
    for d in dl:
        s = pair((A, 0), k, (1., 1. + d), T=44, h=.004); e1, e2 = energy(s, 0), energy(s, 1, 1 + d); out.append(smooth(e2, .004, 2.).max() / smooth(e1, .004, 2.)[0])
    def share(d): a = g + k; b = g / (1 + d) + k; return 4 * k * k / ((a - b) ** 2 + 4 * k * k)
    R['unequal'] = dict(k=k, dl=r(dl), share=r(out), law=r([share(d) for d in dl]))
    sb = pair((A, 0), k, (1., .9), T=62); R['unequal']['x1'] = r(sb[::20, 0] / A, 3); R['unequal']['x2'] = r(sb[::20, 1] / A, 3)
    # 4: three beads of mass 1, four springs of stiffness 1
    N = 3; K = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1); f = lambda s: np.concatenate([s[N:], -K @ s[:N]]); h4 = .02; T4 = 4000
    w, V = np.linalg.eigh(K); w = np.sqrt(w); V *= np.sign(V[0]); R['beads'] = dict(w=r(w), shapes=r(V.T), runs=[])
    for q in range(3):
        s0 = np.concatenate([np.zeros(N), rng.normal(size=N)]); s = rk4(f, s0, h4, int(T4 / h4)); x = s[:-1, :N]; win = np.hanning(len(x)); P = (np.abs(np.fft.rfft(x * win[:, None], axis=0)) ** 2).sum(1); om = 2 * np.pi * np.fft.rfftfreq(len(x), h4); m = om < 2.4; P = P[m] / P[m].max(); om = om[m]; pk = [i for i in range(1, len(P) - 1) if P[i] > 1e-3 and P[i] >= P[i - 1] and P[i] > P[i + 1]]; R['beads']['runs'].append(dict(kick=r(s0[N:], 2), peaks=r(om[pk]), x=r(x[:int(60 / h4):10], 3)))
    # 5: masses in atomic mass units, unit of time free: the spring is fixed from carbon 12 only, carbon 13 is a prediction
    L = {}
    for ln in open(os.path.join(DATA, 'co2_hitran.csv')):
        if ln[0] != '#': a, b, c = ln.split(','); L[a, b] = float(c)
    def origin(c): P2, R0, R2 = (L[c, n] for n in ('P2', 'R0', 'R2')); B1 = (R2 - R0 + R0 - P2) / 10; return R0 - 2 * B1
    nu = {c: origin(c) for c in ('12C', '13C')}; mO, mC = 15.9949146, {'12C': 12., '13C': 13.0033548}
    def mol(mc, x0, h=.002, T=400): M = np.array([mO, mc, mO]); Kc = np.array([[1, -1, 0], [-1, 2, -1], [0, -1, 1.]]); return rk4(lambda s: np.concatenate([s[3:], -(Kc @ s[:3]) / M]), np.concatenate([x0, np.zeros(3)]), h, int(T / h))
    ta = {c: period(mol(m, [1, -2 * mO / m, 1])[:, 0], .002) for c, m in mC.items()}; tsym = {c: period(mol(m, [1, 0, -1])[:, 0], .002) for c, m in mC.items()}; ratio = ta['12C'] / ta['13C']; c0 = 2.99792458e10; u = 1.66053907e-27
    ks = (2 * np.pi * c0 * nu['12C']) ** 2 * u / (1 / mO + 2 / 12.); R['co2'] = dict(nu12=r(nu['12C'], 2), nu13=r(nu['13C'], 2), ratio=r(ratio, 5), law=r(np.sqrt((1 / mO + 2 / mC['13C']) / (1 / mO + 2 / 12.)), 5), measured=r(nu['13C'] / nu['12C'], 5), predicted13=r(nu['12C'] * ratio, 1), sym_ratio=r(tsym['12C'] / tsym['13C'], 5), k=r(ks, 0), THz=r([c0 * nu[c] / 1e12 for c in ('12C', '13C')], 2), same_spring_sym=r(nu['12C'] * ta['12C'] / tsym['12C'], 0), same_spring_ratio=r(tsym['12C'] / ta['12C'], 3))
    # 6: i da/dt = H a with two tied amplitudes (electron kind, other kind); stepped with Runge-Kutta over one table of phase, then used for every distance and energy
    tan2, dm2 = .492, 7.50e-5; th = np.arctan(np.sqrt(tan2)); c2, s2 = np.cos(2 * th), np.sin(2 * th); H = .5 * np.array([[-c2, s2], [s2, c2]]); hp = .002
    a = rk4(lambda s: -1j * (H @ s), np.array([1, 0], complex), hp, int(40 * np.pi / hp)); Pee = np.abs(a[:, 0]) ** 2; ph = np.arange(len(Pee)) * hp; phase = lambda Lk, E: 2 * 1.26693 * dm2 * Lk * 1e3 / E
    surv = lambda Lk, E: np.interp(phase(Lk, E), ph, Pee); st = [ln.strip().split(',') for ln in open(os.path.join(DATA, 'reactors_2002.csv')) if ln[0] != '#']; d = np.array([float(x[1]) for x in st]); pw = np.array([float(x[2]) for x in st]); wt = pw / d ** 2; wt /= wt.sum()
    Z = np.loadtxt(os.path.join(DATA, 'kamland_2011_prompt_spectrum.dat')); Ep, obs, no, fit, back = Z[:, 0], Z[:, 1], Z[:, 2], Z[:, 3], Z[:, 4:].sum(1); Enu = Ep + .78
    def mean(E, one=None):
        e = np.atleast_1d(E); z = np.linspace(-2.5, 2.5, 41); G = np.exp(-z * z / 2); G /= G.sum(); sig = .065 * np.sqrt(np.maximum(e - .78, .3)); out = np.zeros(len(e))
        for zi, gi in zip(z, G):
            x = e + zi * sig
            out += gi * (surv(one, x) if one else sum(wi * surv(di, x) for wi, di in zip(wt, d)))
        return out
    LE = 180 / Enu; order = np.argsort(LE); keep = (Ep > .9) & (no > 3); lo = []; cur = []; tot = 0
    for i in order[keep[order]]:
        cur.append(i); tot += fit[i]
        if tot >= 120: lo.append(cur); cur = []; tot = 0
    if cur: lo[-1] += cur
    pts = []; pred = []
    for b in lo:
        b = np.array(b); N0 = no[b].sum(); pts.append([(LE[b] * no[b]).sum() / N0, (obs[b].sum() - back[b].sum()) / N0, np.sqrt(obs[b].sum()) / N0]); pred.append([(mean(Enu[b]) * no[b]).sum() / N0, fit[b].sum() / N0])
    pts, pred = np.array(pts), np.array(pred); q = no > 3; flat = (obs[q] - back[q]).sum() / no[q].sum(); x = np.linspace(20, 100, 241)
    R['nu'] = dict(theta=r(np.degrees(th), 1), sin22=r(s2 ** 2, 3), dm2=dm2, lengths=r([2.47968 * e / dm2 / 1e3 for e in (3, 4, 5)], 0), pts=r(pts), pred=r(pred), x=r(x, 2), curve=r(mean(180 / x)), one=r(surv(180, 180 / x)), flat=r(flat, 3), chi2=r([(((pts[:, 1] - p) / pts[:, 2]) ** 2).sum() for p in (pred[:, 0], pred[:, 1], flat, 1.)], 1), n=len(pts), obs=int(obs.sum()), noosc=r(no.sum(), 0), wmean=r((wt * d).sum(), 0), within=r(wt[(d > 130) & (d < 220)].sum(), 2))
    json.dump(R, open(OUT, 'w'), separators=(',', ':'))
    for k_, v in R.items(): print(k_, {a: (b if len(str(b)) < 300 else '...') for a, b in v.items()} if isinstance(v, dict) else v)
