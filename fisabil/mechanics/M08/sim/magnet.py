"""magnet.py OUT.json: every simulation of Lecture 8 (a charge in a magnetic field, canonical momentum). Needs numpy and scipy.
 1 circle   a charge in a uniform field. Program A: Lorentz force, Runge-Kutta. Program B: no force at all, only the Lagrangian m v^2/2 + e v.A; it looks for the path
            between two fixed ends at which the sum of L dt is stationary. Three different vector potentials of the same field.
 2 drift    the same charge with a constant force added; start from rest and start with a speed
 3 disk     a coil with a current, charged balls on a ring outside it. The magnetic field comes from Biot and Savart (sum over the turns of the coil), the electric field
            from Faraday's law (change of the flux through the ring); the vector potential is a separate sum over the same current, used only for the comparison
 4 wave     a wave on a grid (Schroedinger equation) passes two openings; a flux is shut in the wall between them, where the wave never comes
 5 loop     the sum of A along very different closed loops around a field that is shut in a small disk; the field is never zero inside, always zero on the loops
 6 earth    protons in the field of a dipole, Lorentz force only: tracks from far away, and the smallest momentum that reaches the ground from above at each latitude
Units in 1, 2: m = e = B = 1."""
import base64, json, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
OUT = sys.argv[1]; R = {}; r3 = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()

# ---------- 1: circle ----------
POT = {'flat': lambda x, y: (-y, 0 * x), 'up': lambda x, y: (0 * x, x), 'round': lambda x, y: (-y / 2, x / 2)}      # three potentials, B = 1 out of the page
e = -1.0                                                                                                            # an electron: negative charge
def lorentz(s0, T, n, F=(0, 0)):
    f = lambda t, s: [s[2], s[3], e * s[3] + F[0], -e * s[2] + F[1]]
    return solve_ivp(f, (0, T), s0, t_eval=np.linspace(0, T, n + 1), rtol=1e-11, atol=1e-12).y
def action(P, dt, A):                                                                                               # sum of L dt on straight pieces, L taken in the middle of each piece
    d = np.diff(P, axis=0); m = (P[1:] + P[:-1]) / 2; ax, ay = A(m[:, 0], m[:, 1]); return np.sum((d ** 2).sum(1) / (2 * dt) + e * (d[:, 0] * ax + d[:, 1] * ay))
def stationary(a, b, T, n, A):
    """the path from a to b in the time T at which the action is stationary: numerical derivatives of the sum, Newton's method for the zero of the gradient"""
    dt = T / n; P = np.linspace(a, b, n + 1); q = P[1:-1].ravel(); N = len(q); h = 1e-3
    piece = lambda p0, p1: action(np.array([p0, p1]), dt, A)
    def grad(q):
        P = np.vstack([a, q.reshape(-1, 2), b]); g = np.zeros((n - 1, 2))
        for i in range(1, n):
            for k in (0, 1):
                v = []
                for s in (h, -h): c = P[i].copy(); c[k] += s; v.append(piece(P[i - 1], c) + piece(c, P[i + 1]))
                g[i - 1, k] = (v[0] - v[1]) / (2 * h)
        return g.ravel()
    g0 = grad(q); H = lil_matrix((N, N))
    for j0 in range(6):                                                                                             # change every third point at once: each point touches only its neighbours
        d = np.zeros(N); J = [j for j in range(N) if (j // 2) % 3 == j0 // 2 and j % 2 == j0 % 2]; d[J] = 1; c = grad(q + d) - g0
        for j in J:
            for i in range(max(0, 2 * (j // 2) - 2), min(N, 2 * (j // 2) + 4)): H[i, j] = c[i]
    for _ in range(3): q = q - spsolve(H.tocsr(), grad(q))
    return np.vstack([a, q.reshape(-1, 2), b])
S = lorentz([1.0, 1.4, 0, 1.0], 4 * np.pi, 400); x, y, u, v = S; out = {'x': r3(x), 'y': r3(y)}
for k, A in POT.items():
    ax, ay = A(x, y); out['p_' + k] = r3([u + e * ax, v + e * ay])
out['mv'] = r3([u, v]); R['circle'] = out
T = 4.6; n = 120; S = lorentz([1.0, 1.4, 0, 1.0], T, n); dev = []
for k, A in POT.items(): P = stationary(S[:2, 0], S[:2, -1], T, n, A); dev.append(np.abs(P.T - S[:2]).max()); R['circle']['path_' + k] = r3(P)
print('1 circle: p_x with flat arrows from %.6f to %.6f; p_y with upright arrows from %.6f to %.6f' % (min(out['p_flat'][0]), max(out['p_flat'][0]), min(out['p_up'][1]), max(out['p_up'][1])))
print('  centre of the circle y = %.4f, p_x / (-e B) = %.4f' % ((y.max() + y.min()) / 2, out['p_flat'][0][0] / -e)); print('  stationary action against Lorentz force, largest distance:', ['%.1e' % d for d in dev], '(radius 1)')
# the change of the action between two potentials is the same for very different paths
rg = np.random.default_rng(3); tt = np.linspace(0, 1, 201)[:, None]; D = []
for _ in range(5):
    P = S[:2, 0] * (1 - tt) + S[:2, -1] * tt + sum(rg.normal(size=2) * .5 * np.sin(np.pi * (j + 1) * tt) for j in range(3)); D.append([action(P, T / 200, POT[k]) for k in POT])
D = np.array(D); print('  five wild paths: S(up) - S(flat) =', r3(D[:, 1] - D[:, 0], 6), ' while S itself =', r3(D[:, 0], 2))

# ---------- 2: drift ----------
F = .35; a = lorentz([0, 0, 0, 0], 60, 1200, (0, F)); b = lorentz([0, 0, .9, 0], 60, 1200, (0, F)); R['drift'] = {'rest': r3(a[:2]), 'go': r3(b[:2]), 'F': F}
k = lambda q: np.polyfit(np.linspace(0, 60, 1201), q, 1)[0]; print('2 drift: mean sideways speed', '%.4f %.4f' % (k(a[0]), k(b[0])), ' F / (e B) = %.4f' % (F / e), ' highest place from rest %.3f' % a[1].max())
fi = np.linspace(0, 2 * np.pi, 400); rr = a[1].max() / 2; X = np.sign(k(a[0])) * rr * (fi - np.sin(fi)); Y = rr * (1 - np.cos(fi)); dmin = max(np.min(np.hypot(a[0] - p, a[1] - q)) for p, q in zip(X, Y)); print('  largest distance from a cycloid: %.3f (wheel radius %.3f)' % (dmin, rr))

# ---------- 3: coil and disk ----------
mu = 4e-7 * np.pi; a0, LC, NT, I0 = .05, 4.0, 4000, 5.0; zz = (np.arange(NT) + .5) / NT * LC - LC / 2; ph = (np.arange(720) + .5) / 720 * 2 * np.pi
def Bz(r):                                                                                                          # field along the axis at distance r in the middle plane: Biot and Savart
    dx = r - a0 * np.cos(ph); dy = -a0 * np.sin(ph); q = (dx ** 2 + dy ** 2)[:, None] + zz[None] ** 2; cr = (-a0 * np.sin(ph)) * dy - (a0 * np.cos(ph)) * dx
    return mu * I0 / (4 * np.pi) * np.sum(cr[:, None] / q ** 1.5) * 2 * np.pi / 720
def Aphi(r):                                                                                                        # the vector potential along the ring: its own sum over the same current
    q = (r - a0 * np.cos(ph)) ** 2 + (a0 * np.sin(ph)) ** 2; return mu * I0 / (4 * np.pi) * np.sum(a0 * np.cos(ph)[:, None] / np.sqrt(q[:, None] + zz[None] ** 2)) * 2 * np.pi / 720
def flux(r):
    g, w = np.polynomial.legendre.leggauss(40); f = 0
    for lo, hi in ((0, a0), (a0, r)) if r > a0 else ((0, r),): s = (g + 1) / 2 * (hi - lo) + lo; f += sum(wi * Bz(si) * 2 * np.pi * si for wi, si in zip(w, s)) * (hi - lo) / 2
    return f
rs = [.06, .08, .1, .125, .15, .2, .25]; FX = [flux(r) for r in rs]; AA = [Aphi(r) for r in rs]; QQ = 1e-6
def kick(r, fl, tau):                                                                                               # switch the current off in the time tau; E from Faraday's law on the ring, added up in time
    n = 2000; t = np.linspace(0, 1.5 * tau, n + 1); I = np.where(t < tau, .5 * (1 + np.cos(np.pi * np.clip(t / tau, 0, 1))), 0); E = -np.gradient(I * fl, t) / (2 * np.pi * r); return t, np.concatenate([[0], np.cumsum((E[1:] + E[:-1]) / 2 * np.diff(t))]) * QQ
K1 = kick(rs[2], FX[2], .01); K2 = kick(rs[2], FX[2], .08); R['disk'] = {'r': rs, 'A': (np.array(AA) * 1e6).round(4).tolist(), 'B': (np.array([Bz(r) for r in rs]) * 1e3).round(5).tolist(), 'Bin': round(Bz(0) * 1e3, 4), 'kick': (np.array([kick(r, f, .01)[1][-1] for r, f in zip(rs, FX)]) / QQ * 1e6).round(4).tolist(),
    'fast': [(K1[0][::20] * 1e3).round(3).tolist(), (K1[1][::20] / QQ * 1e6).round(3).tolist()], 'slow': [(K2[0][::20] * 1e3).round(3).tolist(), (K2[1][::20] / QQ * 1e6).round(3).tolist()], 'units': 'momentum per charge in 1e-6 kg m/(s C), time in ms, B in mT'}
print('3 disk: field in the coil %.2f mT, outside at 10 cm %.4f mT; kick per charge / A:' % (Bz(0) * 1e3, Bz(.1) * 1e3), r3(np.array(R['disk']['kick']) / np.array(R['disk']['A']), 4), ' slow / fast %.5f' % (K2[1][-1] / K1[1][-1]))

# ---------- 4: wave ----------
NX, NY = 520, 400; WX, DS, WS, LAM = 190, 44, 14, 11.0; kk = 2 * np.pi / LAM; X, Y = np.meshgrid(np.arange(NX), np.arange(NY), indexing='ij'); yc = NY / 2 - .5
def wave(flux, frames=0):
    """i dpsi/dt = -(1/2) Laplace psi. The flux sits on one point inside the wall. Each step from cell to cell turns the phase by the angle seen from that point, times the flux (in units h/e): this is e A dl / hbar."""
    psi = np.exp(-((X - 85) / 30) ** 2 / 2 - ((Y - yc) / 62) ** 2 / 2 + 1j * kk * X); psi = (psi * np.exp(1j * flux * np.arctan2(yc - Y, WX - X))).astype(np.complex64); wall = (np.abs(X - WX) <= 9) & ~((np.abs(np.abs(Y - yc) - DS / 2) < WS / 2)); ang = np.arctan2(Y - yc, X - WX); w = lambda d: (d + np.pi) % (2 * np.pi) - np.pi      # the start carries the phase of A, so that m v is the same for every flux
    ux = np.exp(1j * flux * w(np.diff(ang, axis=0))).astype(np.complex64); uy = np.exp(1j * flux * w(np.diff(ang, axis=1))).astype(np.complex64); ok = (~wall).astype(np.float32); edge = np.minimum.reduce([X, NX - 1 - X, Y, NY - 1 - Y]); ab = (np.exp(-.02 * np.clip(24 - edge, 0, None) ** 2 / 24)).astype(np.float32); psi *= ok
    def H(p):
        h = 2 * p; h[1:] -= .5 * ux * p[:-1]; h[:-1] -= .5 * np.conj(ux) * p[1:]; h[:, 1:] -= .5 * uy * p[:, :-1]; h[:, :-1] -= .5 * np.conj(uy) * p[:, 1:]; return h * ok
    dt = .22; old = psi; psi = psi - 1j * dt * H(psi) - dt * dt / 2 * H(H(psi)); scr = np.zeros(NY); G = []; xs = 470; top = 3900; touch = 0.
    for n in range(top):
        new = old - 2j * dt * H(psi); old, psi = psi * ab, new * ab; d = psi[xs + 1] - psi[xs - 1]; scr += np.imag(np.conj(psi[xs]) * d) / 2 * dt
        touch = max(touch, float(np.abs(psi[WX - 4:WX + 5, int(yc) - 5:int(yc) + 7]).max()))
        if frames and n % (top // frames) == 0: G.append(np.abs(psi[::4, ::4]).T ** 2)
    return scr, G, touch
SC = {}; FR = {}
for f in (0, .5, 1): SC[f], G, touch = wave(f, 56 if f < 1 else 0); FR[f] = G; print('4 wave: flux %.1f h/e, middle of the screen / largest = %.3f, wave at the place of the flux %.1e' % (f, SC[f][NY // 2 - 1:NY // 2 + 1].mean() / SC[f].max(), touch))
mx = max(s.max() for s in SC.values()); far = [i for i in range(len(FR[0]))]; enc = lambda G: [base64.b64encode((255 * np.clip(np.sqrt(g / max(np.percentile(G[0], 99.9) * .5, 1e-9)), 0, 1)).astype(np.uint8).tobytes()).decode() for g in G]
R['wave'] = {'w': NX // 4, 'h': NY // 4, 'f0': enc(FR[0]), 'f5': enc(FR[.5]), 's0': r3(SC[0] / mx), 's5': r3(SC[.5] / mx), 's1': r3(SC[1] / mx), 'wall': WX, 'd': DS, 'ws': WS, 'screen': 470, 'ny': NY, 'nx': NX}
print('  difference of the pictures with 0 and 1: %.1e, with 0 and 1/2: %.2f' % (np.abs(SC[0] - SC[1]).max() / mx, np.abs(SC[0] - SC[.5]).max() / mx))

# ---------- 5: loops ----------
def A_disk(x, y, n=24):                                                                                             # A of a field B = 1 in a disk of radius .3: sum over many thin columns of field, each one seen from its own place
    r = (np.arange(n) + .5) / n * .3; f = (np.arange(4 * n) + .5) / (4 * n) * 2 * np.pi; rr, ff = np.meshgrid(r, f); px, py, w = rr * np.cos(ff), rr * np.sin(ff), rr * (.3 / n) * (2 * np.pi / (4 * n)); dx, dy = x[:, None] - px.ravel(), y[:, None] - py.ravel(); q = dx ** 2 + dy ** 2; return (-dy / q * w.ravel()).sum(1) / (2 * np.pi), (dx / q * w.ravel()).sum(1) / (2 * np.pi)
g = np.linspace(0, 2 * np.pi, 3001); loops = {'circle': (np.cos(g), np.sin(g)), 'bean': ((1.4 + .6 * np.cos(3 * g)) * np.cos(g) + .3, (1.0 + .3 * np.sin(2 * g)) * np.sin(g)), 'outside': (2 + .9 * np.cos(g), np.sin(g))}; val = {}
for k, (lx, ly) in loops.items(): mx_, my_ = (lx[1:] + lx[:-1]) / 2, (ly[1:] + ly[:-1]) / 2; ax, ay = A_disk(mx_, my_); val[k] = float(np.sum(ax * np.diff(lx) + ay * np.diff(ly)) / (np.pi * .09))
R['loop'] = val; print('5 loop: sum of A dl / flux =', {k: round(v, 5) for k, v in val.items()})

# ---------- 6: the Earth ----------
RE, B0, c = 6.371e6, 2.98e-5, 2.998e8; G0 = c * B0 * RE / 1e9                                                        # field on the magnetic equator (T); rigidity p c / e in GV, lengths in radii of the Earth
def bdip(p): r2 = p @ p; return (np.array([0, 0, r2]) - 3 * p * p[2]) / r2 ** 2.5                                    # dipole with its moment towards the south: on the equator the field points to the north, as on the Earth
def track(p, d, Rig, smax, back=False):
    s = -1 if back else 1; f = lambda t, q: np.concatenate([q[3:], s * G0 / Rig * np.cross(q[3:], bdip(q[:3]))]); hit = lambda t, q: np.linalg.norm(q[:3]) - 1.0; hit.terminal = True; hit.direction = -1; out = lambda t, q: np.linalg.norm(q[:3]) - 30; out.terminal = True; out.direction = 1
    return solve_ivp(f, (0, smax), np.concatenate([p, d]), events=(hit, out), rtol=1e-8, atol=1e-10, max_step=.5)
assert bdip(np.array([1., 0, 0]))[2] > 0
TR = []
for Rig in (4, 60):                                                                                                  # protons that come together from the direction of +x, near the plane of the equator and above it
    L = []
    for z0 in (0, 2.2):
        for y0 in np.linspace(-6, 6, 13) if Rig < 50 else np.linspace(-2.4, 2.4, 9):
            q = track(np.array([14., y0, z0]), np.array([-1., 0, 0]), Rig, 60); s = np.linspace(0, q.t[-1], 161); P = np.array([np.interp(s, q.t, q.y[i]) for i in range(3)]).T; rmin = np.linalg.norm(q.y[:3], axis=0).min(); keep = np.linalg.norm(P, axis=1) < 16; L.append({'hit': bool(len(q.t_events[0])), 'rmin': round(float(rmin), 2), 'p': r3(P[keep], 2)})
    TR.append({'rig': Rig, 'L': L}); print('6 earth: momentum %g GV: %d of %d reach the ground, closest %.2f radii' % (Rig, sum(l['hit'] for l in L), len(L), min(l['rmin'] for l in L)))
def back(lat, Rig, steps=40000):
    """protons sent back in time from the ground straight up, all together (Runge-Kutta 4, the step is a small part of the local circle): True for the ones that come from far away"""
    a = np.radians(lat); p = np.array([np.cos(a), 0 * a, np.sin(a)]); q = np.vstack([p, p]); far = np.zeros(len(Rig), bool); idx = np.arange(len(Rig)); k = -G0 / Rig
    def f(q, k): x, v = q[:3], q[3:]; r2 = (x ** 2).sum(0); w = k / r2 ** 2.5; bx, by, bz = -3 * x[0] * x[2] * w, -3 * x[1] * x[2] * w, (r2 - 3 * x[2] ** 2) * w; return np.array([v[0], v[1], v[2], v[1] * bz - v[2] * by, v[2] * bx - v[0] * bz, v[0] * by - v[1] * bx])
    for n in range(steps):
        r = np.sqrt((q[:3] ** 2).sum(0)); h = np.minimum(.18 * r ** 3 / np.abs(k), .15 * r); k1 = f(q, k); k2 = f(q + h / 2 * k1, k); k3 = f(q + h / 2 * k2, k); k4 = f(q + h * k3, k); q = q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        r = np.sqrt((q[:3] ** 2).sum(0)); far[idx[r > 30]] = True; go = (r > 1) & (r < 30); q, k, idx = q[:, go], k[go], idx[go]
        if not len(idx): break
    return far
lats = np.arange(0, 70, 3); rigs = np.geomspace(.2, 30, 48); LA, RG = np.meshgrid(lats, rigs, indexing='ij'); OPEN = back(LA.ravel().astype(float), RG.ravel()).reshape(LA.shape); lats = lats.tolist()
lim = lambda la: G0 / 4 * np.cos(np.radians(la)) ** 4; below = sum(int(OPEN[i, j]) for i, la in enumerate(lats) for j, g_ in enumerate(rigs) if g_ < lim(la)); tot_b = sum(int(g_ < lim(la)) for la in lats for g_ in rigs)
R['earth'] = {'tracks': TR, 'lat': lats, 'rig': r3(rigs, 3), 'open': [''.join('1' if v else '0' for v in row) for row in OPEN], 'G0': G0}
print('  from above: %d latitudes x %d momenta; arrived below the limit of the conserved momentum: %d of %d, above it: %d of %d' % (len(lats), len(rigs), below, tot_b, OPEN.sum() - below, OPEN.size - tot_b)); print('  smallest momentum that arrives / limit:', [round(float(rigs[row][0] / lim(la)), 2) for la, row in zip(lats, OPEN)], ' (step of the grid %.2f)' % (rigs[1] / rigs[0]))
def pphi(Q): r = np.linalg.norm(Q[:3], axis=0); rho2 = Q[0] ** 2 + Q[1] ** 2; return (Q[0] * Q[4] - Q[1] * Q[3]), rho2 / r ** 3
q = track(np.array([14., 2., 0]), np.array([-1., 0, 0]), 4, 60); l_, a_ = pphi(q.y); best = np.polyfit(a_, l_, 1)[0]; tot = l_ - best * a_; print('  first part changes by %.3f, the sum by %.1e; factor of the second part %.3f, e B0 R/p = %.3f' % (np.ptp(l_), np.ptp(tot), -best, G0 / 4)); R['earth']['pphi'] = {'t': r3(q.t[::max(1, len(q.t) // 200)], 3), 'one': r3(l_[::max(1, len(q.t) // 200)]), 'two': r3((-best * a_)[::max(1, len(q.t) // 200)]), 'r': r3(np.linalg.norm(q.y[:3], axis=0)[::max(1, len(q.t) // 200)], 3)}
json.dump(R, open(OUT, 'w'), separators=(',', ':')); print('saved', OUT, round(len(json.dumps(R)) / 1e6, 2), 'MB')
