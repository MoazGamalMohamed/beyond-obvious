"""scatter.py OUT.json: every simulation of Lecture 11 (the nucleus that nobody saw). Needs numpy and scipy; the measurements are in the folder data beside it.
Units of parts 1, 2, 5: length d = nearest distance of a head-on shot, speed far away = 1, mass = 1; so the push is 1/(2 r^2). The programs know only the force; the formulas are used only for the comparison.
 1 one shot     paths for many impact parameters b, angle theta against b; the tip of the velocity
 2 rain         200 000 shots that fall evenly on a disc: how many leave at each angle; beside the flashes counted by Geiger and Marsden in 1913
 3 two atoms    the charge of gold spread over the whole atom (Thomson) or in a small centre (Rutherford): one atom, then a foil
 4 size         a nucleus with an edge: push of the charge, pull and capture inside the edge; where does the count at 60 degrees leave the law?
 5 hidden       marbles that fall evenly on a hidden hard ball; pull instead of push in the law 1/r^2
 6 rainbow      rays of sunlight that fall evenly on a drop of water: how many leave at each angle"""
import json, os, sys
import numpy as np
from scipy.optimize import brentq
OUT = sys.argv[1]; DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'); r4 = lambda a, n=4: np.round(np.asarray(a, float), n).tolist(); rng = np.random.default_rng(1911)
ZA, KE, EA = 79, 1.43996, 7.69            # charge of gold; e^2/(4 pi eps0) in MeV fm; energy of the alpha particles of radium C' in MeV
coul = lambda r2: .5 / r2 ** 1.5          # push / distance

def fly(b, push=coul, far=2000., h=.02, keep=0, v0=1., lost=None):
    """shots from the left at height b; steps proportional to the distance from the centre (fourth-order Runge-Kutta). Returns the last velocity, and the paths when keep > 0"""
    b = np.asarray(b, float); x, y, u, w = np.full(len(b), -far), b.copy(), np.full(len(b), float(v0)), np.zeros(len(b)); P = []; n = 0; w8 = np.ones(len(b))
    def f(x, y): a = push(x * x + y * y); return a * x, a * y
    while True:
        r = np.hypot(x, y); go = ~((r > far) & (x * u + y * w > 0))
        if keep and n % keep == 0: P.append((x.copy(), y.copy(), u.copy(), w.copy()))
        if not go.any(): break
        s = np.where(go, h * r, 0.) / np.maximum(np.hypot(u, w), .25)
        a1, c1 = f(x, y); a2, c2 = f(x + s / 2 * u, y + s / 2 * w); u2, w2 = u + s / 2 * a1, w + s / 2 * c1; a3, c3 = f(x + s / 2 * u2, y + s / 2 * w2); u3, w3 = u + s / 2 * a2, w + s / 2 * c2; u4, w4 = u + s * a3, w + s * c3; a4, c4 = f(x + s * u3, y + s * w3)
        if lost is not None: w8 = w8 * np.exp(-s * lost(r))
        x, y = x + s / 6 * (u + 2 * u2 + 2 * u3 + u4), y + s / 6 * (w + 2 * w2 + 2 * w3 + w4); u, w = u + s / 6 * (a1 + 2 * a2 + 2 * a3 + a4), w + s / 6 * (c1 + 2 * c2 + 2 * c3 + c4); n += 1
    return u, w, np.array(P), w8
angle = lambda u, w: np.degrees(np.arctan2(np.abs(w), u))

if __name__ == '__main__':
    R = {}
    # 1
    b = np.array([.1, .2, .35, .5, .75, 1, 1.5, 2, 3, 5, 10]); u, w, P, _ = fly(b, h=.01, keep=4); th = angle(u, w); fo = 2 * np.degrees(np.arctan(1 / (2 * b))); R['one'] = {'b': r4(b), 'theta': r4(th, 2)}
    print('1 one shot: largest difference from tan(theta/2) = d/(2b): %.3f degrees; b = d/2 gives %.2f' % (np.abs(th - fo).max(), th[3]))
    bb = np.linspace(-3, 3, 31) + 1e-4; u, w, P, _ = fly(bb, far=60., h=.02, keep=6); R['one']['paths'] = [[r4(P[:, 0, i], 3), r4(P[:, 1, i], 3)] for i in range(len(bb))]
    u, w, P, _ = fly([.8], far=2000., h=.02, keep=3); R['one']['hodo'] = [r4(P[:, 2, 0]), r4(P[:, 3, 0])]; l = .8; dd = np.hypot(P[:, 2, 0] - 1, P[:, 3, 0] - .5 / l); print('  velocity tip: distance from the point (1, k/l) is %.5f to %.5f; k/l = %.5f' % (dd.min(), dd.max(), .5 / l), 'angle %.2f' % angle(u, w)[0])
    # 2
    N = 200000; B = 12.; b = B * np.sqrt(rng.random(N)); u, w, _, _ = fly(b, far=400., h=.05); th = angle(u, w); E = np.array([10, 15, 20, 25, 30, 40, 50, 60, 75, 90, 110, 130, 150, 180.]); c, _ = np.histogram(th, E); om = 2 * np.pi * (np.cos(np.radians(E[:-1])) - np.cos(np.radians(E[1:]))); sig = c / N * np.pi * B ** 2 / om; me = np.degrees(np.arccos((np.cos(np.radians(E[:-1])) + np.cos(np.radians(E[1:]))) / 2)); F = lambda t: 1 / 16 / np.sin(np.radians(t) / 2) ** 4
    av = lambda p, q: np.pi / 4 * (1 / np.sin(np.radians(p) / 2) ** 2 - 1 / np.sin(np.radians(q) / 2) ** 2)           # the law summed over a ring of angles
    ex = av(E[:-1], E[1:]) / om; print('2 rain: count / law in %d rings of angles: %.3f to %.3f (expected scatter up to %.3f); beyond 90 degrees: %d of %d' % (len(c), (sig / ex).min(), (sig / ex).max(), 1 / np.sqrt(c.min()), (th > 90).sum(), N))
    G = np.loadtxt(DATA + '/geiger1913.csv', delimiter=','); V = np.loadtxt(DATA + '/speed1913.csv', delimiter=','); s4 = np.sin(np.radians(G[:, 0]) / 2) ** 4; A = np.exp(np.mean(np.log(G[:, 1] * s4))); q = G[:, 1] * s4 / A; print('  1913: counts change by a factor %.0f, N sin^4(theta/2) stays between %.2f and %.2f of its mean; slope of log N against log(1/sin^4) = %.3f; speed: slope of log N against log(1/v^4) = %.2f' % (G[:, 1].max() / G[:, 1].min(), q.min(), q.max(), np.polyfit(np.log(1 / s4), np.log(G[:, 1]), 1)[0], np.polyfit(np.log(V[:, 0]), np.log(V[:, 1]), 1)[0]))
    R['rain'] = {'mid': r4(me, 2), 'sig': r4(sig, 5), 'err': r4(sig / np.sqrt(c), 5), 'n': c.tolist(), 'law': r4(ex, 5)}; R['gm'] = {'angle': G[:, 0].tolist(), 'N': G[:, 1].tolist(), 'A': float(A), 'speed': V.tolist()}
    k = rng.choice(N, 900, replace=False); R['rain']['dots'] = [r4(b[k], 3), r4(th[k], 2)]
    # 3: real numbers, lengths in units of d
    d = 2 * ZA * KE / EA; RA = 1.35e5 / d; n, t = 19.3e6 / 196.97 * 6.02214e23, 4e-7; lay = n * t * np.pi * (1.35e-10) ** 2                       # radius of the gold atom 1.35e-10 m; foil 0.4 micrometre; atoms crossed on the way
    spread = lambda r2: .5 / np.maximum(r2, RA ** 2) ** 1.5; bt = np.linspace(.01, 1.6, 320) * RA; u, w, _, _ = fly(bt, spread, far=20 * RA, h=.01); tt = angle(u, w); inside = bt < RA; rms1 = np.sqrt(np.sum(tt[inside] ** 2 * bt[inside]) / np.sum(bt[inside])); rms = rms1 * np.sqrt(lay)
    bc = d / 2 * 1e-15; p90 = n * t * np.pi * bc ** 2; print('3 two atoms: d = %.1f fm; spread charge: one atom turns by at most %.3f degrees; foil of 0.4 micrometres = %.0f atoms, typical turn %.2f degrees; small centre: one in %.0f turns by more than 90 degrees' % (d, tt.max(), lay, rms, 1 / p90))
    m = 4000; sx = rng.normal(0, rms / np.sqrt(2), m); sy = rng.normal(0, rms / np.sqrt(2), m); R['atoms'] = {'d': d, 'max': float(tt.max()), 'layers': float(lay), 'rms': float(rms), 'one_in': float(1 / p90), 'bt': r4(bt[::4] / RA, 3), 'tt': r4(tt[::4], 5), 'foil': r4(np.hypot(sx, sy)[:600], 3)}
    # 4: lead (82, 208) and alpha particles: count at 60 degrees over the law, against the energy; edge at 1.2 (208^(1/3) + 4^(1/3)) fm + tail
    Z, RN, aN, V0, W0 = 82, 1.2 * (208 ** (1 / 3) + 4 ** (1 / 3)) + .0, .6, 50., .35; res = []
    for En in np.arange(14, 44.1, 2.):
        ko = 2 * Z * KE                                                                   # MeV fm; mass chosen so that speed far away = 1: m = 2 En
        def pn(r2, En=En): r = np.sqrt(r2); z = np.exp(np.clip((r - RN) / aN, -60, 60)); return (np.where(r > RN, ko / r2, ko * r / RN ** 3) - V0 / aN * z / (1 + z) ** 2) / (2 * En) / r
        ab = lambda r: W0 / (1 + np.exp(np.clip((r - RN) / aN, -60, 60))); b = np.linspace(.02, 30, 6000); u, w, _, g = fly(b, pn, far=3000., h=.03, lost=ab); T = angle(u, w); on = (T > 57) & (T < 63); dd_ = ko / En; sg = (g[on] * b[on]).sum() * (b[1] - b[0]) * 2 * np.pi; la = dd_ ** 2 * av(57, 63); res.append([float(En), sg / la])
    res = np.array(res); e1 = np.interp(-.5, -res[:, 1], res[:, 0]); rm = lambda En: Z * KE / En * (1 + 1 / np.sin(np.radians(30))); R['size'] = {'E': res[:, 0].tolist(), 'ratio': r4(res[:, 1], 3), 'R': RN, 'E_half': float(e1), 'r_half': float(rm(e1))}
    print('4 size: lead, edge at %.1f fm; the count at 60 degrees falls to half at %.1f MeV, where the nearest distance is %.1f fm; at 7.69 MeV on gold, head-on: %.0f fm' % (RN, e1, rm(e1), d))
    # 5
    N = 60000; b = np.sqrt(rng.random(N)); ball = 180 - 2 * np.degrees(np.arcsin(b)); H = np.linspace(0, 180, 19); o = 2 * np.pi * (np.cos(np.radians(H[:-1])) - np.cos(np.radians(H[1:]))); hb = np.histogram(ball, H)[0] / N * np.pi / o
    u, w, _, _ = fly(np.array([.2, .5, 1, 2, 5]), lambda r2: -.5 / r2 ** 1.5, far=2000., h=.005); pull = angle(u, w); u, w, _, _ = fly(np.array([.2, .5, 1, 2, 5]), far=2000., h=.005); print('5 hidden: hard ball, count in all directions / (R^2/4): %.2f to %.2f; pull and push turn by the same angle to %.3f degrees' % ((hb * 4).min(), (hb * 4).max(), np.abs(pull - angle(u, w)).max())); R['ball'] = {'mid': r4((H[1:] + H[:-1]) / 2), 'sig': r4(hb)}
    # 6
    nw = {'red': 1.331, 'violet': 1.343}; R['bow'] = {}
    for k, nn in nw.items():
        b = np.sqrt(rng.random(400000)); i, r = np.arcsin(b), np.arcsin(b / nn); D = 180 - np.degrees(np.pi + 2 * i - 4 * r); hh, ed = np.histogram(D, np.arange(0, 46, .5)); R['bow'][k] = {'h': (hh / hh.max()).round(4).tolist(), 'peak': float(D.max())}
    bs = np.linspace(0, .999, 200); R['bow']['b'] = r4(bs, 3); R['bow']['angle'] = r4(180 - np.degrees(np.pi + 2 * np.arcsin(bs) - 4 * np.arcsin(bs / 1.333)), 2); print('6 rainbow: rays pile up at', {k: round(R['bow'][k]['peak'], 1) for k in nw}, 'degrees')
    json.dump(R, open(OUT, 'w')); print(OUT, os.path.getsize(OUT) // 1000, 'kB')
