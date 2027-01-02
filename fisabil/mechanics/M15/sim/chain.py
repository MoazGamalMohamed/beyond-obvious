"""chain.py OUT.json: every simulation of Lecture 15 (from balls and springs to a wave). Needs numpy; the measurements are in the folder data beside it.
The programs step Newton's law forward ball by ball and measure the motion; the formulas of the lecture are used only for the comparison.
 1 row       a row of balls shaken at one end: slow shaking passes, fast shaking dies
 2 tones     for many tones: the phase step from ball to ball, or the loss from ball to ball, measured
 3 packet    three short trains of waves: the speed of the train and the speed of the crests; and one hammer blow
 4 string    the same rope cut into more and more balls, beside the solution of the wave equation
 5 argon     a crystal of argon atoms: the forces come from a gas (Lennard-Jones, 1949), every neighbour is counted; beside the neutron measurements of 1974
 6 gap       two kinds of balls in turn: which tones pass, and how much is lost in every pair"""
import json, os, sys, time
import numpy as np
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r = lambda a, n=4: np.round(np.asarray(a, float), n).tolist(); TAU = 2 * np.pi; T0 = time.time(); R = {}
def say(*a): print('[%4.1f s]' % (time.time() - T0), *a, flush=True)
def near(a, b, e): assert np.all(np.abs(np.asarray(a) - b) <= e * np.max(np.abs(b))), (a, b)
M, k, a = .1, 40., .1; w0 = np.sqrt(k / M); FC = w0 / np.pi                          # mass of a ball (kg), stiffness of a spring (N/m), distance (m); highest tone (1/s)

def row(N, drive, T, h, m=M, K=k, u0=None, v0=None, every=1, free=True, sponge=0):
    """N balls in a row; ball 0 is moved by hand: drive(t). Leapfrog. sponge: the last balls feel friction, so nothing comes back"""
    u = np.zeros(N) if u0 is None else u0.copy(); v = np.zeros(N) if v0 is None else v0.copy(); m = np.broadcast_to(m, N); g = np.zeros(N); out = []
    if sponge: g[-sponge:] = 1.2 * np.sqrt(K / m.max()) * np.linspace(0, 1, sponge) ** 2
    F = lambda u: np.r_[0, K * (u[2:] - 2 * u[1:-1] + u[:-2]), (K * (u[-2] - u[-1]) if free else 0)]
    for i in range(int(round(T / h))):
        if i % every == 0: out.append(u.copy())
        v += h * (F(u) / m - g * v)
        if not free: v[-1] = 0
        u = u + h * v
        if drive: u[0] = drive((i + 1) * h); v[0] = 0
    return np.array(out)
ramp = lambda t, T: np.clip(t / T, 0, 1) ** 2 * (3 - 2 * np.clip(t / T, 0, 1))

# 1 row ------------------------------------------------------------------------------------------------------------------------------
if 1:
    N = 60; R['row'] = dict(fc=r(FC, 3), dt=.01)
    for name, f in (('low', 3.), ('high', 8.)):
        U = row(N + 60, lambda t: np.sin(TAU * f * t) * ramp(t, .5), 8, 5e-4, every=20, sponge=60)[:, :N]; R['row'][name] = dict(f=f, u=r(U[:, :32], 3)); A = np.abs(U[500:]).max(0)
        if name == 'high': R['row']['loss'] = r(A[:8], 5); near(A[2] / A[1], np.exp(-2 * np.arccosh(f / FC)), .03); say('1 row: highest tone %.2f a second; at %.0f the next ball moves %.3f of the one before (formula %.3f); at 3 the 30th ball moves %.2f' % (FC, f, A[2] / A[1], np.exp(-2 * np.arccosh(f / FC)), low))
        else: low = A[30]; near(low, 1, .06)

# 2 tones ----------------------------------------------------------------------------------------------------------------------------
if 1:
    P = []
    for s in (.1, .2, .3, .4, .5, .6, .7, .8, .9, .97, 1.05, 1.15, 1.3, 1.5):
        f = s * FC; T = 1 / f; n = int(np.ceil(T / 6e-4)); h = T / n; c = int(np.ceil(14 / T)); U = row(260, lambda t: np.sin(TAU * f * t) * ramp(t, 3.), c * T, h, sponge=170); L = U[-4 * n:]; t = (np.arange(len(L)) + len(U) - len(L)) * h
        Z = (L * np.exp(-1j * TAU * f * t)[:, None]).mean(0) * 2; Q = Z[2:14] / Z[1:13] if s < 1 else Z[2:5] / Z[1:4]; z = Q.mean(); P.append([s, abs(np.angle(z)) / np.pi, abs(z)])
    P = np.array(P); b = P[:, 0] < 1; R['tones'] = dict(s=r(P[:, 0], 3), q=r(P[:, 1]), loss=r(P[:, 2])); near(P[b, 0], np.sin(np.pi / 2 * P[b, 1]), .012); near(P[~b, 2], np.exp(-2 * np.arccosh(P[~b, 0])), .02)
    say('2 tones: below the limit w = 2 w0 sin(qa/2), worst %.3f; above it the loss per ball' % np.abs(P[b, 0] - np.sin(np.pi / 2 * P[b, 1])).max(), np.round(P[~b, 2], 3), 'formula', np.round(np.exp(-2 * np.arccosh(P[~b, 0])), 3), '; at the limit side, q of .97:', P[9, 1].round(3))

# 3 packet ---------------------------------------------------------------------------------------------------------------------------
if 1:
    N = 900; n = np.arange(N); R['packet'] = dict(dt=.02, n0=38, list=[])
    for s in (.1, .5, .9, 1.):
        q = s * np.pi; w = 2 * w0 * np.sin(q / 2); wid = 16.; n0 = 300; E = np.exp(-(n - n0) ** 2 / 2 / wid ** 2); h = 2e-4; U = row(N, None, 6., h, u0=E * np.cos(q * (n - n0)), v0=w * E * np.sin(q * (n - n0)), every=50); tt = np.arange(len(U)) * .01
        X = (U ** 2 @ n) / (U ** 2).sum(1); vg = np.polyfit(tt[50:500], X[50:500], 1)[0]; law = w0 * np.cos(q / 2); R['packet']['list'].append(dict(s=s, vg=r(vg / w0, 3), law=r(law / w0, 3), vph=r(w / q / w0, 3), u=r(U[:302:2, 262:392], 2))); assert abs(vg - law) < .02 * w0
        say('3 packet q = %.1f of the edge: train %.3f (formula cos = %.3f), crests %.3f, in units of the sound speed' % (s, vg / w0, law / w0, w / q / w0))
    U = row(401, None, 9., 2.5e-4, v0=np.where(np.arange(401) == 200, 1., 0), every=20)                            # one blow on the middle ball
    Ve = np.gradient(U, .005, axis=0); R['blow'] = dict(dt=.005 * 4, u=r(U[::4, 200:330] / np.abs(U).max(), 3), v=r(Ve[::4, 200:330], 3)); i = int(5 / .005); w_ = np.arange(401) - 200.; V = (U[i + 1] - U[i - 1]); front = np.flatnonzero(np.abs(V) > .3 * np.abs(V).max()).max() - 200; say('   blow: after 5 s the front is at ball %d; sound speed gives %d' % (front, w0 * 5)); near(front, w0 * 5, .06); R['blow']['front'] = int(front)

# 4 string ---------------------------------------------------------------------------------------------------------------------------
if 1:
    Lr, Mr, Kr = 1., .5, 200.; c = np.sqrt(Kr * Lr / (Mr / Lr)); sh = lambda x: np.exp(-((x - .3) / .05) ** 2); errs = []; R['string'] = dict(c=r(c, 2), N=[], snap=[]); tm = .4 / c       # length (m), mass (kg), stiffness of the whole rope (N/m)
    for N in (10, 20, 40, 80, 160, 320):
        x = np.arange(N + 1) * Lr / N; m, K = Mr / N, Kr * N; h = .1 * np.sqrt(m / K); u0 = sh(x); dx = 1e-6; v0 = -c * (sh(x + dx) - sh(x - dx)) / 2 / dx; ns = int(round(tm / h)); U = row(N + 1, None, ns * h, tm / ns, m=m, K=K, u0=u0, v0=v0, every=ns - 1, free=False)
        V = row(N + 1, None, (ns + 1) * tm / ns, tm / ns, m=m, K=K, u0=u0, v0=v0, every=ns, free=False)[-1]; e = np.abs(V - sh(x - c * tm)).max(); errs.append(e); R['string']['N'].append(N); R['string']['snap'].append(r(V, 3))
    R['string']['err'] = r(errs); assert errs[-1] < .012 and errs[-1] < errs[-2] / 3; say('4 string: largest distance from the wave equation for N = 10 .. 320:', np.round(errs, 4))
    for N in (10, 100, 1000):                                                                                    # the sum and the integral
        x = np.arange(N + 1) / N; u, v = sh(x), np.cos(5 * x); S = .5 * (Mr / N) * (v[:-1] ** 2).sum() - .5 * Kr * N * (np.diff(u) ** 2).sum(); xx = np.linspace(0, 1, 200001); du = np.gradient(sh(xx), xx); I = np.mean(.5 * Mr * np.cos(5 * xx) ** 2 - .5 * Kr * du ** 2); R['string'].setdefault('sum', []).append([N, r(S, 3), r(I, 3)])
    say('   Lagrangian, sum against integral:', R['string']['sum']); near(R['string']['sum'][-1][1], R['string']['sum'][-1][2], .003)

# 5 argon ----------------------------------------------------------------------------------------------------------------------------
if 1:
    eps, sig, A0, mAr = 119.8 * 1.380649e-23, 3.405e-10, 5.30017e-10, 35.9675 * 1.66053907e-27                       # from the gas (Michels 1949); edge of the cube at 4 K; mass of argon-36
    g = np.arange(-6, 7); G = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T; G = G[(G.sum(1) % 2 == 0) & (np.abs(G).sum(1) > 0)] * A0 / 2; G = G[np.linalg.norm(G, axis=1) < 3.0 * A0]
    def force(D):
        d2 = (D ** 2).sum(1)[:, None]; s6 = (sig ** 2 / d2) ** 3; return (-24 * eps * (2 * s6 ** 2 - s6) / d2 * D)                                     # pull on the atom at 0 from atoms at D
    def tone(dirn, pol, s):
        """every plane is moved by A cos(q.x); the force on the atom at 0 gives the frequency"""
        n = np.array(dirn) / np.linalg.norm(dirn); dpl = A0 / 2 if dirn == (1, 0, 0) else A0 / np.sqrt(3); q = s * np.pi / dpl * n; p = np.array(pol, float); p /= np.linalg.norm(p); A = 1e-4 * A0
        F = sum(sg * (force(G + sg * A * p * (np.cos(G @ q)[:, None] - 1)) @ p).sum() for sg in (1, -1)) / 2; return np.sqrt(-F / A / mAr) / TAU / 1e12
    S = np.linspace(.02, 1, 50); BR = {'100L': ((1, 0, 0), (1, 0, 0)), '100T': ((1, 0, 0), (0, 1, 0)), '111L': ((1, 1, 1), (1, 1, 1)), '111T': ((1, 1, 1), (1, -1, 0))}; D = [l.strip().split(',') for l in open(DATA + '/argon_36_neutrons_1974.csv') if l[0] != '#']
    R['argon'] = dict(s=r(S, 2)); fit = []
    for b, (d, p) in BR.items():
        C = np.array([tone(d, p, s) for s in S]); m = np.array([[float(x[2]), float(x[3])] for x in D if x[0] + x[1] == b]); q = m[:, 1] / np.interp(m[:, 0], S, C); R['argon'][b] = dict(calc=r(C), data=m.tolist(), ratio=r(q.mean(), 3)); fit.append([b, len(m), C[-1].round(3), m[-1, 1], q.mean().round(3), q.std().round(3)])
    r1 = A0 / np.sqrt(2); s6 = (sig / r1) ** 6; K1 = 4 * eps / r1 ** 2 * (156 * s6 ** 2 - 42 * s6); m = {b: np.array(R['argon'][b]['data']) for b in BR}; X = {b: np.mean(v[:, 1] / np.sin(np.pi / 2 * v[:, 0])) for b, v in m.items()}
    Kn = mAr * (TAU * X['100L'] * 1e12) ** 2 / 8; cs = A0 / 2 * TAU * X['100L'] * 1e12 / 2
    R['argon'].update(k_gas=r(K1, 3), k_neutron=r(Kn, 3), top={b: r(v, 3) for b, v in X.items()}, c=r(cs, 0))
    for f in fit: say('5 argon', f[0], '%d points, at the edge: calculated %.3f THz, measured %.3f; measured/calculated %.3f +- %.3f' % tuple(f[1:]))
    say('   one spring from the gas %.2f N/m, from the neutrons %.2f; top tones of a single sine per branch' % (K1, Kn), {b: round(v, 3) for b, v in X.items()}, 'ratio L/T %.3f (root 2), 111L/111T %.3f (2); sound %.0f m/s' % (X['100L'] / X['100T'], X['111L'] / X['111T'], cs))

# 6 gap ------------------------------------------------------------------------------------------------------------------------------
if 1:
    m1, m2 = .1, .2; E = np.sqrt(2 * k / m2) / TAU, np.sqrt(2 * k / m1) / TAU, np.sqrt(2 * k * (1 / m1 + 1 / m2)) / TAU; ms = np.where(np.arange(300) % 2 == 0, m1, m2); P = []
    def loss(f): w = TAU * f; c = (2 * k - m1 * w * w) * (2 * k - m2 * w * w) / (2 * k * k) - 1; return np.exp(-np.arccosh(abs(c)))
    for f in np.linspace(.6, 9., 43):
        T = 1 / f; n = int(np.ceil(T / 8e-4)); h = T / n; cN = int(np.ceil(12 / T)); U = row(300, lambda t: np.sin(TAU * f * t) * ramp(t, 3.), cN * T, h, m=ms, sponge=180); L = U[-4 * n:]; t = (np.arange(len(L)) + len(U) - len(L)) * h; Z = np.abs((L * np.exp(-1j * TAU * f * t)[:, None]).mean(0) * 2); P.append([f, Z[20:40].max(), (Z[6] / Z[2]) ** .5])
    P = np.array(P); gap = (P[:, 0] > E[0] + .12) & (P[:, 0] < E[1] - .12); mid = np.sqrt((E[0] ** 2 + E[1] ** 2) / 2); i = np.argmin(np.abs(P[:, 0] - mid)); R['gap'] = dict(edges=r(E, 3), f=r(P[:, 0], 3), amp=r(P[:, 1]), pair=r(P[:, 2]), m1=m1, m2=m2); near(P[gap, 2], np.array([loss(f) for f in P[gap, 0]]), .03)
    R['gap']['mid'] = [r(P[i, 0], 2), r(P[i, 2], 3), r(loss(P[i, 0]), 3)]; near(P[i, 2], loss(P[i, 0]), .03); say('6 gap: tones pass below %.2f, stop, pass from %.2f to %.2f; in the gap at %.2f each pair leaves %.3f (formula %.3f)' % (*E, P[i, 0], P[i, 2], loss(P[i, 0])))
    q = np.linspace(0, 1, 60); c2 = np.cos(q * np.pi); B = (m1 + m2) * k; w2 = lambda s: (B + s * np.sqrt(B * B - 2 * m1 * m2 * k * k * (1 - c2))) / (m1 * m2); R['gap'].update(q=r(q, 3), low=r(np.sqrt(np.abs(w2(-1))) / TAU), up=r(np.sqrt(w2(1)) / TAU))
json.dump(R, open(OUT, 'w')); say('written')
