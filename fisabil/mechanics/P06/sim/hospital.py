"""hospital.py OUT.json : tests of the ten answers of problem session 6 (a day in a hospital). No test uses the formula that it tests:
bodies, ions and plates move by Newton's law step by step; blood, gel and tissue are cut into slices that push each other; nobody tells the programs a threshold, an angle, a speed or a share.
The comparison with the answers of the session comes at the end of every test (`near(...)` stops the program if they disagree)."""
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded
J = {}; T0 = time.time(); PI = np.pi; g = 9.81; e_, u_ = 1.602e-19, 1.6605e-27
def say(n, *a): print(f'{n:2d} [{time.time() - T0:4.1f} s]', *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * max(abs(b), 1e-300), (a, b)
R_ = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
def rk4(f, y, dt, n, every=0):                                                                   # many copies at once: y = (place, speed), one column per copy
    out = [y.copy()]; t = 0.
    for i in range(n):
        a = f(t, y); b = f(t + dt / 2, y + dt / 2 * a); c = f(t + dt / 2, y + dt / 2 * b); d = f(t + dt, y + dt * c); y = y + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        if every and (i + 1) % every == 0: out.append(y.copy())
    return np.array(out) if every else y

# ---- 1. a bag of fluid on a cord of 25 cm in an ambulance. The hook goes up and down by a. Left alone the bag loses a tenth of its swing in every swing
l = .25; w0 = np.sqrt(g / l); f0 = w0 / 2 / PI; ga = 2 * .1 * f0; A_ = np.linspace(0, .012, 49)
bag = lambda a, w: lambda t, y: np.array([y[1], -ga * y[1] - (g - a * w * w * np.cos(w * t)) / l * np.sin(y[0])])
def swing(a, w, T=240, n=60): dt = 2 * PI / np.max(w) / n; N = int(T / dt); s = rk4(bag(a, w), np.array([np.full(np.broadcast(a, w).shape, np.radians(3)), np.zeros(np.broadcast(a, w).shape)]), dt, N, 5); return np.arange(len(s)) * 5 * dt, np.degrees(s[:, 0])
t, th = swing(A_, 2 * w0); top = np.abs(th[-len(t) // 12:]).max(0); mid = np.abs(th[len(t) // 12:len(t) // 6]).max(0); ac = A_[np.argmax(top > mid)]; rule = .1 * l / 2 / PI
fr = np.linspace(.5, 3., 101) * f0; t2, th2 = swing(np.full(101, .008), 2 * PI * fr); top2 = np.abs(th2[-len(t2) // 10:]).max(0)
t3, th3 = swing(np.array([.008, .002]), 2 * w0 * np.ones(2), 40); k = max(1, len(t3) // 900)
J['bag'] = {'f0': f0, 'a_mm': R_(A_ * 1e3, 2), 'top': R_(top, 2), 'ac_mm': ac * 1e3, 'rule_mm': rule * 1e3, 'fr': R_(fr, 3), 'top_f': R_(top2, 2), 't': R_(t3[::k], 3), 'big': R_(th3[::k, 0], 2), 'small': R_(th3[::k, 1], 3)}
assert ac - 1.5 * A_[1] < rule < ac + .5 * A_[1], (ac, rule, top); say(1, 'tone %.2f /s; the swing starts above a = %.1f to %.1f mm (rule %.1f); largest at a hook rhythm of %.2f f0' % (f0, (ac - A_[1]) * 1e3, ac * 1e3, rule * 1e3, fr[np.argmax(top2)] / f0))

# ---- 2. a small pendulum of 10 cm hangs from a plaster saw: the point that carries it goes right and left 200 times a second
l = .1; w = 2 * PI * 200; v = np.array([.6, 1., 1.2, 1.35, 1.5, 1.7, 2., 2.4, 3., 4.]); a = v / w
saw = lambda t, y: np.array([y[1], -2 * 1.5 * y[1] - g / l * np.sin(y[0]) + a * w * w * np.cos(w * t) / l * np.cos(y[0])])
y = rk4(saw, np.array([np.full(10, .15), np.zeros(10)]), 1 / 200 / 40, 40 * 200 * 9); s = rk4(saw, y, 1 / 200 / 40, 40 * 40, 1); m = np.degrees(s[:, 0].mean(0)); cs = np.clip(2 * g * l / v ** 2, 0, 1); ru = np.degrees(np.arccos(cs))
one = solve_ivp(lambda t, y: [y[1], -2 * 1.5 * y[1] - g / l * np.sin(y[0]) + 2 * w * np.cos(w * t) / l * np.cos(y[0])], (0, 4), [.05, 0], max_step=1 / 200 / 12, t_eval=np.linspace(0, 4, 801), rtol=1e-7, atol=1e-9)
J['saw'] = {'v': R_(v, 2), 'deg': R_(m, 2), 'rule': R_(ru, 2), 't': R_(one.t, 4), 'th': R_(np.degrees(one.y[0]), 2), 'a_mm': 2 / w * 1e3}
for i in range(10): assert abs(m[i] - ru[i]) < (2. if v[i] > 1.45 else 3.), (v[i], m[i], ru[i])
say(2, 'saw at 2 m/s (travel %.1f mm): the pendulum waits at %.1f degrees (rule %.1f)' % (2 / w * 1e3, m[6], ru[6]))

# ---- 3. a drop of blood: ions between four rods, the voltage V cos(Omega t) rises slowly. An ion that reaches a rod is out, and the counter behind the slit clicks
r0, Om = 5e-3, 2 * PI * 1e6; rng = np.random.default_rng(6); ms = np.repeat([166., 182.], 250); kT = 1.38e-23 * 300; n = len(ms); dt = 1 / 1e6 / 24; V0, V1, Tr = 650., 950., 6e-3; N = int(Tr / dt)
x = rng.normal(0, 2e-4, (2, n)); vx = rng.normal(0, 1, (2, n)) * np.sqrt(kT / (ms * u_)); sgn = np.array([[1.], [-1.]]); out = np.full(n, np.nan); K = e_ / (ms * u_ * r0 ** 2); path = []
for i in range(N):                                                                                # leap-frog; rods at x and y
    V = V0 + (V1 - V0) * i / N; vx -= dt * sgn * K * V * np.cos(Om * i * dt) * x; x += dt * vx; lost = (np.abs(x) > r0).any(0) & np.isnan(out)
    if lost.any(): out[lost] = V; x[:, lost] = 0; vx[:, lost] = 0
Vl, Vh = np.median(out[:250]), np.median(out[250:]); bins = np.linspace(V0, V1, 121); c1, c2 = np.histogram(out[:250], bins)[0], np.histogram(out[250:], bins)[0]
q_ = lambda V, m: 2 * e_ * V / (m * u_ * r0 ** 2 * Om ** 2)
def orbit(m, V, T): s = solve_ivp(lambda t, y: [y[1], -e_ * V * np.cos(Om * t) / (m * u_ * r0 ** 2) * y[0]], (0, T), [1e-3, 0], max_step=1 / 1e6 / 20, t_eval=np.linspace(0, T, 601), rtol=1e-7, atol=1e-12); return s.t, s.y[0]
ot, o1 = orbit(166, 810., 24e-6); _, o2 = orbit(182, 810., 24e-6)
J['ions'] = {'bins': R_(bins, 1), 'phe': c1.tolist(), 'tyr': c2.tolist(), 'V': [float(Vl), float(Vh)], 'q': [q_(Vl, 166), q_(Vh, 182)], 't_us': R_(ot * 1e6, 2), 'x166': R_(np.clip(o1 * 1e3, -6, 6), 3), 'x182': R_(o2 * 1e3, 3)}
near(Vh / Vl, 182 / 166, 1e-2); near(q_(Vl, 166), .908, 2e-2); say(3, 'the light one leaves at %.0f V, the heavy one at %.0f V: ratio %.3f (masses %.3f); q = %.3f' % (Vl, Vh, Vh / Vl, 182 / 166, q_(Vl, 166)))

# ---- 4. a beam of protons between lenses that collect and lenses that spread, 2 m apart. Rays are followed lens by lens
L = 2.; s_ = np.r_[np.linspace(.05, .99, 48), 1.005, 1.01, 1.02, 1.05]; f = L / 2 / s_
def rays(f, cells=400):
    x = np.tile(np.array([[1.], [0.]]), (1, len(f))); z = np.tile(np.array([[0.], [1.]]), (1, len(f))); big = np.zeros(len(f)); tr = None                 # two rays: one starts aside, one starts with a slope
    xs = []
    for i in range(cells):
        for y in (x, z): y[1] -= y[0] / f; y[0] += L * y[1]; y[1] += y[0] / f; y[0] += L * y[1]
        xs.append(np.array([x[0].copy(), z[0].copy()]));
        if i == 0: tr = (x[0] + z[1]) / 2
    return np.array(xs), tr
xs, _ = rays(f); big = np.abs(xs[:, 0]).max(0); ok = s_ < 1
def phase(y): y = y - y.mean(); n = len(y); w = np.hanning(n); F = np.abs(np.fft.rfft(y * w, 64 * n)); return 2 * PI * np.argmax(F) / (64 * n)
mu = np.array([phase(xs[:, 0, i]) for i in range(48)])
# the width of a whole beam: the largest distance that any ray of the family x^2/b + b x'^2 reaches, for the b that the line itself repeats
def width(s, n=4000):
    f = L / 2 / s; A = np.array([[1, 0], [-1 / (2 * f), 1]]); D = np.array([[1, L], [0, 1]]); B = np.array([[1, 0], [1 / f, 1]]); M = A @ D @ B @ D @ A; best = None
    y = np.array([1., 0.]); P = []
    for _ in range(n): P.append(y); y = M @ y
    P = np.array(P); return np.sqrt(np.mean(P[:, 0] ** 2) / np.mean(P[:, 1] ** 2))                # mean distance over mean slope of the same ray: proportional to the square of the width
sw = np.linspace(.2, .97, 155); wd = np.array([width(s) for s in sw]); j = np.argmin(wd); pf = np.polyfit(sw[j - 9:j + 10], wd[j - 9:j + 10], 4); rr = np.roots(np.polyder(pf)); best = float(rr[np.argmin(abs(rr - sw[j]))].real)
J['beam'] = {'s': R_(s_[:48], 3), 'mu': R_(np.degrees(mu), 2), 'sw': R_(sw, 3), 'width': R_(wd / L, 3), 'best': best, 'ray_ok': R_(xs[:24, 0, 30], 3), 's_ok': float(s_[30]), 'out': [float(big[47]), float(np.log10(big[49]))]}
for i in range(48): assert abs(np.sin(mu[i] / 2) - s_[i]) < 6e-3
assert big[47] < 100 and big[49] > 1e6; near(best, (5 ** .5 - 1) / 2, 1e-2); say(4, 'phase per pair follows sin(mu/2) = L/2f; held until L/2f = 1 (0.99: %.1f, 1.01: 1e%.0f); narrowest beam at L/2f = %.3f' % (big[47], np.log10(big[49]), best))

# ---- a line of thin slices. Each slice has a mass, each joint a stiffness; slices are pushed by their two neighbours only (leap-frog in time)
def line(mass, stiff, dt, steps, drive=None, hand=None, watch=(), u=None, v=None, snaps=(), air=(0., 0.)):
    n = len(mass); u = np.zeros(n) if u is None else u.copy(); v = np.zeros(n) if v is None else v.copy(); W = np.zeros((steps, len(watch))); S = []; im = dt / mass
    for i in range(steps):
        F = stiff * (u[1:] - u[:-1]); a = np.zeros(n); a[:-1] += F; a[1:] -= F
        if drive is not None: a[0] += drive[i]
        a[0] -= air[0] * v[0]; a[-1] -= air[1] * v[-1]                                             # the two ends may open into the same material without end
        v += im * a; u += dt * v
        if hand is not None: u[0] = hand[i]; v[0] = 0
        if len(watch): W[i] = u[list(watch)]
        if i in snaps: S.append(u.copy())
    return W, np.array(S), u, v

# ---- 5. the pulse in the aorta: slices of blood that keep their volume, inside rings of an elastic wall. Blood leaves a slice, the ring shrinks, its pressure falls
rho, Ra, hw = 1060., .0115, .0017
def artery(E, Lz=2., nz=600, T=.28):
    dz = Lz / nz; A0 = PI * Ra ** 2; A = np.full(nz, A0); q = np.zeros(nz + 1); dt = 2e-5; t = np.arange(int(T / dt)) * dt; w = []; i1, i2 = int(.1 / dz), int(.6 / dz)
    for tt in t:
        p = E * hw / Ra * (np.sqrt(A / A0) - 1) / Ra * Ra                                          # hoop of thickness h and radius R: pressure times radius equals tension, tension = E h (change of the radius over the radius)
        q[1:-1] -= dt * A0 / rho * (p[1:] - p[:-1]) / dz; q[0] = 2e-5 * np.sin(PI * tt / .1) ** 2 if tt < .1 else 0.; A += dt * (q[:-1] - q[1:]) / dz; w.append((p[i1], p[i2]))
    w = np.array(w); pk = [t[np.argmax(w[:, j] > .5 * w[:int(.2 / dt), j].max())] for j in (0, 1)]; return t, w, .5 / (pk[1] - pk[0])
Ey = 6.2 ** 2 * 2 * rho * Ra / hw; ty, wy, cy = artery(Ey); to, wo, co = artery(3.09 * Ey)
J['pulse'] = {'E_MPa': [Ey / 1e6, 3.09 * Ey / 1e6], 'c': [float(cy), float(co)], 't': R_(ty[::50], 4), 'y': R_(wy[::50] / wy.max(), 3), 'o': R_(wo[::50] / wo.max(), 3)}
near(co / cy, 3.09 ** .5, 2e-2); near(cy, 6.2, 2e-2); say(5, 'aorta with E = %.2f and %.2f MPa: pulse at %.1f and %.1f m/s' % (Ey / 1e6, 3.09 * Ey / 1e6, cy, co))

# ---- 6. ultrasound: two thin sheets 0.3 mm apart; one short knock of 2, 4 and 10 million shakes a second; the same crystal listens
c = 1540.; rho = 1000.
def echo(f, d=3e-4, x0=8e-3):
    dx = min(c / f / 24, d / 24); n = int((x0 + 4e-3) / dx); m = np.full(n, rho * dx); i1 = int(x0 / dx); i2 = i1 + int(round(d / dx)); th_ = int(round(2e-5 / dx)); m[i1:i1 + th_] *= 1.3; m[i2:i2 + th_] *= 1.3
    k = np.full(n - 1, rho * c * c / dx); dt = .9 * dx / c; st = int((2 * x0 / c + 3.2e-6) / dt); t = np.arange(st) * dt; T = 3 / f; p = np.where(t < T, np.sin(2 * PI * f * t) * np.sin(PI * t / T) ** 2, 0)
    W, *_ = line(m, k, dt, st, drive=p, watch=(0,), air=(rho * c, rho * c)); s = np.gradient(W[:, 0], dt); s[t < 2 * x0 / c * .7] = 0; H = np.fft.fft(s); H[len(H) // 2:] = 0; en = 2 * np.abs(np.fft.ifft(H)); k_ = t > 2 * x0 / c - 1.5e-6; return t[k_] * c / 2, s[k_] / en[k_].max(), en[k_] / en[k_].max()
J['echo'] = {}
for f in (2e6, 4e6, 10e6):
    z, s, en = echo(f); pk = [i for i in range(1, len(en) - 1) if en[i] > en[i - 1] and en[i] >= en[i + 1] and en[i] > .5]; dip = en[pk[0]:pk[-1] + 1].min() if len(pk) > 1 else 1.; sp = (z[pk[-1]] - z[pk[0]]) * 1e3 if len(pk) > 1 else 0; q = max(1, len(z) // 500)
    J['echo'][str(int(f / 1e6))] = {'z_mm': R_(z[::q] * 1e3, 3), 's': R_(s[::q], 3), 'env': R_(en[::q], 3), 'peaks': len(pk), 'gap_mm': float(sp), 'dip': float(dip), 'lam_mm': c / f * 1e3}; say(6, '%2d MHz (wavelength %.2f mm): %d sheets seen, %.2f mm apart' % (f / 1e6, c / f * 1e3, len(pk), sp))
assert J['echo']['2']['peaks'] == 1 and J['echo']['10']['peaks'] == 2; near(J['echo']["10"]["gap_mm"], .3, .06)

# ---- 7. the gel: a light row of slices is joined to a heavy one. A packet comes, a share of its energy turns back
def joint(Z2, n=900, snaps=()):
    m = np.ones(2 * n); k = np.ones(2 * n - 1); m[n:] = Z2; k[n:] = Z2; k[n - 1] = 2 * Z2 / (1 + Z2); i = np.arange(2 * n); w_ = 60.; ph = .12; u = np.exp(-((i - 450) / w_) ** 2) * np.cos(ph * (i - 450)); u[n:] = 0; w = 2 * np.sin(ph / 2); dt = .4; x = i - 450 - dt / 2 * 0; v = np.exp(-((i - 450) / w_) ** 2) * (w * np.sin(ph * (i - 450)) + 2 * (i - 450) / w_ ** 2 * np.cos(ph * (i - 450))); v[n:] = 0
    _, S, u, v = line(m, k, dt, int(900 / dt), u=u, v=v, snaps=snaps); E = .5 * m * v * v; e2 = .5 * k * np.diff(u) ** 2; l_ = E[:n].sum() + e2[:n - 1].sum(); r_ = E[n:].sum() + e2[n:].sum(); return l_ / (l_ + r_), S, u[:n][np.argmax(np.abs(u[:n]))]
Zs = np.array([1 / 400, .05, .2, .5, 1., 2., 5., 20., 400.]); Rm = [joint(z)[0] for z in Zs]; Rr = ((Zs - 1) / (Zs + 1)) ** 2; sn = [0, 600, 1100, 1700]; S5 = joint(5., snaps=sn)[1]; S0 = joint(1 / 400, snaps=sn)[1]
J['gel'] = {'Z': R_(Zs, 4), 'R': R_(Rm, 4), 'rule': R_(Rr, 4), 'five': R_(S5[:, 100:1500:3], 3), 'air': R_(S0[:, 100:1500:3], 3)}
for a, b in zip(Rm, Rr): assert abs(a - b) < 6e-3, (a, b)
Za, Zt = 1.2 * 343, 1060 * 1540.; say(7, 'shares that turn back', R_(Rm, 3), 'rule', R_(Rr, 3), '; tissue to air: %.4f passes' % (1 - ((Zt - Za) / (Zt + Za)) ** 2))

# ---- 8. the coat of the crystal: crystal (30), then a layer, then the body (1.6). A short knock holds many tones at once; what comes back is compared with what went
def coat(Zl, n=1200, q=40, N=9000, dt=.5):
    Z = np.r_[np.full(n, 30.), np.full(q, Zl), np.full(600, 1.6)]; k = 2 * Z[1:] * Z[:-1] / (Z[1:] + Z[:-1]); t = np.arange(N) * dt; p = np.exp(-((t - 60) / 14) ** 2) * (t - 60) / 14
    W, *_ = line(Z, k, dt, N, drive=p, watch=(0,), air=(30., 1.6)); v = np.gradient(W[:, 0], dt); i = int(1200 / dt); a, b = v.copy(), v.copy(); a[i:] = 0; b[:i] = 0; A, B = np.fft.rfft(a), np.fft.rfft(b); f = np.fft.rfftfreq(N, dt); ok = (f > .2 / 4 / q) & (f < 2.05 / 4 / q * 1.0); return f[ok] * 4 * q, (np.abs(B[ok]) / np.abs(A[ok])) ** 2
Zl = (30 * 1.6) ** .5; x8, r8 = coat(Zl); _, rb = coat(1.6); _, r3 = coat(3.); z_ = lambda Zl, x: abs((lambda Zi: (Zi - 30) / (Zi + 30))(Zl * (1.6 + 1j * Zl * np.tan(PI * x / 2)) / (Zl + 1j * 1.6 * np.tan(PI * x / 2)))) ** 2
i1 = np.argmin(abs(x8 - 1)); J['coat'] = {'x': R_(x8, 3), 'R': R_(r8, 4), 'bare': R_(rb, 4), 'wrong': R_(r3, 4), 'Zl': Zl, 'rule': R_([z_(Zl, x) for x in x8], 4)}; assert r8[i1] < 4e-3 and max(abs(a - z_(Zl, x)) for a, x in zip(r8, x8)) < .03; near(np.median(rb), (28.4 / 31.6) ** 2, 1e-2); say(8, 'bare crystal: %.2f turns back; with a quarter-wave layer of %.1f: %.4f' % (np.median(rb), Zl, r8[i1]))

# ---- 9. a quiet wall: plates with rubber between them. The first plate is shaken, and we look at the others (omega0 = 1, ceiling = 2)
def wall(r, n=60, show=7):
    w = 2 * r; dt = .03; N = int(420 / dt); t = np.arange(N) * dt; h = np.sin(w * t) * np.sin(PI / 2 * np.clip(t / 160, 0, 1)) ** 2; W, *_ = line(np.ones(n), np.ones(n - 1), dt, N, hand=h, watch=range(show), air=(0., max(0., 1 - r * r) ** .5)); k = t > 420 - 20 * 2 * PI / w; return 2 * np.abs(np.exp(-1j * w * t[k]) @ W[k]) / k.sum()
amp = wall(1.25); low = wall(.5, show=7); rs = np.r_[np.linspace(.1, .95, 18), np.linspace(1.03, 1.8, 20)]; five = [float(wall(r, show=6)[5]) for r in rs]
mh = np.ones(2); mh[1] = 5; W, *_ = line(mh, np.ones(1), .01, 60000, hand=np.sin(2.5 * np.arange(60000) * .01) * np.sin(PI / 2 * np.clip(np.arange(60000) / 40000, 0, 1)) ** 2, watch=(1,)); one_ = float(np.abs(W[-9000:]).max()); near(one_, 1 / (6.25 * 5 - 1), .1); J['wall'] = {'one': one_, 'amp': [float('%.3g' % a) for a in amp], 'low': R_(low, 3), 'r': R_(rs, 3), 'five': [float('%.3g' % a) for a in five]}; near(amp[5], 4. ** -5, .05); near(amp[1], .25, .03); say(9, 'plates at 1.25 of the ceiling:', ['%.2g' % a for a in amp], '; at half of it:', R_(low, 2), '; the five in one plate: 1/%.0f' % (1 / one_))

# ---- 10. the cochlea: a channel of liquid over a strip whose every place has its own tone (Greenwood's map of the human ear). 3500 slices, one steady tone at a time
Lc = .035; n = 3500; xc = (np.arange(n) + .5) * Lc / n; fp = 165.4 * (10 ** (2.1 * (1 - xc / Lc)) - .88); wp = 2 * PI * fp; dx = Lc / n; G = 2 * 1000. / (2e-3 * 1.4)
def ear(f): w = 2 * PI * f; Y = 1 / (wp ** 2 * (1 + .04j) - w * w); ab = np.zeros((3, n), complex); ab[0, 1:] = 1; ab[2, :-1] = 1; ab[1] = -2 + G * w * w * Y * dx * dx; ab[1, 0] += -1; b = np.zeros(n, complex); b[0] = -2.; p = solve_banded((1, 1), ab, b); return p * Y
fs = [250, 500, 1000, 2000, 4000, 8000]; pl = []; en = []; sh = []; dl = []; ph = []
for f in fs:
    d = ear(f); i = int(np.argmax(np.abs(d))); pl.append(xc[i] * 1e3); en.append(R_(np.abs(d[::14]) / np.abs(d[i]), 3)); sh.append(R_((d[::14] * np.exp(-1j * np.angle(d[i]))).real / np.abs(d[i]), 3)); ph += [np.unwrap(np.angle(d))[::14] - np.unwrap(np.angle(d))[i]] if f == 1000 else []; d2 = ear(f * 1.002); d1 = ear(f * .998); dl.append(-(np.angle(d2[i] / d1[i])) / (2 * PI * f * .004) * 1e3)
own = lambda f: Lc * (1 - np.log10(f / 165.4 + .88) / 2.1) * 1e3
J['ear'] = {'f': fs, 'place': R_(pl, 2), 'map': R_([own(f) for f in fs], 2), 'x': R_(xc[::14] * 1e3, 2), 'env': en, 'wave': sh, 'phase': R_(ph[0], 3), 'delay_ms': R_(dl, 2)}
assert all(0 < own(f) - p < 3 for f, p in zip(fs, pl)) and all(a > b for a, b in zip(dl, dl[1:])); say(10, 'places of the largest swing', R_(pl, 1), 'mm; places with the same own tone', R_([own(f) for f in fs], 1), '; arrival', R_(dl, 1), 'ms')
if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], 'w'))
