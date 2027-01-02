"""energy.py OUT.json : the simulations of Lecture 7. The programs know forces and Newton's law; nobody tells them which energy is conserved.
1. a bead on a hoop that a motor turns: E = T + U, the work of the motor, and E - Omega * (angular momentum)
2. Voyager 2 at Jupiter: the real track (NASA/JPL Horizons, voyager.json), and a program with the Sun, the moving Jupiter and Newton's law
3. a body on a spring: friction -gamma v; and the same body with no friction, joined to many small oscillators
4. a satellite in thin air: it loses energy and gets faster
SI units unless another unit is written."""
import numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); out = {}


def rk4(f, s, t0, h, n, keep=1):
    R = [s.copy()]; t = t0
    for i in range(1, n + 1):
        a = f(t, s); b = f(t + h / 2, s + h / 2 * a); c = f(t + h / 2, s + h / 2 * b); d = f(t + h, s + h * c); s = s + h / 6 * (a + 2 * b + 2 * c + d); t += h
        if i % keep == 0: R.append(s.copy())
    return np.array(R)


# 1. bead of 10 g on a hoop of radius 10 cm, 2.5 turns a second. The wire is a very stiff spring: it holds the distance R from the centre and the plane of the hoop. It is turned by the motor at a steady rate.
g, m, R, Om, ks = 10., .01, .1, 2 * np.pi * 2.5, 4e3


def wire(t, x, v):
    """force of the wire on the bead, along the radius and across the plane of the turning hoop"""
    r = np.linalg.norm(x); e = x / r; n = np.array([-np.sin(Om * t), np.cos(Om * t), 0]); return -ks * (r - R) * e - ks * (x @ n) * n


def bead(t, s):
    x, v = s[:3], s[3:6]; F = wire(t, x, v); return np.concatenate([v, F / m - np.array([0, 0, g]), [F @ v]])                       # last entry: work done by the wire, that is by the motor


a0 = .35; x0 = R * np.array([np.sin(a0), 0, -np.cos(a0)]); s0 = np.concatenate([x0, [0, Om * x0[0], 0], [0]]); h = 2e-5; P = rk4(bead, s0, 0, h, 100000, 200); t = np.arange(len(P)) * h * 200; x, v, W = P[:, :3], P[:, 3:6], P[:, 6]
T = m * (v ** 2).sum(1) / 2; U = m * g * (x[:, 2] + R); E = T + U; lz = m * (x[:, 0] * v[:, 1] - x[:, 1] * v[:, 0]); H = E - Om * lz; th = np.degrees(np.arctan2(np.hypot(x[:, 0], x[:, 1]), -x[:, 2]))
print(f'1. hoop: E between {E.min()*1e3:.2f} and {E.max()*1e3:.2f} mJ; E - work of the motor changes by {np.ptp(E - W)*1e3:.1e} mJ; H = E - Omega l between {H.min()*1e3:.3f} and {H.max()*1e3:.3f} mJ; angle {th.min():.0f} to {th.max():.0f} degrees'); assert np.ptp(H) < .03 * np.ptp(E)
out['hoop'] = dict(t=t.round(4).tolist(), th=th.round(3).tolist(), E=(E * 1e3).round(5).tolist(), W=(W * 1e3).round(5).tolist(), H=(H * 1e3).round(5).tolist())

# 2. Voyager 2. km, s. The track of the real probe, and a program that starts 60 days before the closest point
V = json.load(open(HERE + '/voyager.json')); jd = np.array(V['jd']); C, Ju = np.array(V['craft']), np.array(V['jupiter']); ts = (jd - jd[400]) * 86400.; GS, GJ = 1.32712e11, 1.26687e8
sp = np.linalg.norm(C[:, 3:], axis=1); rel = np.linalg.norm(C[:, 3:] - Ju[:, 3:], axis=1); d = np.linalg.norm(C[:, :3] - Ju[:, :3], axis=1)
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import solve_ivp
Jp = CubicHermiteSpline(ts, Ju[:, :3], Ju[:, 3:])
f = lambda t, s: np.concatenate([s[3:], -GS * s[:3] / np.linalg.norm(s[:3]) ** 3 - GJ * (s[:3] - Jp(t)) / np.linalg.norm(s[:3] - Jp(t)) ** 3])
i0, i1 = 400 - 240, 400 + 240; sol = solve_ivp(f, (ts[i0], ts[i1]), C[i0], t_eval=ts[i0:i1 + 1], rtol=1e-10, atol=1e-6); q = sol.y.T; vs = np.linalg.norm(q[:, 3:], axis=1); miss = np.linalg.norm(q[:, 3:] - C[i0:i1 + 1, 3:], axis=1)
e1, e2 = C[i0, 3:], C[i1, 3:]; gain = (e2 @ e2 - e1 @ e1) / 2; Vj = Ju[400, 3:]; push = Vj @ (e2 - e1)
print(f'2. Voyager 2: speed seen from the Sun {sp[i0]:.1f} -> {sp[i1]:.1f} km/s (60 days before and after); seen from Jupiter {rel[i0]:.2f} -> {rel[i1]:.2f}; closest {d.min():.3g} km; Jupiter {np.linalg.norm(Vj):.2f} km/s; energy per kg {gain:.0f}, V.dv {push:.0f} km2/s2; program against the real track: final speed {vs[-1]:.2f}, largest error a day away from the closest point {np.delete(miss, slice(236, 245)).max():.2f} km/s')
M7, MJ = 721.9, 1.898e27; print(f'   Jupiter: lost {M7 * gain * 1e6:.2g} J, its speed changes by {M7 * np.linalg.norm(e2 - e1) * 1e3 / MJ:.1g} m/s')
ex, ey = Vj / np.linalg.norm(Vj), None; n3 = np.cross(Ju[400, :3], Vj); n3 /= np.linalg.norm(n3); ey = np.cross(n3, ex); pl = lambda a: np.stack([a @ ex, a @ ey], 1); j0 = Ju[400, :3]
out['voyager'] = dict(day=(ts / 86400).round(3).tolist(), sun=sp.round(3).tolist(), jup=rel.round(3).tolist(), d=d.round(0).tolist(), craft=(pl(C[:, :3] - j0) / 1e6).round(4).tolist(), jupiter=(pl(Ju[:, :3] - j0) / 1e6).round(4).tolist(), rel=(pl(C[:, :3] - Ju[:, :3]) / 1e6).round(4).tolist(), simday=(sol.t / 86400).round(3).tolist(), sim=vs.round(3).tolist(), Vj=float(np.linalg.norm(Vj)), gain=gain, push=push)

# 3. a body, 1 kg, spring 1 N/m (angular frequency 1 rad/s). a) friction -2 R', gamma = .1 kg/s. b) no friction at all: 400 small oscillators, every one pulls the body with a spring along the line; total energy is counted
ga = .1; K0 = 1.; f = lambda t, s: np.array([s[1], -K0 * s[0] - ga * s[1]]); A = rk4(f, np.array([1., 0]), 0, .01, 8000, 10)


def bath(N):
    """the body joined to N small oscillators; masses and springs are chosen so that for large N the sum of their pulls acts like -gamma v"""
    w = (np.arange(N) + .5) * 3. / N; mk = 2 * ga / np.pi * (3. / N) / w ** 2; kk = mk * w ** 2

    def many(t, s):
        x, v = s[0], s[1]; y, u = s[2:2 + N], s[2 + N:]; F = kk * (y - x); return np.concatenate([[v, -K0 * x + F.sum()], u, -F / mk])
    B = rk4(many, np.concatenate([[1., 0], np.full(N, 1.), np.zeros(N)]), 0, .01, 8000, 10); x, v, y, u = B[:, 0], B[:, 1], B[:, 2:2 + N], B[:, 2 + N:]
    return x, y, v ** 2 / 2 + K0 * x ** 2 / 2, (mk * u ** 2 / 2 + kk * (y - x[:, None]) ** 2 / 2).sum(1)


xb, yy, Eb, Eo = bath(400); xf, yf, Ef, Eg = bath(6)
tt = np.arange(len(A)) * .1; Ea = A[:, 1] ** 2 / 2 + K0 * A[:, 0] ** 2 / 2
print(f'3. friction: energy {Ea[0]:.3f} -> {Ea[200]:.3f} at t = 20 (formula e^(-gamma t): {.5*np.exp(-2):.3f}); many oscillators: body {Eb[0]:.3f} -> {Eb[200]:.3f}, the others {Eo[0]:.3f} -> {Eo[200]:.3f}, sum changes by {np.ptp(Eb + Eo):.1e}; largest distance between the two motions {np.abs(xb - A[:, 0])[:800].max():.3f}')
print(f'   only 6 oscillators: the body has lost {1-Ef[:300].min()/.5:.0%} of its energy, then up to {Ef[300:].max()/.5:.0%} of the start comes back'); assert np.ptp(Eb + Eo) < 1e-6 and np.ptp(Ef + Eg) < 1e-6
out['damp'] = dict(t=tt.round(2).tolist(), x=A[:, 0].round(4).tolist(), E=Ea.round(5).tolist(), xb=xb.round(4).tolist(), Eb=Eb.round(5).tolist(), Eo=Eo.round(5).tolist(), y=yy[:, ::20].round(3).tolist(), xf=xf.round(4).tolist(), Ef=Ef.round(5).tolist(), yf=yf.round(3).tolist())

# 4. a satellite, 260 kg, drag coefficient times area 10 m2, air that gets thinner by e every 35 km, 2.5e-10 kg/m3 at 210 km
GM, RE = 3.986e14, 6.371e6; rho = lambda r: 2.5e-10 * np.exp(-(r - RE - 2.1e5) / 3.5e4); cA, ms = 10., 260.


def sat(storm):
    def f(t, s):
        r = np.hypot(s[0], s[1]); v = np.hypot(s[2], s[3]); a = -GM / r ** 3; b = -storm * rho(r) * cA * v / (2 * ms); return [s[2], s[3], a * s[0] + b * s[2], a * s[1] + b * s[3], storm * rho(r) * cA * v ** 3 / 2]
    r0 = RE + 2.1e5; low = lambda t, s: np.hypot(s[0], s[1]) - RE - 1.2e5; low.terminal = True
    s = solve_ivp(f, (0, 40 * 86400), [r0, 0, 0, np.sqrt(GM / r0), 0], rtol=1e-9, atol=1e-3, events=low, max_step=600); return s


o = {}
for name, k in (('quiet', 1.), ('storm', 1.5)):
    s = sat(k); r = np.hypot(s.y[0], s.y[1]); v = np.hypot(s.y[2], s.y[3]); T = ms * v ** 2 / 2; U = -GM * ms / r; Q = s.y[4]; n = len(r); z = slice(0, n, max(1, n // 400))
    print(f'4. satellite, {name}: {s.t[-1]/86400:.2f} days from 210 to 120 km; speed {v[0]:.0f} -> {v[-1]:.0f} m/s; change of T {T[-1]-T[0]:.3g} J, of U {U[-1]-U[0]:.3g} J, of E {T[-1]+U[-1]-T[0]-U[0]:.3g} J, heat {Q[-1]:.3g} J')
    o[name] = dict(day=(s.t[z] / 86400).round(4).tolist(), alt=((r[z] - RE) / 1e3).round(3).tolist(), v=v[z].round(2).tolist(), T=((T[z] - T[0]) / 1e6).round(3).tolist(), U=((U[z] - U[0]) / 1e6).round(3).tolist(), Q=(Q[z] / 1e6).round(3).tolist())
out['sat'] = o
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'energy.json', 'w'))
