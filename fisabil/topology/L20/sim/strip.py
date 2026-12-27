"""strip.py OUT.json [quick]: a strip cut from the sandwich, made thicker little by little. The two-level equation of the board on a lattice across the strip; the wave is zero beyond its two edges.

H = [m + b (k^2 + ky^2)] sz + v (k sx - ky sy)   (arrow up; arrow down is the same film run backwards: k -> -k).  m and v belong to every thickness and come from well.py; b = 68.6 eV A^2 is the published number for 7.0 nm.
film      energies against k for thicknesses from 5.5 to 7.5 nm, the share of the lowest level that lives near an edge, and where the electron is
law       what the lecture says and what the lattice gives: energy v k on the edge, width from  b L^2 - v L - m = 0  (L = lambda), no level in the gap when m > 0
common    the same with the common term -D k^2 (D = -51.2 eV A^2) of the published model: level at k = 0 is m D / b (measured from the middle), speed v sqrt(1 - D^2 / b^2)
whisper   a narrow strip: its two edges feel each other and a small gap opens.  Formula: 4 |m| exp(-L2 W) (L1 + L2) / (L1 - L2), with the two roots L1 > L2"""
import json, sys, time, numpy as np, well
Q = 'quick' in sys.argv; B, D = 68.6, -51.2; say = lambda *a: print(*a, flush=True); SX, SY, SZ, S0 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1]), np.eye(2)


def strip(k, n, a, m, v, dd=0.):
    """n places across the strip, a = distance between them (A); the places 0 and n + 1, where the wave is zero, are the two edges"""
    e = (2 - 2 * np.cos(k * a)) / a**2 + 2 / a**2; H0 = (m + B * e) * SZ - dd * e * S0 + v * np.sin(k * a) / a * SX; T = -B / a**2 * SZ + dd / a**2 * S0 - v / (2j * a) * SY; return np.kron(np.eye(n), H0) + np.kron(np.eye(n, k=1), T) + np.kron(np.eye(n, k=-1), T.conj().T)


def roots(m, v, dd=0.): c = np.sqrt(B * B - dd * dd); s = np.sqrt(complex(v * v + 4 * m * (B * B - dd * dd) / B)); return (v + s) / (2 * c), (v - s) / (2 * c)


if __name__ == '__main__':
    t0 = time.time(); out = {}; W, a = 4000., 20.; n = int(round(W / a)) - 1; y = (np.arange(n) + 1) * a; ds = np.arange(55., 75.1, 5. if Q else 1.); ks = np.linspace(0, .024, 7 if Q else 25); k0 = .003; F = []
    for d in ds:
        p = well.pair(d); m, v = float(p['M']), p['A']; E, w = [], []
        for k in ks: e, u = np.linalg.eigh(strip(k, n, a, m, v)); i = np.flatnonzero(e > 0)[:9]; q = (abs(u[:, i].reshape(n, 2, -1)) ** 2).sum(1); E.append(e[i].tolist()); w.append(float(q[(y < 600) | (y > W - 600), 0].sum()))
        e, u = np.linalg.eigh(strip(k0, n, a, m, v)); i = np.flatnonzero(e > 0)[0]; q = (abs(u[:, i].reshape(n, 2)) ** 2).sum(1); F.append(dict(d=float(d), m=m, v=v, E=E, edge=w, place=(q / a).tolist()))
    out['film'] = dict(W=W, k=ks.tolist(), k0=k0, y=y.tolist(), frames=F); say('%2d strips in %.0f s' % (len(F), time.time() - t0)); f = F[int(np.argmin(abs(ds - 73)))] if not Q else F[-1]
    say('5.5 nm: lowest level at k = 0 %.2f meV, half gap of the inside %.2f;  %.1f nm: lowest level at k = 0 %.4f meV (half gap %.2f)' % (1e3 * F[0]['E'][0][0], 1e3 * F[0]['m'], f['d'] / 10, 1e3 * f['E'][0][0], -1e3 * f['m']))
    m, v = f['m'], f['v']; j = [i for i, k in enumerate(ks) if 0 < k < .8 * abs(m) / v]; say('energy of the edge level over v k:', [round(f['E'][i][0] / (v * ks[i]), 4) for i in j]); L1, L2 = [z.real for z in roots(m + B * k0 * k0, v)]; q = np.array(f['place']); q = q if q[:n // 2].sum() > .5 else q[::-1]; s = (y > 300) & (y < 1000); fit = -np.polyfit(y[s], np.log(q[s]), 1)[0] / 2; th = np.exp(-L1 * y) - np.exp(-L2 * y); th = th**2 / (th**2).sum() / a
    out['law'] = dict(d=f['d'], L1=L1, L2=L2, fit=float(fit), y=y.tolist(), place=q.tolist(), formula=th.tolist()); say('two dying waves: 1/L1 = %.2f nm, 1/L2 = %.1f nm; from the lattice %.1f nm; short formula v / |m| = %.1f nm; largest distance of the two curves / top %.3f' % (.1 / L1, .1 / L2, .1 / fit, .1 * v / abs(m), abs(q - th).max() / th.max()))
    out['width'] = [[float(d), float(.1 / roots(q_['m'], q_['v'])[1].real), float(np.dot(np.minimum(y, W - y), np.array(q_['place'])) * a / 10)] for d, q_ in zip(ds, F) if q_['m'] < 0]
    r = []
    for d in (70., 73.):
        p = well.pair(d); m, v = float(p['M']), p['A']; lev = lambda k: np.sort(np.linalg.eigvalsh(strip(k, n, a, m, v, D))); e = lev(0.); g = e[np.argsort(abs(e - m * D / B))[:2]]; h = 1e-3; u = lev(h); s = np.sort(u[np.argsort(abs(u - m * D / B))[:2]]); r.append([d, float(g.mean()), m * D / B, float((s[1] - s[0]) / 2 / h), v * np.sqrt(1 - D * D / B / B)])
    out['common'] = r; say('with the common term: level at k = 0 (meV) and speed (eV A), lattice and formula', [[x[0] / 10] + [round(1e3 * z, 2) for z in x[1:3]] + [round(z, 3) for z in x[3:]] for x in r])
    p = well.pair(73.); m, v = float(p['M']), p['A']; L1, L2 = [z.real for z in roots(m, v)]; Ws = np.array([600., 1000., 1400., 1800., 2200., 2600., 3000.]); g = []
    for w in Ws:
        c = []
        for a2 in (20., 10.): N = int(round(w / a2)) - 1; e = np.linalg.eigvalsh(strip(0., N, a2, m, v)); c.append(2 * abs(e).min())
        g.append((4 * c[1] - c[0]) / 3)                                                                       # the step of the lattice -> 0
    th = 4 * abs(m) * np.exp(-L2 * Ws) * (L1 + L2) / (L1 - L2); out['whisper'] = dict(d=73., W=Ws.tolist(), gap=[float(x) for x in g], formula=th.tolist()); say('whisper of the two edges: width (nm), gap (meV), formula', [(w / 10, round(1e3 * x, 3), round(1e3 * z, 3)) for w, x, z in zip(Ws, g, th)]); json.dump(out, open(sys.argv[1], 'w')); say('done in %.0f s' % (time.time() - t0))
