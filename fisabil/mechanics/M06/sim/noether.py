"""noether.py OUT.json : the simulations of Lecture 6. Every program knows forces and Newton's law only; nobody tells it what is conserved.
1. two pucks with a spring that also rubs inside: total momentum, energy
2. a planet in x, y: x p_y - y p_x
3. a particle near an attracting screw: p_z, l_z and l_z + c p_z
4. a small world: a planet made of masses with springs that rub, and a moon: spin, orbit, sum, energy
5. the action of a real path that is shifted: the change comes from the two ends only
6. the real Earth and Moon: from the measured recession of the Moon to the length of the day (numbers, no simulation)
Units are written in every part."""
import numpy as np, json, sys
out = {}


def rk4(f, s, h, n, keep=1):
    R = [s.copy()]
    for i in range(1, n + 1):
        a = f(s); b = f(s + h / 2 * a); c = f(s + h / 2 * b); d = f(s + h * c); s = s + h / 6 * (a + 2 * b + 2 * c + d)
        if i % keep == 0: R.append(s.copy())
    return np.array(R)


# 1. two equal pucks on ice: 1 kg each, spring 20 N/m, natural length 1 m, friction inside the spring .25 kg/s
m, k, l0, c = 1., 20., 1., .25


def pucks(s):
    x1, x2, v1, v2 = s; F = k * (x2 - x1 - l0) + c * (v2 - v1); return np.array([v1, v2, F / m, -F / m])


h = 2e-3; P = rk4(pucks, np.array([0., 1., 0., 1.6]), h, 4000, 20); x1, x2, v1, v2 = P.T; p = m * (v1 + v2); E = m * (v1 ** 2 + v2 ** 2) / 2 + k * (x2 - x1 - l0) ** 2 / 2
print(f'1. pucks: momentum {p[0]:.6f} -> {p[-1]:.6f} kg m/s (largest change {np.ptp(p):.1e}), energy {E[0]:.3f} -> {E[-1]:.3f} J'); assert np.ptp(p) < 1e-10 and E[-1] < .7 * E[0]
out['pucks'] = dict(t=(np.arange(len(P)) * h * 20).round(4).tolist(), x1=x1.round(5).tolist(), x2=x2.round(5).tolist(), p1=(m * v1).round(5).tolist(), p2=(m * v2).round(5).tolist(), p=p.round(8).tolist(), E=E.round(5).tolist())

# 2. a planet, mass 1, attraction 1/r^2, in x and y (units: radius of the circle 1, its speed 1)
g = lambda s: np.concatenate([s[2:], -s[:2] / np.hypot(*s[:2]) ** 3]); P = rk4(g, np.array([1.6, 0, 0, .55]), 1e-3, 9000, 25); x, y, u, v = P.T; L = x * v - y * u
print(f'2. planet: x p_y - y p_x changes by {np.ptp(L):.1e}; p_x between {u.min():.2f} and {u.max():.2f}'); assert np.ptp(L) < 1e-9 and np.ptp(u) > 1
out['planet'] = dict(t=(np.arange(len(P)) * .025).round(3).tolist(), x=x.round(5).tolist(), y=y.round(5).tolist(), vx=u.round(5).tolist(), vy=v.round(5).tolist(), l=L.round(8).tolist())

# 3. the screw: the curve (R cos a, R sin a, C a); U = -A exp(-d^2 / (2 w^2)), d = distance to the nearest windings; mass 1, lengths in units of R
R, C, A, w, H = 1., .35, 3., .45, 1e-5


def Uscrew(q):
    """energy near the screw: a sum over small pieces of the wire, straight from its points"""
    a0 = q[2] / C; a = a0 + AA; d2 = (q[0] - R * np.cos(a)) ** 2 + (q[1] - R * np.sin(a)) ** 2 + (q[2] - C * a) ** 2; return -A * np.exp(-d2 / (2 * w * w)).sum() * DA


DA = 2 * np.pi / 120; AA = (np.arange(-360, 361)) * DA


def Fscrew(q):
    a = np.round(q[2] / C / DA) * DA + AA; d = np.array([q[0] - R * np.cos(a), q[1] - R * np.sin(a), q[2] - C * a]); return -A / w ** 2 * (d * np.exp(-(d * d).sum(0) / (2 * w * w))).sum(1) * DA


f = lambda s: np.concatenate([s[3:], Fscrew(s[:3])]); P = rk4(f, np.array([1.25, 0, 0, .0, .35, 1.55]), 2e-3, 9000, 10); q, v = P[:, :3], P[:, 3:]; lz = q[:, 0] * v[:, 1] - q[:, 1] * v[:, 0]; pz = v[:, 2]; S = lz + C * pz
print(f'3. screw: l_z between {lz.min():.2f} and {lz.max():.2f}, c p_z between {C * pz.min():.2f} and {C * pz.max():.2f}, the sum {S[0]:.5f} changes by {np.ptp(S):.1e}; r between {np.hypot(q[:,0],q[:,1]).min():.2f} and {np.hypot(q[:,0],q[:,1]).max():.2f}, z to {q[-1,2]:.1f}')
assert np.ptp(S) < 2e-3 and np.ptp(lz) > .2 and np.ptp(pz) > .5
out['screw'] = dict(R=R, c=C, t=(np.arange(len(P)) * .02).round(3).tolist(), q=q.round(4).tolist(), lz=lz.round(5).tolist(), pz=pz.round(5).tolist(), C=S.round(6).tolist())

# 4. a small world. G = 1. Planet: a centre and two rings of masses joined by springs with friction along the line between the two masses; moon: one mass on a circle.
#    The planet is soft and close to its moon, so that one sees in 60 months what the Earth needs billions of years for. Every force acts along the line between two bodies.
Mp, Mm, Rp, a0 = 1., .3, 1., 3.3; N1, N2 = 9, 18
pos = [[0, 0]] + [[.5 * np.cos(2 * np.pi * i / N1), .5 * np.sin(2 * np.pi * i / N1)] for i in range(N1)] + [[np.cos(2 * np.pi * i / N2), np.sin(2 * np.pi * i / N2)] for i in range(N2)]; pos = np.array(pos); n = len(pos); mi = np.full(n, Mp / n)
I, J = np.triu_indices(n, 1); d0 = np.linalg.norm(pos[I] - pos[J], axis=1); near = d0 < .62; I, J, d0 = I[near], J[near], d0[near]; Ks, Cs = .2, .2
M = np.append(mi, Mm); n1 = len(d0); iu, ju = np.triu_indices(n, 1); B = np.zeros((n, len(d0))); B[I, np.arange(n1)] = 1; B[J, np.arange(n1)] = -1


def world(s):
    X, V = s.reshape(2, n + 1, 2); Fo = np.zeros((n + 1, 2)); d = X[I] - X[J]; r = np.sqrt((d * d).sum(1)); e = d / r[:, None]; fs = -(Ks * (r - d0) + Cs * ((V[I] - V[J]) * e).sum(1)); Fo[:n] = B @ (fs[:, None] * e)
    d = X[:n] - X[n]; r2 = (d * d).sum(1); fg = -(mi * Mm / r2 ** 1.5)[:, None] * d; Fo[:n] += fg; Fo[n] -= fg.sum(0); return np.concatenate([V.ravel(), (Fo / M[:, None]).ravel()])


def measure(s):
    X, V = s.reshape(2, n + 1, 2); xc = (mi[:, None] * X[:n]).sum(0) / Mp; vc = (mi[:, None] * V[:n]).sum(0) / Mp; x, v = X[:n] - xc, V[:n] - vc; sp = (mi * (x[:, 0] * v[:, 1] - x[:, 1] * v[:, 0])).sum(); In = (mi * (x * x).sum(1)).sum()
    tot = (M * (X[:, 0] * V[:, 1] - X[:, 1] * V[:, 0])).sum(); d = np.linalg.norm(X[I] - X[J], axis=1); E = (M * (V * V).sum(1)).sum() / 2 + Ks * ((d - d0) ** 2).sum() / 2 - (mi * Mm / np.linalg.norm(X[:n] - X[n], axis=1)).sum()
    return sp, sp / In, tot - sp, tot, E, np.linalg.norm(X[n] - xc)


om = np.sqrt((Mp + Mm) / a0 ** 3); w0 = .6; X = np.vstack([pos, [a0, 0]]); V = np.vstack([w0 * np.c_[-pos[:, 1], pos[:, 0]], [0, om * a0]]); vc = (M[:, None] * V).sum(0) / M.sum(); xc = (M[:, None] * X).sum(0) / M.sum(); s = np.concatenate([(X - xc).ravel(), (V - vc).ravel()])
month = 2 * np.pi / om; h = .04; nn = int(60 * month / h); keep = 20; W = rk4(world, s, h, nn, keep); Q = np.array([measure(a) for a in W]); tm = np.arange(len(W)) * h * keep / month; z = tm > 3; av = lambda a: np.convolve(a, np.ones(41) / 41, 'valid')
print(f'4. small world, {tm[-1]:.0f} months: spin rate after 3 months {Q[z,1][0]:.3f}, at the end {Q[-1,1]:.3f} (orbit at the start {om:.3f}), distance {av(Q[:,5])[0]:.3f} -> {av(Q[:,5])[-1]:.3f}, energy {Q[0,4]:.4f} -> {Q[-1,4]:.4f}, sum of angular momentum {Q[0,3]:.6f}, largest change {np.ptp(Q[:,3]):.1e}')
assert np.ptp(Q[:, 3]) < 1e-5 * Q[0, 3] * 10 and av(Q[:, 5])[-1] > av(Q[:, 5])[0] * 1.01 and Q[-1, 1] < .9 * Q[z, 1][0] and Q[-1, 4] < Q[0, 4]
out['world'] = dict(t=tm.round(4).tolist(), spin=Q[:, 0].round(6).tolist(), rate=Q[:, 1].round(5).tolist(), orb=Q[:, 2].round(6).tolist(), sum=Q[:, 3].round(7).tolist(), E=Q[:, 4].round(6).tolist(), r=Q[:, 5].round(5).tolist(), links=[I.tolist(), J.tolist()], X=W[:330, :2 * (n + 1)].round(2).tolist(), n=n)

# 5. a ball in the air (mass 1, g = 10): the whole path shifted by eps; S is added up from the picture of the path, not from a formula
t = np.linspace(0, 1.2, 2001); dt = t[1] - t[0]; mid = lambda a: (a[1:] + a[:-1]) / 2


def act(x, y): vx, vy = np.diff(x) / dt, np.diff(y) / dt; return ((vx ** 2 + vy ** 2) / 2 - 10 * mid(y)).sum() * dt


x, y = 3 * t, 6 * t - 5 * t * t; e = 1e-3; S0 = act(x, y); rows = []
for name, Kx, Ky in (('to the side', 1 + 0 * t, 0 * t), ('upwards', 0 * t, 1 + 0 * t), ('turned', -y, x)):
    dS = (act(x + e * Kx, y + e * Ky) - act(x - e * Kx, y - e * Ky)) / (2 * e); pk = 3 * Kx + (6 - 10 * t) * Ky; rows.append([name, dS, pk[-1] - pk[0]]); print(f'5. path {name}: dS/d eps = {dS:.5f}, p K at the end minus p K at the start = {pk[-1] - pk[0]:.5f}'); assert abs(dS - pk[-1] + pk[0]) < 1e-3
out['ends'] = rows

# 6. the real Earth and Moon. Measured: distance, recession 3.83 cm a year (laser), masses, moment of inertia, length of the day
ME, MM, a, da, IE, day, yr = 5.972e24, 7.342e22, 3.844e8, .0383, 8.034e37, 86400., 3.156e7; GG = 6.674e-11
Lo = ME * MM / (ME + MM) * np.sqrt(GG * (ME + MM) * a); gain = Lo * da / (2 * a); Ls = IE * 2 * np.pi / 86164; ddaylen = gain / Ls * day
ms = ddaylen * 100 * 1e3; print(f'6. orbit {Lo:.2e} J s, spin {Ls:.2e} J s, gain of the orbit {gain:.2e} J s a year, the day grows by {ms:.2f} ms a century')
dT = lambda year: -320 + 32.5 * ((year - 1825) / 100) ** 2   # fit of Stephenson, Morrison & Hohenkerk 2016, seconds
late = dT(-135); west = late / 86164 * 360; km = west * np.pi / 180 * 6371 * np.cos(np.radians(32.5)); print(f'   136 BC: clock of the Earth {late / 3600:.1f} hours late, {west:.0f} degrees of longitude, {km:.0f} km along the circle of Babylon'); assert 1.9 < ms < 2.3
n = 2000 * 365.25; print(f'   check: 2000 years with 1.8 ms a century: {.5 * 1.8e-3 * 20 * n / 3600:.1f} hours')
out['earth'] = dict(Lo=Lo, Ls=Ls, gain=gain, ms=ms, late=late, west=west, km=km)
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'noether.json', 'w'))
