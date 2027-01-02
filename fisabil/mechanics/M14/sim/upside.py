"""upside.py OUT.json: every simulation of Lecture 14 (the pendulum that stands on its head, and the atom that is held in the air). Needs numpy; the measurements are in the folder data beside it.
The programs step Newton's law forward and measure the motion; the formulas of the lecture are used only for the comparison.
 1 rod       a bead on a very stiff spring, the nail shaken: no angle equation given; compared with the equation of the lecture
 2 child     a child who squats and stands on a swing: nobody pushes, the swing grows
 3 stand     the pendulum on its head: pushed, it comes back; slow tone against the formula; from how far it still comes back
 4 force     the twist that is needed to hold the shaken pendulum at every angle: the average force, measured
 5 map       for every size and speed of the shaking: does it stand? beside the measurements of 1997
 6 three     three rods, one on the other, on their heads
 7 ion       one strontium ion over a ring of metal: field from the shape of the ring, motion from Newton's law, beside the measurements of 2010
 8 saddle    a ball on a saddle that turns; 9 lens: a lens that gathers, then one that spreads"""
import json, os, sys, time
import numpy as np
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r = lambda a, n=4: np.round(np.asarray(a, float), n).tolist(); TAU = 2 * np.pi; g = 9.81; T0 = time.time()
def load(f): return np.array([[float(x) for x in l.split(',')] for l in open(os.path.join(DATA, f)) if l[0] != '#'])
def say(*a): print('[%4.1f s]' % (time.time() - T0), *a, flush=True)
def near(a, b, e): assert abs(a - b) <= e * abs(b), (a, b)

def rk(f, y, h, n, every=1):
    """Runge-Kutta: y' = f(t, y); returns every 'every'-th state"""
    y = np.array(y, float); Y = [y.copy()]
    for i in range(n):
        t = i * h; k1 = f(t, y); k2 = f(t + h / 2, y + h / 2 * k1); k3 = f(t + h / 2, y + h / 2 * k2); k4 = f(t + h, y + h * k3); y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if (i + 1) % every == 0: Y.append(y.copy())
    return np.array(Y)

def pend(phi, a, w, l=.2, T=3., ga=0., v=0., N=0., per=60, every=10):
    """angle phi measured from straight up; nail y = a cos(w t); ga = loss for each second; N = a steady twist"""
    h = TAU / w / per; f = lambda t, y: np.array([y[1], (g - a * w * w * np.cos(w * t)) / l * np.sin(y[0]) - ga * y[1] + N]); Y = rk(f, [phi, v], h, int(T / h), every); return np.arange(len(Y)) * h * every, Y


if __name__ == '__main__':
    R = {}; l, a = .2, .01                                                                       # the pendulum of the lecture: 20 cm, the nail moves 1 cm up and 1 cm down
    # 1: bead (1 kg) at the end of a stiff spring of rest length l
    w = TAU * 50; K = 1e7; h = 1.5e-6; C = 5000.
    def bead(t, y):
        n = a * np.cos(w * t); vn = -a * w * np.sin(w * t); dx, dy = y[0], y[1] - n; L = np.hypot(dx, dy); ux, uy = dx / L, dy / L; s = -K * (L - l) - C * (y[2] * ux + (y[3] - vn) * uy); return np.array([y[2], y[3], s * ux, s * uy - g])
    Y = rk(bead, [l * np.sin(.4), a + l * np.cos(.4), 0, 0], h, int(.6 / h), 100); tb = np.arange(len(Y)) * h * 100; pb = np.arctan2(Y[:, 0], Y[:, 1] - a * np.cos(w * tb)); t, P = pend(.4, a, w, T=.6, per=200, every=1); err = np.max(np.abs(np.interp(tb, t, P[:, 0]) - pb)); R['rod'] = dict(err=r(err, 4)); say('1 stiff rod against the angle equation: largest difference %.4f rad' % err); assert err < .03
    # 2: child on a swing: centre of mass 2.5 m below the bar when squatting, 2.25 m when standing; stands up at the lowest point, squats at the ends
    Ls, Lu = 2.5, 2.25; th, om, L, hh = .1, 0., Ls, 2e-4; A, tt, TH, LL = [.1], [0.], [], []; tim = 0.
    while tim < 20:
        o1 = om - hh * g / L * np.sin(th) / 2; th1 = th + hh * o1; om1 = o1 - hh * g / L * np.sin(th1) / 2
        if th * th1 < 0 and L == Ls: om1 *= (Ls / Lu) ** 2; L = Lu                                # stands up: the pull goes through the bar, so m L^2 (angular speed) stays
        if om * om1 < 0: A.append(abs(th1)); tt.append(tim); L = Ls                               # squats where the swing stops
        th, om = th1, om1; tim += hh
        if int(round(tim / hh)) % 250 == 0: TH.append(th); LL.append(L)
        if abs(th) > 1.4: break
    A = np.array(A); gr = (A[5] / A[1]) ** .25; R['child'] = dict(dt=.05, th=r(TH), L=r(LL, 2), A=r(A), t=r(tt, 2), grow=r(gr, 3), law=r((Ls / Lu) ** 1.5, 3)); near(gr, (Ls / Lu) ** 1.5, 2e-2); say('2 child: every half swing x %.3f (law %.3f); from 0.1 rad to %.2f in %.0f s' % (gr, (Ls / Lu) ** 1.5, A[-1], tt[-1]))
    # 2b: the nail shaken at twice the tone, pendulum hanging (phi near pi), small start
    w0 = (g / l) ** .5; E = []
    for q in np.linspace(1.5, 2.5, 41): t, Y = pend(np.pi - .002, a, q * w0, T=30, ga=.1, per=50, every=20); E.append(np.abs(Y[:, 0] - np.pi).max())
    R['twice'] = dict(q=r(np.linspace(1.5, 2.5, 41), 3), A=r(E)); t, Y = pend(np.pi - .01, a, 2 * w0, T=12, ga=.1, per=80, every=4); R['twice'].update(t=r(t, 3), th=r(Y[:, 0] - np.pi)); b = np.array(E) > .05; say('2b hanging, nail 1 cm: grows for w/w0 from %.2f to %.2f' % (np.linspace(1.5, 2.5, 41)[b][0], np.linspace(1.5, 2.5, 41)[b][-1]))
    # 3: on its head: critical speed of the nail, slow tone, the widest start
    def stands(w, a=a, phi=.02, T=6.): t, Y = pend(phi, a, w, l, T, per=40, every=5); return np.abs(Y[:, 0]).max() < .5
    lo, hi = 20., 45.
    for _ in range(12): m = (lo + hi) / 2; lo, hi = (lo, m) if stands(TAU * m) else (m, hi)
    fc = (lo + hi) / 2; R['stand'] = dict(fc=r(fc, 2), law=r((2 * g * l) ** .5 / a / TAU, 2), v=r(a * TAU * fc, 3), vlaw=r((2 * g * l) ** .5, 3)); near(fc, (2 * g * l) ** .5 / a / TAU, .03); say('3 stands above %.1f shakes a second (law %.1f); greatest speed of the nail %.2f m/s, fall from the height of the pendulum %.2f m/s' % (fc, R['stand']['law'], R['stand']['v'], R['stand']['vlaw']))
    F = np.array([35, 40, 50, 60, 80, 100.]); S, W = [], []
    for f in F:
        t, Y = pend(.05, a, TAU * f, T=8., per=40, every=40); z = Y[1:, 0]; u = np.flatnonzero((z[:-1] < 0) & (z[1:] >= 0)); tz = t[1:][u] + (t[1] - t[0]) * -z[u] / (z[u + 1] - z[u]); S.append((len(tz) - 1) / (tz[-1] - tz[0]))
        lo, hi = .02, np.pi / 2
        for _ in range(9): m = (lo + hi) / 2; t, Y = pend(m, a, TAU * f, T=3., per=40, every=5); lo, hi = (m, hi) if np.abs(Y[:, 0]).max() < np.pi / 2 else (lo, m)
        W.append(lo)
    sl = lambda f: np.sqrt((a * TAU * f) ** 2 / 2 / l ** 2 - g / l) / TAU; wl = lambda f: np.arccos(2 * g * l / (a * TAU * f) ** 2); R['stand'].update(f=r(F, 0), slow=r(S, 3), slow_law=r(sl(F), 3), wide=r(np.degrees(W), 1), wide_law=r(np.degrees(wl(F)), 1)); say('  slow tone', r(S, 2), 'law', r(sl(F), 2), 'widest start', r(np.degrees(W), 0), 'law', r(np.degrees(wl(F)), 0))
    t, Y = pend(0., a, TAU * 50, T=6., ga=1.2, v=3.2, per=40, every=8); R['push'] = dict(t=r(t, 4), th=r(Y[:, 0])); t, Y2 = pend(0.01, a, TAU * 25, T=2., ga=1.2, per=40, every=8); R['fall'] = dict(t=r(t, 4), th=r(Y2[:, 0])); t, Y3 = pend(.5, a, TAU * 50, T=.8, per=60, every=2); R['zoom'] = dict(t=r(t, 5), th=r(Y3[:, 0], 5)); say('  after a push the largest lean is %.0f degrees' % np.degrees(np.abs(Y[:, 0]).max()))
    # 4: twist (for each unit of m l^2) that holds the pendulum, on average, at an angle: start and twist are searched until the state repeats after one shake
    w = TAU * 50; per = TAU / w; Q = []
    for p0 in np.radians(np.arange(5, 180, 10)):
        x = np.array([0., 0.])
        def miss(x): t, Y = pend(p0, a, w, T=per * 1.0001, v=x[0], N=x[1], per=80, every=1); return Y[-1] - [p0, x[0]], Y[:-1, 0].mean()
        for _ in range(6):
            m, av = miss(x); J = np.array([(miss(x + e)[0] - m) / 1e-4 for e in (np.array([1e-4, 0]), np.array([0, 1e-4]))]).T; x = x - np.linalg.solve(J, m)
        Q.append((miss(x)[1], -x[1]))
    Q = np.array(Q); law = lambda p: g / l * np.sin(p) - (a * w / l) ** 2 / 2 * np.sin(p) * np.cos(p); R['force'] = dict(phi=r(np.degrees(Q[:, 0]), 2), N=r(Q[:, 1], 2), law=r(law(Q[:, 0]), 2)); e = np.abs(Q[:, 1] - law(Q[:, 0])).max() / np.abs(law(Q[:, 0])).max(); say('4 average force against the formula: worst difference %.1f%% of the largest' % (100 * e)); assert e < .03
    # 5: the map. Near the top the motion is a straight-line (linear) one, so two starts and one shake decide
    def trace(eps, W, up=1):                                                                     # eps = a/l, W = w/w0
        n = 200; h = TAU / W / n; x = np.array([np.ones_like(eps), np.zeros_like(eps)]); v = np.array([np.zeros_like(eps), np.ones_like(eps)]); f = lambda t, x: up * (1 - eps * W * W * np.cos(W * t)) * x
        for i in range(n): t = i * h; k1, l1 = v, f(t, x); k2, l2 = v + h / 2 * l1, f(t + h / 2, x + h / 2 * k1); k3, l3 = v + h / 2 * l2, f(t + h / 2, x + h / 2 * k2); k4, l4 = v + h * l3, f(t + h, x + h * k3); x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); v = v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
        return np.abs(x[0] + v[1]) < 2
    Ws = np.linspace(2, 12, 51); ep = np.linspace(.02, 1., 491); lo_, up_ = [], []
    for W in Ws: s = trace(ep, np.full_like(ep, W)); i = np.flatnonzero(s); lo_.append(ep[i[0]] if len(i) else np.nan); j = np.flatnonzero(~s[i[0]:]) if len(i) else []; up_.append(ep[i[0] + j[0] - 1] if len(j) else np.nan)
    D = load('inverted_pendulum_1997.csv'); R['map'] = dict(W=r(Ws, 2), lo=r(lo_), up=r(up_), data=D.tolist()); lw = np.interp(D[:, 1], Ws, lo_); z = (D[:, 0] - lw) / D[:, 2]; R['map'].update(shift=r(np.mean(D[:, 0] / lw), 2), within=int((z < 1.3).sum()), n=len(D)); say('5 map: at w/w0 = 8 stands for a/l from %.3f (law %.3f) to %.3f; measurements/calculation = %.2f on average, distance in errors %s' % (np.interp(8, Ws, lo_), 2 ** .5 / 8, np.interp(8, Ws, up_), np.mean(D[:, 0] / lw), r(z, 1)))
    # 6: three equal rods (bobs of equal mass), full motion
    n, l3, a3, f3 = 3, .2, .012, 75.; w = TAU * f3; M = np.array([[n - max(i, j) for j in range(n)] for i in range(n)], float)
    def chain(t, y, w=w, ga=4.):
        p, v = y[:n], y[n:]; d = p[:, None] - p[None, :]; G = g - a3 * w * w * np.cos(w * t); rhs = (n - np.arange(n)) * G / l3 * np.sin(p) - (M * np.sin(d)) @ (v * v) - ga * (M @ v) / n; return np.r_[v, np.linalg.solve(M * np.cos(d), rhs)]
    h = TAU / w / 60; Y = rk(chain, [0, 0, 0, 1.2, -.6, 1.6], h, int(3 / h), 20); Yf = rk(lambda t, y: chain(t, y, w=TAU * .001), [.02, .03, .01, 0, 0, 0], 4e-4, 2500, 20); lam = np.linalg.eigvals(np.linalg.solve(M, np.diag([3., 2., 1.]))).real; need = (2 * g * l3 / lam.min()) ** .5 / a3 / TAU
    R['three'] = dict(dt=r(h * 20, 6), th=r(Y[:, :3]), fall=r(Yf[:, :3]), fdt=.008, need=r(need, 1), top=r(a3 / l3 * lam.max(), 3)); say('6 three rods: largest lean %.0f degrees, at the end %.1f; needs %.0f shakes a second, uses %.0f; fastest shape a/l = %.2f (limit .45)' % (np.degrees(np.abs(Y[:, :3]).max()), np.degrees(np.abs(Y[-60:, :3]).max()), need, f3, a3 / l3 * lam.max()))
    # 7: potential over a ring of metal (inner radius A, outer B) at 1 volt, all other metal at 0: every patch of the ring adds z / (2 pi d^3)
    A_, B_, q, m = .65, 3.24, 1.602176634e-19, 87.9056 * 1.66053907e-27; nr, na = 260, 180; rr = A_ + (B_ - A_) * (np.arange(nr) + .5) / nr; an = TAU * (np.arange(na) + .5) / na; X, Yy = np.outer(rr, np.cos(an)), np.outer(rr, np.sin(an)); dA = np.outer(rr, np.ones(na)) * (B_ - A_) / nr * TAU / na
    pot = lambda x, z: float(np.sum(z * dA / TAU / ((x - X) ** 2 + Yy ** 2 + z * z) ** 1.5)); zs = np.linspace(.4, 1.6, 121); pz = np.array([pot(0, z) for z in zs]); iz = np.argmax(pz); z0 = zs[iz] - .01 * (pz[iz + 1] - pz[iz - 1]) / 2 / (pz[iz + 1] - 2 * pz[iz] + pz[iz - 1]); d = .01
    czz = (pot(0, z0 + d) - 2 * pot(0, z0) + pot(0, z0 - d)) / d ** 2 * 1e6; cxx = (pot(d, z0) - 2 * pot(0, z0) + pot(-d, z0)) / d ** 2 * 1e6; near(cxx, -czz / 2, .01); Om = TAU * 8.07e6
    def tone(V, c):
        h = TAU / Om / 40; n_ = int(24e-6 / h); x, v = 1e-6, 0.; k = q * V * c / m; Z = np.empty(n_)
        for i in range(n_): v -= h * k * np.cos(Om * i * h) * x; x += h * v; Z[i] = x
        y = Z[:n_ // 40 * 40].reshape(-1, 40).mean(1); y = y - y.mean(); N = 1 << 17; s = np.abs(np.fft.rfft(y * np.hanning(len(y)), N)); return np.argmax(s) / N * 8.07e6 / 1e3, Z
    D = load('strontium_ion_2010.csv'); V = np.arange(100, 501, 50.); ax = [tone(v, czz)[0] for v in V]; ra = [tone(v, cxx)[0] for v in V]; ca = np.interp(D[:, 0], V, ax); cr = np.interp(D[:, 0], V, ra); _, Z = tone(300, czz); qz = 2 * q * 300 * abs(czz) / m / Om ** 2; out = 1 / np.sqrt(q * 300 * abs(czz) / m)
    R['ion'] = dict(V=r(V, 0), axial=r(ax, 1), radial=r(ra, 1), data=D.tolist(), z0=r(z0, 3), ratio=[r(np.mean(D[:, 1] / ca), 3), r(np.mean(D[:, 2] / cr), 3)], q=r(qz, 3), jit=r(Z[:4000:4] * 1e6, 4), jdt=r(TAU / Om / 10 * 1e6, 6), escape_us=r(out * 1e6, 4), pz=r([pot(0, z) for z in np.linspace(.05, 4, 80)], 4), zz=r(np.linspace(.05, 4, 80), 3))
    say('7 ion: calm point %.2f mm over the ring; along the axis at 300 V %.0f kHz, across %.0f kHz; measured/calculated %.3f and %.3f; q = %.2f; without the alternation it leaves by e in %.3f microseconds' % (z0, np.interp(300, V, ax), np.interp(300, V, ra), *R['ion']['ratio'], qz, out * 1e6))
    # 7b: which masses stay at 300 V: the same field, ions of other masses, two starts and one period
    ms = np.arange(5, 200, 1.); ok = []
    for mm in ms:
        k = q * 300 * czz / (mm * 1.66053907e-27); h = TAU / Om / 200; x = np.array([1., 0.]); v = np.array([0., Om]); 
        for i in range(200): v = v - h / 2 * k * np.cos(Om * i * h) * x; x = x + h * v; v = v - h / 2 * k * np.cos(Om * (i + 1) * h) * x
        ok.append(abs(x[0] + v[1] / Om) < 2)
    R['ion']['lightest'] = float(ms[np.flatnonzero(ok)[0]]); say('   lightest mass that stays at 300 V: %.0f' % R['ion']['lightest'])
    # 8: a ball on a saddle U = k (x^2 - y^2)/2 that turns (k/m = 1); turning speed 1.6 and 0.6
    def sad(W, T=60): f = lambda t, y: np.r_[y[2:], -(np.cos(2 * W * t) * y[0] + np.sin(2 * W * t) * y[1]), -(np.sin(2 * W * t) * y[0] - np.cos(2 * W * t) * y[1])]; return rk(f, [.5, 0, 0, .1], .01, int(T / .01), 5)
    S1, S2 = sad(1.6), sad(.6, 8); R['saddle'] = dict(dt=.05, turn=1.6, xy=r(S1[:, :2], 3), slow=.6, xy2=r(S2[:, :2], 3)); big = [np.abs(sad(W, 60)[:, :2]).max() for W in (.9, 1.1)]; say('8 saddle: stays within %.1f at 1.6; largest distance at .9: %.0f, at 1.1: %.1f' % (np.abs(S1[:, :2]).max(), *big)); assert big[0] > 20 > big[1]
    # 9: pairs of lenses, strength 1/f = +-.6 / distance: rays from rest
    x, v = np.array([1., .5, -.7]), np.zeros(3); P = [x.copy()]
    for i in range(24): v = v - (.6 if i % 2 == 0 else -.6) * x; x = x + v; P.append(x.copy())
    R['lens'] = dict(x=r(P, 3)); say('9 lenses: twelve pairs, farthest ray at %.2f' % np.abs(np.array(P)).max()); json.dump(R, open(OUT, 'w')); say('written')
