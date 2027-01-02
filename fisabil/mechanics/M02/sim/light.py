"""light.py OUT.json : a beam of waves crosses from air into water. The program solves only the wave equation u_tt = c(z)^2 (u_xx + u_zz), step by step in time.
It knows nothing about rays, about least time or about the law of refraction. The direction of the beam in water is measured from the finished waves and compared with
(1) the law sin(a1)/c1 = sin(a2)/c2 and (2) the crossing point of least time between two points on the measured beam."""
import base64, json, sys
import numpy as np

C1, C2, N = 1.0, 1 / 1.33, 14                                  # speed in air (unit), in water; grid points per wavelength in air (unit of length = this wavelength)
h = 1 / N; W, Z = 44, 32; nx, nz = W * N, Z * N; x = np.arange(nx) * h; z = np.arange(nz) * h; zi = Z / 2       # z downwards, the surface of the water at z = Z/2


def waves(a1, w0=3.2):
    """complex amplitude of the steady beam that meets the surface at the angle a1 from the perpendicular"""
    c = np.where(z < zi, C1, C2)[:, None] * np.ones(nx); dt = .6 * h; om = 2 * np.pi; k = (c * dt / h) ** 2; d = 14.; xs, zs = 17 - d * np.sin(a1), zi - d * np.cos(a1); X, Zg = np.meshgrid(x, z)
    edge = np.minimum.reduce([X, Zg, W - X, Z - Zg]); damp = 1 - .16 * np.clip(1 - edge / 2.5, 0, 1) ** 2
    l = (X - xs) * np.sin(a1) + (Zg - zs) * np.cos(a1); t_ = (X - xs) * np.cos(a1) - (Zg - zs) * np.sin(a1); src = np.exp(-(l / .25) ** 2 - (t_ / w0) ** 2); ph = 2 * np.pi * l
    u = np.zeros((nz, nx)); v = u.copy(); A = np.zeros((nz, nx), complex); per = round(1 / dt); dt = 1 / per; k = (c * dt / h) ** 2; T = 62 * per
    for i in range(T):
        L = np.zeros_like(u); L[1:-1, 1:-1] = u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]
        r = min(1, i * dt / 4); w = (2 * u - v + k * L + dt * dt * 40 * r * src * np.cos(ph - om * i * dt)) * damp; v = u * damp; u = w
        if i >= T - 2 * per: A += u * np.exp(1j * om * (i + 1) * dt) / per
    return A


def heading(A, zone):
    """direction in which the waves run inside a zone: from the change of their phase along x and along z (no beam shape is assumed)"""
    j = (z > zone[0]) & (z < zone[1]); g0, g1 = np.gradient(A, h); w = np.abs(A) ** 2 > .4 * (np.abs(A[j]) ** 2).max(); w[~j] = False; return np.arctan2((A.conj() * g1).imag[w].sum(), (A.conj() * g0).imag[w].sum())


def centre(A, zone):
    """a straight line through the middle of the beam in water"""
    rows = [j for j in range(nz) if zone[0] < z[j] < zone[1]]; I = np.abs(A) ** 2; return np.polyfit(z[rows], [(I[j] * x).sum() / I[j].sum() for j in rows], 1)


if __name__ == '__main__':
    out = dict(c1=C1, c2=C2, runs=[])
    for deg in map(float, sys.argv[2].split(',')) if len(sys.argv) > 2 else (20., 35., 50.):
        A = waves(np.radians(deg)); a1, a2, p2 = heading(A, (zi - 9, zi - 6)), heading(A, (zi + 3, zi + 11)), centre(A, (zi + 3, zi + 11)); q = np.radians(deg); P, Q = (17 - 14 * np.sin(q), 14 * np.cos(q)), (np.polyval(p2, zi + 10), 10.); xs = np.linspace(P[0], Q[0], 20001)
        t = np.hypot(xs - P[0], P[1]) / C1 + np.hypot(Q[0] - xs, Q[1]) / C2; xm = xs[t.argmin()]; xb = np.polyval(p2, zi)
        r = dict(set=deg, a1=float(np.degrees(a1)), a2=float(np.degrees(a2)), law=float(np.degrees(np.arcsin(np.sin(a1) * C2 / C1))), cross=float(xb), least=float(xm), w10=float(Q[0])); out['runs'].append(r); print({k: round(v, 2) for k, v in r.items()}, 'sin ratio %.3f (1.33)' % (np.sin(a1) / np.sin(a2)))
        assert abs(r['a2'] - r['law']) < .8 and abs(xb - xm) < .5
        if deg == 50. or len(out['runs']) == 1:
            S = 2; B = A[::S, ::S]; m = np.abs(B).max(); e = lambda q: base64.b64encode(np.clip(q / m * 127, -127, 127).astype(np.int8).tobytes()).decode(); out['field'] = dict(w=B.shape[1], h=B.shape[0], W=W, Z=Z, re=e(B.real), im=e(B.imag), a=r)
    json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
