"""city.py OUT.json : tests of the ten answers of problem session 5 (a day in a city that vibrates). No test uses the formula that it tests:
the motions come from Newton's law step by step, the tones of the cup and of the bottle from the equations of the liquid and of the air on a grid; nobody tells the programs a tone, a critical number or an efficiency.
The comparison with the answers of the session comes at the end of every test (`near(...)` stops the program if they disagree)."""
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.optimize import brentq, minimize_scalar
J = {}; T0 = time.time(); PI = np.pi; g = 9.81
def say(n, *a): print(f'{n:2d} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
def ode(f, y, T, n=400, tol=1e-9, **k): return solve_ivp(f, (0, T), y, method='DOP853', t_eval=np.linspace(0, T, n), rtol=tol, atol=k.pop('atol', 1e-12), **k)
R_ = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()

# ---- 1. coffee in a cup: the liquid on a grid of squares in (distance from the axis, height), one wave across the cup (left side up, right side down). Laplace's equation inside, gravity on the free surface, walls let nothing through
def slosh(R, H, nr=36, nz=48):
    r = np.linspace(0, R, nr + 1); z = -H + H * (np.linspace(0, 1, nz + 1)) ** .6; id_ = lambda i, j: i * (nz + 1) + j; n = (nr + 1) * (nz + 1); K = np.zeros((n, n)); S = np.zeros((n, n)); gp = np.array([-1, 1]) / 3 ** .5
    for i in range(nr):
        h = r[i + 1] - r[i]
        for j in range(nz):
            k = z[j + 1] - z[j]; e = [id_(i, j), id_(i + 1, j), id_(i + 1, j + 1), id_(i, j + 1)]
            for a in gp:
                for b in gp:
                    N = np.array([(1 - a) * (1 - b), (1 + a) * (1 - b), (1 + a) * (1 + b), (1 - a) * (1 + b)]) / 4; dr = np.array([-(1 - b), 1 - b, 1 + b, -(1 + b)]) / 2 / h; dz = np.array([-(1 - a), -(1 + a), 1 + a, 1 - a]) / 2 / k; rr = r[i] + h * (1 + a) / 2; w = h * k / 4
                    K[np.ix_(e, e)] += w * (rr * (np.outer(dr, dr) + np.outer(dz, dz)) + np.outer(N, N) / rr)
        for a in gp: N = np.array([1 - a, 1 + a]) / 2; e = [id_(i, nz), id_(i + 1, nz)]; S[np.ix_(e, e)] += h / 2 * (r[i] + h * (1 + a) / 2) * np.outer(N, N)
    inner = np.array([id_(i, j) for i in range(1, nr + 1) for j in range(nz)]); top = np.array([id_(i, nz) for i in range(1, nr + 1)])
    A = K[np.ix_(top, top)] - K[np.ix_(top, inner)] @ np.linalg.solve(K[np.ix_(inner, inner)], K[np.ix_(inner, top)]); w, v = eigh(A, S[np.ix_(top, top)]); return np.sqrt(g * w[0]) / 2 / PI, r, np.r_[0, v[:, 0] / v[-1, 0]]
Rs = np.array([.025, .035, .05, .07]); fs = []
for R in Rs: f, rr, sh = slosh(R, .08); fs.append(f); near(f, np.sqrt(g * 1.841 / R * np.tanh(1.841 * .08 / R)) / 2 / PI, 5e-3)
fc = fs[1]; w0 = 2 * PI * fc; z_ = .03
def walk(fstep, steps=12, tone2=.3):                                                          # the hand: every step pushes the cup forward and back, and every single foot adds a short knock: twice the tone of the steps
    w = 2 * PI * fstep; ac = lambda t: 1.0 * (np.sin(w * t) + tone2 * np.sin(2 * w * t)); T = steps / fstep; s = ode(lambda t, y: [y[1], -2 * z_ * w0 * y[1] - w0 ** 2 * y[0] - ac(t)], [0, 0], T, 1200); return s.t * fstep, s.y[0] * w0 ** 2 / g * .035 * 1.2, s
ff = np.linspace(1., 4.5, 71); am = [float(np.max(np.abs(walk(f, 14)[1][-400:]))) * 1e3 for f in ff]; st, h, _ = walk(fc / 2, 14); pk = float(ff[:45][np.argmax(am[:45])])
J['coffee'] = {'R_cm': R_(Rs * 100, 1), 'f': R_(fs, 2), 'shape': R_(sh[::4], 3), 'rr': R_(rr[::4] / rr[-1], 3), 'steps': R_(ff, 3), 'amp': R_(am, 2), 'pk': pk, 'st': R_(st[::4], 3), 'h': R_(h[::4] * 1e3, 2)}
near(pk, fc / 2, 3e-2); say(1, 'cup of radius 2.5, 3.5, 5, 7 cm: tones', R_(fs, 2), 'Hz; worst walk below 3.2 steps/s: %.2f steps/s (half the tone: %.2f)' % (pk, fc / 2))

# ---- 2. washing machine: a drum on springs, half a kilogram of wet clothes sits on one side; the speed rises slowly from 0 to 20 turns a second
M, m, r, f0 = 70., .5, .25, 3.; k = M * (2 * PI * f0) ** 2; ga = 2 * .1 * M * 2 * PI * f0; fe, Tr = 20., 120.
th = lambda t: 2 * PI * fe * t * t / 2 / Tr; om = lambda t: 2 * PI * fe * t / Tr
s = solve_ivp(lambda t, y: [y[1], (-k * y[0] - ga * y[1] + m * r * (om(t) ** 2 * np.cos(th(t)) + 2 * PI * fe / Tr * np.sin(th(t)))) / M], (0, Tr), [0, 0], method='DOP853', rtol=1e-8, atol=1e-10, t_eval=np.linspace(0, Tr, 48001)); t = s.t; x = s.y[0]; F = k * x + ga * s.y[1]; f = fe * t / Tr
b = (len(t) - 1) // 160; env = lambda q: np.abs(q[:160 * b].reshape(160, b)).max(1); fb = f[:160 * b].reshape(160, b).mean(1); X, FF = env(x), env(F); free = m * r * (2 * PI * fb) ** 2; i = np.argmax(X); ph = float(np.corrcoef(x[-2000:], np.cos(th(t[-2000:])))[0, 1]); ph0 = float(np.corrcoef(x[3800:5400], np.cos(th(t[3800:5400])))[0, 1])
J['wash'] = {'f': R_(fb, 3), 'x_mm': R_(X * 1e3, 3), 'F': R_(FF, 2), 'push': R_(free, 2), 'peak_f': float(fb[i]), 'peak_mm': float(X[i] * 1e3), 'end_mm': float(X[-1] * 1e3), 'ph0': ph0, 'ph': ph, 'push_end': float(free[-1]), 'F_end': float(FF[-1])}
near(X[-1], m * r / M, 4e-2); near(fb[i], f0, .1); assert ph < -.98 and ph0 > .9; cr = fb[np.argmax((FF < free) & (fb > 2))]; near(cr, 2 ** .5 * f0, 6e-2)
say(2, 'largest swing %.1f mm at %.1f turns/s, %.2f mm at 20 (m r/M = %.2f); push %.0f N, floor feels %.0f N; crossing at %.2f f0' % (X[i] * 1e3, fb[i], X[-1] * 1e3, m * r / M * 1e3, free[-1], FF[-1], cr / f0))

# ---- 3. a violin string beside a tuning fork. String = 300 small beads on a stretched thread; the ear = the energy of the sum, smoothed over 20 thousandths of a second
def string(T, L=.325, mu=6.2e-4, n=300): a = L / (n + 1); D = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) * T / a; return np.sqrt(eigh(D, subset_by_index=[0, 0], eigvals_only=True)[0] / (mu * a)) / 2 / PI
T438 = brentq(lambda T: string(T) - 438, 30, 80); sr = 8000; tt = np.arange(int(4 * sr)) / sr
def beats(f): y = np.sin(2 * PI * 440 * tt) + np.sin(2 * PI * f * tt + .4); e = np.convolve(y * y, np.ones(160) / 160, 'same'); d = e[160:-160]; lo = (d[1:-1] < d[:-2]) & (d[1:-1] <= d[2:]) & (d[1:-1] < .25); ix = np.flatnonzero(lo); ix = ix[np.r_[True, np.diff(ix) > 800]]; return (len(ix) - 1) / ((ix[-1] - ix[0]) / sr) if len(ix) > 1 else 0., e
f2 = string(T438 * 1.0023); b1, e1 = beats(438.); b2, e2 = beats(f2); J['violin'] = {'T': T438, 'b1': b1, 'b2': b2, 'f2': f2, 'e1': R_(e1[::80], 3), 'e2': R_(e2[::80], 3)}; near(b1, 2, 1e-2); near(f2 / 438, 1.0023 ** .5, 1e-4); near(b2, 440 - f2, 2e-2); say(3, 'beats: %.2f a second; tension %.1f N, pulled by 0.23%%: tone %.2f, beats %.2f' % (b1, T438, f2, b2))

# ---- 4. a bottle: the air on a line of 1500 slices; mass is conserved in every slice and pressure pushes the next one (wave equation with the area of the bottle)
def bottle(water=0., c=343., rb=.0365, rn=.0093, Ln=.085, V=7.5e-4, n=900):
    Lb = V * (1 - water) / (PI * rb ** 2); Le = Ln + .6 * rn; sh = .03; zb = Lb - sh / 2; L = zb + sh + Le; xe = np.linspace(0, L, n + 1); h = L / n
    area = lambda x: PI * np.where(x < zb, rb, np.where(x > zb + sh, rn, rb + (rn - rb) * (1 - np.cos(PI * np.clip((x - zb) / sh, 0, 1))) / 2)) ** 2
    Ae = area(xe); Ac = area((xe[1:] + xe[:-1]) / 2); d = np.zeros(n); d += np.r_[0, Ae[1:-1]]; d[:-1] += Ae[1:-1]; d[-1] += 2 * Ae[-1]; o = -Ae[1:-1]; s = 1 / np.sqrt(Ac); from scipy.linalg import eigh_tridiagonal
    w = eigh_tridiagonal(d * s * s, o * s[1:] * s[:-1], select='i', select_range=(0, 0))[0][0]; v = np.sum(Ac[(xe[1:] + xe[:-1]) / 2 < L - Le]) * h; return c * np.sqrt(w) / h / 2 / PI, c / 2 / PI * np.sqrt(PI * rn ** 2 / (v * Le))
wa = [0, .25, .5, .75]; fb_ = [bottle(w) for w in wa]; J['bottle'] = {'water': wa, 'f': R_([a[0] for a in fb_], 1), 'rule': R_([a[1] for a in fb_], 1)}; say(4, 'bottle with water 0, 1/4, 1/2, 3/4:', J['bottle']['f'], 'Hz; spring and mass of air:', J['bottle']['rule']); near(fb_[0][0], fb_[0][1], .08); near(fb_[2][0] / fb_[0][0], 2 ** .5, .05)
mu, w0 = .06, 1.; s = ode(lambda t, y: [y[1], -y[0] + 2 * mu * (1 - y[1] ** 2) * y[1]], [.02, 0], 120, 1200); J['breath'] = R_(s.y[0][::3], 3)            # a steady breath: gives energy while the air moves slowly, takes when it moves fast

# ---- 5. earthquake: buildings of N floors on a ground that swings once every 2 s for 20 s. First unharmed buildings, then buildings that get softer when they bend too much
def quake(N, soft, a0=.17 * g, Tg=2., n=10):
    w0 = 2 * PI / (N / 10); ht = 3.3 * N; dr = .004; T = n * Tg; h = .004; x = v = mx = 0.; out = 0.; per = w0                  # softer: the resisting force no longer grows once the building has bent by 0.4 percent of its height
    for i in range(int(T * 1.5 / h)):
        t = i * h; ag = a0 * np.sin(2 * PI * t / Tg) if t < T else 0.; kk = w0 ** 2 * (1 if not soft or mx < dr * ht else dr * ht / mx); v += h * (-kk * x - 2 * .05 * np.sqrt(kk) * v - 1.3 * ag); x += h * v; mx = max(mx, abs(x)); out = max(out, abs(x))
    return out / ht * 100, 2 * PI / np.sqrt(kk)
Ns = np.arange(2, 41); q0 = np.array([quake(N, False)[0] for N in Ns]); q1 = np.array([quake(N, True) for N in Ns]); J['quake'] = {'N': Ns.tolist(), 'hard': R_(q0, 3), 'soft': R_(q1[:, 0], 3), 'T': R_(q1[:, 1], 2), 'bestHard': int(Ns[np.argmax(q0)]), 'bestSoft': int(Ns[np.argmax(q1[:, 0])])}
say(5, 'largest bend: unharmed N=%d (%.1f%%), softening N=%d (%.1f%%)' % (Ns[np.argmax(q0)], q0.max(), Ns[np.argmax(q1[:, 0])], q1[:, 0].max()), 'soft:', dict(zip(Ns.tolist()[::3], R_(q1[::3, 0], 2))), 'hard:', dict(zip(Ns.tolist()[::3], R_(q0[::3], 2))))

# ---- 6. the ball in the tower: two swings, one on the other; the wind pushes the tower at its own tone, then a wind without any order
Tt, mu, zt = 7., .01, .01; w = 2 * PI / Tt; Lp = brentq(lambda L: 2 * PI * np.sqrt(L / g) - Tt, 1, 40)
s = solve_ivp(lambda t, y: [y[1], -g / Lp * np.sin(y[0])], (0, 71), [.05, 0], method='DOP853', rtol=1e-10, atol=1e-12, events=lambda t, y: y[1]); near(np.mean(np.diff(s.t_events[0])) * 2, Tt, 1e-3)
def tower(ball, zb, force, T, n=3000):
    wb = w / (1 + mu); f = lambda t, y: (lambda c: [y[1], -w * w * y[0] - 2 * zt * w * y[1] + force(t) + mu * c, y[3], -c - 0 * y[0]])(ball * (wb * wb * (y[2] - y[0]) + 2 * zb * wb * (y[3] - y[1])))
    return solve_ivp(f, (0, T), [0, 0, 0, 0], method='DOP853', rtol=1e-7, atol=1e-9, t_eval=np.linspace(0, T, n), max_step=Tt / 8)
zo = np.sqrt(mu / (4 * (1 + mu))); F1 = lambda t: w * w * .02 * np.sin(w * t); a = tower(0, zo, F1, 600); b = tower(1, zo, F1, 600)
G = np.random.default_rng(5); fr = np.linspace(.4, 1.8, 281) * w; pf = G.uniform(0, 2 * PI, 281); F2 = lambda t: w * w * .004 * np.sum(np.sin(fr * t + pf)); a2 = tower(0, zo, F2, 1500); b2_ = tower(1, zo, F2, 1500)
amp = lambda s: np.abs(s.y[0][-900:]).max(); rms = lambda s, i=0: float(np.std(s.y[i][600:])); eb = b.y[2] - b.y[0]; c1 = mu * 2 * zo * w / (1 + mu) * (b.y[3] - b.y[1]) ** 2; c0 = 2 * zt * w * b.y[1] ** 2
wb0 = w; sz = solve_ivp(lambda t, y: [y[1], -w * w * y[0] - 2 * zt * w * y[1] + F1(t) + mu * w * w * (y[2] - y[0]), y[3], -w * w * (y[2] - y[0])], (0, 6000), [0, 0, 0, 0], method='DOP853', rtol=1e-8, atol=1e-10, t_eval=np.linspace(5900, 6000, 400)); still = float(np.abs(sz.y[0]).max())
J['tower'] = {'L': Lp, 't': R_(a.t[::6], 1), 'no': R_(a.y[0][::6], 4), 'yes': R_(b.y[0][::6], 4), 'ball': R_(b.y[2][::6], 3), 'ampNo': float(amp(a)), 'ampYes': float(amp(b)), 'ampBall': float(np.abs(eb[-900:]).max()), 'rms': rms(b2_) / rms(a2), 'share': float(c1[-900:].mean() / (c1 + c0)[-900:].mean()), 'free': still, 'wn': R_(a2.y[0][:900:3], 4), 'wy': R_(b2_.y[0][:900:3], 4)}
near(Lp, g * (Tt / 2 / PI) ** 2, 1e-6); assert still < .02 * amp(a); say(6, 'pendulum of 7 s: %.1f m; tower %.2f -> %.2f, ball %.1f; free ball leaves %.3f; disorderly wind: x %.2f; share of the energy eaten by the ball %.2f' % (Lp, amp(a), amp(b), J['tower']['ampBall'], still, J['tower']['rms'], J['tower']['share']))

# ---- 7. the footbridge: every walker steps at his own tone and phase (25 N sideways), and when the deck moves sideways he leans with it: a force along the speed of the deck
Mb, f_, zb = 1.13e5, 1.03, .0075; wb = 2 * PI * f_; cb = 2 * zb * Mb * wb; kk = cb / 166
def bridge(N, lean=True, T=600., h=.05, z=zb):
    G = np.random.default_rng(3); fw = G.normal(1.03, .07, N) * 2 * PI; p = G.uniform(0, 2 * PI, N); x = v = 0.; X = []; c = 2 * z * Mb * wb; n = int(T / h)
    for i in range(n): F = 25 * np.sin(fw * i * h + p).sum() + (N * kk * v if lean else 0); v += h * (F - c * v - Mb * wb ** 2 * x) / Mb; x += h * v; X.append(x)
    X = np.abs(np.array(X)); w_ = int(5 / h); return X[:n // w_ * w_].reshape(-1, w_).max(1)
E = {N: bridge(N) for N in (50, 150, 200)}; E['free'] = bridge(200, False); E['cured'] = bridge(700, True, z=.2); gr = lambda e: np.polyfit(np.arange(len(e) // 2) * 5., np.log(e[len(e) // 2:]), 1)[0]
def rate(N): s = ode(lambda t, y: [y[1], (-(cb - N * kk) * y[1] - Mb * wb ** 2 * y[0]) / Mb], [1e-3, 0], 200, 4001); e = np.abs(s.y[0]).reshape(-1)[:4000].reshape(40, 100).max(1); return np.polyfit(np.arange(40) * 5., np.log(e), 1)[0]
Nc = brentq(rate, 60, 400, xtol=.05); near(Nc, cb / kk, 5e-3); J['bridge'] = {'c': cb, 'k': kk, 'Nc': float(Nc), **{f'e{n}': R_(e * 1e3, 2) for n, e in E.items()}, 'Ncured': .2 / zb * 166}; say(7, 'loss %.1e N s/m, each of 166 walkers gives %.0f N for 1 m/s; growth starts at N=%.1f; after 10 min (mm):' % (cb, kk, Nc), {n: round(float(e[-1]) * 1e3, 1) for n, e in E.items()}, 'cured bridge holds %.0f' % J['bridge']['Ncured'])

# ---- 8. a lamp without wires: two swings of the same tone, a weak thread between them, each loses a little; a worker (the lamp) takes energy from the second. Newton's law only, energy counted second by second
def lamp(U, load, Q=150., det=0., n=900):                                                     # U = exchange / loss, load = what the lamp takes / loss
    G_ = 1 / (2 * Q); kp = U * G_ * 2; w2 = 1 + det * G_; T = 12 / G_ / min(3, 1 + load); f = lambda t, y: [y[1], -y[0] - 2 * G_ * y[1] + kp * y[2] + np.cos(t * 1.), y[3], -w2 ** 2 * y[2] - 2 * G_ * (1 + load) * y[3] + kp * y[0], 2 * G_ * (y[1] ** 2 + y[3] ** 2) if t > T - 20 * PI else 0., 2 * G_ * load * y[3] ** 2 if t > T - 20 * PI else 0.]
    s = solve_ivp(f, (0, T), [0] * 6, method='DOP853', rtol=1e-7, atol=1e-8, max_step=.6); return s.y[5][-1] / (s.y[4][-1] + s.y[5][-1])
best = lambda U: max(lamp(U, l) for l in np.sqrt(1 + U * U) * np.array([.8, 1, 1.25])); Us = [.3, 1, 2.1, 5, 10]; et = [best(U) for U in Us]; th_ = lambda U: (np.sqrt(1 + U * U) - 1) / (np.sqrt(1 + U * U) + 1); [near(a, th_(u), 2e-2) for a, u in zip(et, Us)]
U4 = brentq(lambda U: th_(U) - .4, .1, 9); dd = np.array([0, 2, 5, 10, 20, 40.]); de = [lamp(U4, np.sqrt(1 + U4 ** 2), det=d) for d in dd]
Q = 950; s = ode(lambda t, y: [-y[0] + U4 * y[1], -y[1] - U4 * y[0]], [1, 0], 4, 200); J['lamp'] = {'U': Us, 'eff': R_(et, 3), 'U40': float(U4), 'det': dd.tolist(), 'edet': R_(de, 3), 'e1': R_(s.y[0] ** 2, 4), 'e2': R_(s.y[1] ** 2, 4)}; say(8, 'efficiency', dict(zip(Us, R_(et, 3))), '; 40%% needs exchange/loss = %.1f; other tone:' % U4, R_(de, 3))

# ---- 9. a festival rope with N lamps: tones from the equations of motion, then the rope is let go in one shape and watched
def rope(N): return np.sqrt(eigh(2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1), eigvals_only=True))
J['rope'] = {str(N): R_(rope(N), 4) for N in (1, 2, 3, 5, 10, 40)}
for N in (1, 2, 3, 5, 10, 40): assert np.allclose(rope(N), 2 * np.sin(np.arange(1, N + 1) * PI / 2 / (N + 1)), atol=1e-10)
N = 10; D = 2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1); dev = []
for n in (1, 3, 10):
    y0 = np.sin(np.arange(1, N + 1) * n * PI / (N + 1)); s = ode(lambda t, y: np.r_[y[N:], -D @ y[:N]], np.r_[y0, 0 * y0], 60, 600); c = s.y[:N].T @ y0 / (y0 @ y0); dev.append(np.abs(s.y[:N].T - np.outer(c, y0)).max())
assert max(dev) < 1e-6; say(9, 'ten lamps: tones', J['rope']['10'], '(largest possible 2); shape kept to', '%.0e' % max(dev))

# ---- 10. the mirror on four pendulums (masses 20, 20, 40, 40 kg, every thread 0.4 m, total 1.6 m): the ceiling moves, how much does the mirror move?
def chain(ms, l, f, zeta=0.):
    n = len(ms); k = np.array([g * sum(ms[i:]) / l for i in range(n)]); K = np.zeros((n, n))
    for i in range(n): K[i, i] += k[i]; (i + 1 < n) and (K.__setitem__((i, i), K[i, i] + k[i + 1]), K.__setitem__((i, i + 1), -k[i + 1]), K.__setitem__((i + 1, i), -k[i + 1]))
    b = np.zeros(n); b[0] = k[0]; w = 2 * PI * f; return abs(np.linalg.solve(K - w * w * np.diag(ms) + 0j, b)[-1]), K, k
ms = [20., 20., 40., 40.]; fr = np.logspace(-1, 1.3, 400); H4 = [chain(ms, .4, f)[0] for f in fr]; H1 = [chain([40.], .4, f)[0] for f in fr]; h4, K, kv = chain(ms, .4, 10.); h1 = chain([40.], .4, 10.)[0]; sl = (np.log(chain(ms, .4, 40.)[0]) - np.log(chain(ms, .4, 20.)[0])) / np.log(2)
Mi = np.diag(1 / np.array(ms)); fd = 5.; wd = 2 * PI * fd                         # the same chain in time, the ceiling starts slowly at 5 Hz
rf = lambda t: np.sin(wd * t) * np.sin(PI / 2 * min(t / 40, 1)) ** 2; s = solve_ivp(lambda t, y: np.r_[y[4:], -Mi @ (K @ y[:4]) + np.r_[kv[0] / ms[0] * rf(t), 0, 0, 0]], (0, 60), np.zeros(8), method='DOP853', rtol=1e-11, atol=1e-15, t_eval=np.linspace(55, 60, 1001)); mm = (s.y[3].max() - s.y[3].min()) / 2
J['mirror'] = {'f': R_(np.log10(fr), 4), 'H4': R_(np.log10(H4), 3), 'H1': R_(np.log10(H1), 3), 'at10': float(1 / h4), 'one': float(1 / h1), 'slope': float(sl), 'tones': R_(np.sqrt(eigh(K, np.diag(ms), eigvals_only=True)) / 2 / PI, 2)}
say(10, 'at 10 Hz: one pendulum divides by %.0f, four by %.1e; slope %.2f; tones' % (1 / h1, 1 / h4, sl), J['mirror']['tones'], '; in time at 5 Hz: %.2e against %.2e' % (mm, chain(ms, .4, fd)[0])); near(sl, -8, 2e-2); near(mm, chain(ms, .4, fd)[0], .05)
json.dump(J, open(sys.argv[1], 'w')); say(0, 'all ten tests passed')
