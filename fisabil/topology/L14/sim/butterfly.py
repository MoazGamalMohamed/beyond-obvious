"""butterfly.py OUT.json : the allowed energies of an electron on a square crystal in a magnetic field, for every fraction p/q of a flux quantum in each house.

Nothing is put in but the hops: a hop up or down in column m turns the clock of the electron by - or + 2 pi phi m (Peierls; charge -e, field towards us, A = (0, B x)), a hop to the side turns nothing.
A wave that repeats upwards with the angle ky turns the sheet into a chain (Harper's equation):
  g(m+1) + g(m-1) + 2 cos(2 pi phi m + ky) g(m) = eps g(m),        eps = - E / t   (t = strength of the bridge; the picture is the same for eps and -eps).
For phi = p/q the chain repeats after q houses: a q x q matrix, q bands. Output:
  rows     for every fraction with q <= QBIG: [p, q, edges of the q bands, from the lowest to the highest]
  width    total width of the bands times q, for growing q: it goes to 32 G / pi = 9.3299 (G = Catalan's constant; Thouless 1983)
  poly     det(H - E) + 2 cos(q kx) + 2 cos(q ky) for phi = 1/3 and 2/5, at a random pair of angles, against E: the energies are allowed where it lies between -4 and 4
  thin     width of the lowest band for phi = 1/q: the electron tunnels from one valley of the field's wave to the next, width ~ exp(- 8 G / 2 pi phi)
  middle   for all even q: the largest opening between the two bands in the middle (they touch)
  near     phi = 333/1000 beside 1/3: the 1000 bands stand in groups; [bands under the gap, its lower edge, its upper edge] of the two widest gaps
  checks   (1) edges from two special pairs of angles against a search over many angles; (2) Chambers' rule: the determinant knows the angles only through cos(q kx) + cos(q ky);
           (3) low field: the lowest levels against Landau's ladder; (4) mirror symmetries of the picture
Energies in units of t, lengths in houses."""
import json, sys, time
from math import gcd, pi
import numpy as np

QBIG = 47


def chain(p, q, kx, ky):
    """Harper's matrix; kx = angle per house to the side (the wave gains exp(i q kx) after q houses)"""
    m = np.arange(q); H = np.zeros((q, q), complex); H[m, m] = 2 * np.cos(2 * pi * p * m / q + ky)
    for j in range(q): a, b = (j + 1) % q, j; f = np.exp(1j * q * kx) if j == q - 1 else 1.; H[b, a] += f; H[a, b] += np.conj(f)
    return H


def energies(p, q, kx, ky): return np.linalg.eigvalsh(chain(p, q, kx, ky))


def bands(p, q):
    """edges of the q bands. cos(q kx) + cos(q ky) is largest at (0, 0) and smallest at (pi / q, pi / q); the energies move one way between them (Chambers)"""
    a, b = energies(p, q, 0., 0.), energies(p, q, pi / q, pi / q); return np.stack([np.minimum(a, b), np.maximum(a, b)], 1)


def fractions(Q): return sorted(((p, q) for q in range(1, Q + 1) for p in range(0, q + 1) if gcd(p, q) == 1), key=lambda f: f[0] / f[1])


if __name__ == '__main__':
    t0 = time.time(); R = dict(rows=[], width=[], checks={})
    for p, q in fractions(QBIG): R['rows'].append([p, q, bands(p, q).round(5).ravel().tolist()])
    print(len(R['rows']), 'fractions, %.0f s' % (time.time() - t0))
    # 1 edges against a search over angles
    worst = 0.
    for p, q in ((1, 2), (1, 3), (2, 5), (3, 7), (3, 8), (5, 13)):
        k = np.linspace(0, 2 * pi / q, 25); E = np.array([energies(p, q, x, y) for x in k for y in k]); b = bands(p, q); worst = max(worst, abs(E.min(0) - b[:, 0]).max(), abs(E.max(0) - b[:, 1]).max())
    R['checks']['edges'] = worst; print('edges: two special angles against 625 pairs of angles, largest difference %.1e' % worst)
    # 2 Chambers: det(chain - eps) + 2 (-1)^q ... cos(q kx) + cos(q ky) does not depend on the angles
    rng = np.random.default_rng(1); worst = 0.
    for p, q in ((1, 3), (2, 5), (3, 7), (5, 12)):
        e = 1.234; v = [np.linalg.det(chain(p, q, x, y) - e * np.eye(q)).real + (-1)**q * 2 * (np.cos(q * x) + np.cos(q * y)) for x, y in rng.uniform(0, 7, (12, 2))]; worst = max(worst, np.ptp(v) / max(abs(np.array(v)).max(), 1))
    R['checks']['chambers'] = worst; print("Chambers' rule: spread of the rest of the determinant %.1e" % worst)
    # 3 low field: ladder with the mass of the band, and its first correction
    L = []
    for q in (100, 200, 400):
        f = 1 / q; E = np.sort(-energies(1, q, 0., 0.))[:3]; w = 4 * pi * f; n = np.arange(3); straight = -4 + w * (n + .5); better = straight - w**2 / 32 * (2 * n**2 + 2 * n + 1)
        L.append([f, E.tolist(), straight.tolist(), better.tolist()]); print('phi = 1/%d: lowest levels' % q, E.round(5), 'ladder', straight.round(5), 'with correction', better.round(5))
    R['checks']['ladder'] = L
    # 4 mirrors
    s = max(max(abs(bands(p, q).ravel() + bands(p, q)[::-1, ::-1].ravel()).max(), abs(bands(p, q) - bands(q - p, q)).max()) for p, q in ((1, 3), (2, 7), (3, 11), (5, 12)))
    R['checks']['mirrors'] = s; print('mirrors eps -> -eps and phi -> 1 - phi: %.1e' % s)
    # total width
    G = 0.915965594177219; R['limit'] = 32 * G / pi
    for p, q in ((1, 3), (2, 5), (3, 8), (5, 13), (8, 21), (13, 34), (21, 55), (34, 89), (55, 144), (89, 233), (144, 377)): b = bands(p, q); W = float((b[:, 1] - b[:, 0]).sum()); R['width'].append([p, q, W])
    print('q x width:', [round(q * W, 3) for _, q, W in R['width']], 'limit %.4f' % R['limit'])
    # the polynomial of the bands, the thin bands of the ladder, the middle of the picture
    R['poly'] = []; E = np.linspace(-3.3, 3.3, 265)
    for p, q in ((1, 3), (2, 5)): x, y = rng.uniform(0, 7, 2); H = -chain(p, q, x, y); R['poly'].append([p, q, E.round(5).tolist(), [float(np.linalg.det(H - e * np.eye(q)).real + 2 * np.cos(q * x) + 2 * np.cos(q * y)) for e in E]])
    R['thin'] = [[q, float(np.diff(bands(1, q)[0])[0])] for q in range(3, 23)]; s = np.polyfit(*np.array([[q, np.log(w)] for q, w in R['thin'] if 10 <= q <= 20]).T, 1)[0]; R['slope'] = [float(s), -4 * G / pi]
    print('lowest band for phi = 1/q: width falls like exp(%.3f q); tunnelling through one hill: %.3f' % tuple(R['slope']))
    R['middle'] = max(float(b[q // 2, 0] - b[q // 2 - 1, 1]) for q in range(2, QBIG, 2) for p in range(1, q) if gcd(p, q) == 1 for b in [bands(p, q)]); print('even q up to %d: the two bands in the middle touch, largest opening %.1e' % (QBIG - 1, R['middle']))
    b = bands(333, 1000); w = b[1:, 0] - b[:-1, 1]; R['near'] = [[int(i) + 1, float(b[i, 1]), float(b[i + 1, 0])] for i in sorted(np.argsort(w)[-2:])]
    print('phi = 333/1000, the two widest gaps:', ', '.join('%d bands under %.3f ... %.3f' % tuple(x) for x in R['near']))
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
