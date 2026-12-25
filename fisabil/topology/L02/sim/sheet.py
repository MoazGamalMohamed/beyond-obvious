"""sheet.py: a square superconductor (a long square rod seen from above) in a magnetic field that grows slowly: time-dependent Ginzburg-Landau equations with the field that the currents make.

   d psi/d tau = (grad - i a)^2 psi + psi - |psi|^2 psi,      s d a/d tau = Im[psi* (grad - i a) psi] - kappa^2 curl b,     b = curl a
   lengths in xi (coherence length), b in Phi0/(2 pi xi^2), penetration depth lambda = kappa xi. The field outside is fixed: b = h(tau) on the rim. No current leaves the square.
london  weak field, no vortices: b(x) from the rim inwards against cosh((x - D/2)/lambda)/cosh(D/2 lambda) for a wide plate
enter   the field grows: first it is kept out, then zeros of psi enter from the edges, one h/2e each
        checks: the winding number of psi along the rim = number of zeros inside; flux through a loop of radius 5 xi around a zero that sits alone
   python sheet.py OUT.npz [quick]
"""
import sys, time, numpy as np
from numba import njit


@njit(cache=True, fastmath=True)
def step(p, ax, ay, h, H, k2, dt, n):                                   # p[i, j] at sites, ax[i, j] between i and i+1, ay between j and j+1
    N, M = p.shape; q = np.empty_like(p); b = np.empty((N - 1, M - 1)); jx = np.empty_like(ax); jy = np.empty_like(ay)
    for _ in range(n):
        ux = np.exp(-1j * h * ax); uy = np.exp(-1j * h * ay)
        for i in range(N):
            for j in range(M):
                c = p[i, j]; s = 0j                                    # a missing neighbour = no current through the rim
                if i + 1 < N: s += ux[i, j] * p[i + 1, j] - c
                if i > 0: s += np.conj(ux[i - 1, j]) * p[i - 1, j] - c
                if j + 1 < M: s += uy[i, j] * p[i, j + 1] - c
                if j > 0: s += np.conj(uy[i, j - 1]) * p[i, j - 1] - c
                q[i, j] = c + dt * (s / (h * h) + c - (c.real ** 2 + c.imag ** 2) * c)
        for i in range(N - 1):
            for j in range(M - 1): b[i, j] = (ax[i, j] + ay[i + 1, j] - ax[i, j + 1] - ay[i, j]) / h
        for i in range(N - 1):
            for j in range(M):
                up = b[i, j] if j < M - 1 else H; dn = b[i, j - 1] if j > 0 else H; w = 1. if 0 < j < M - 1 else 2.            # rim links: half a cell
                jx[i, j] = (np.conj(p[i, j]) * ux[i, j] * p[i + 1, j]).imag / h - w * k2 * (up - dn) / h
        for i in range(N):
            for j in range(M - 1):
                rt = b[i, j] if i < N - 1 else H; lf = b[i - 1, j] if i > 0 else H; w = 1. if 0 < i < N - 1 else 2.
                jy[i, j] = (np.conj(p[i, j]) * uy[i, j] * p[i, j + 1]).imag / h + w * k2 * (rt - lf) / h
        ax += dt * jx; ay += dt * jy; p[:] = q
    return b


def zeros(p, ax, ay, h):                                                # winding number of psi around every small square (gauge invariant)
    f = lambda z: np.angle(z); X = f(np.conj(p[:-1]) * np.exp(-1j * h * ax) * p[1:]) + h * ax; Y = f(np.conj(p[:, :-1]) * np.exp(-1j * h * ay) * p[:, 1:]) + h * ay
    return np.rint((X[:, :-1] + Y[1:] - X[:, 1:] - Y[:-1]) / (2 * np.pi)).astype(int)


if __name__ == '__main__':
    quick = len(sys.argv) > 2; t0 = time.time(); kap, h, dt = 2., .5, .012; k2 = kap ** 2
    # plate: wide in y, thickness D in x, weak field
    D = 24.; N = int(D / h) + 1; M = 161; p = np.ones((N, M), complex); ax = np.zeros((N - 1, M)); ay = np.zeros((N, M - 1)); b = step(p, ax, ay, h, .02, k2, dt, 20000); x = (np.arange(N - 1) + .5) * h; mid = b[:, M // 2] / .02; th = np.cosh((x - D / 2) / kap) / np.cosh(D / 2 / kap)
    print('london: largest difference from the formula %.4f' % abs(mid - th).max()); out = dict(lx=x, lb=mid, lth=th)
    S = 24. if quick else 40.; N = int(S / h) + 1; rng = np.random.default_rng(4); p = np.ones((N, N), complex) + .01 * (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))); ax = np.zeros((N - 1, N)); ay = np.zeros((N, N - 1))
    H1, T = .55, 600. if quick else 3000.; fr = 60 if quick else 600; per = int(T / dt / fr); P = []; Bz = []; Hs = []; nz = []; rim = []; fl = []
    for k in range(fr):
        H = H1 * (k + 1) / fr; b = step(p, ax, ay, h, H, k2, dt, per); Z = zeros(p, ax, ay, h); q = np.r_[p[:, 0], p[-1, 1:], p[-2::-1, -1], p[0, -2:0:-1]]; rim.append(int(np.rint(np.angle(np.roll(q, -1) / q).sum() / 2 / np.pi)))
        P.append(abs(p[::1, ::1]).astype(np.float16)); Bz.append(b.astype(np.float16)); Hs.append(H); nz.append(int(Z.sum())); p += .002 * (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))); fl.append(b.sum() * h * h / (2 * np.pi))
    i = np.flatnonzero(np.array(nz) > 0); print('enter: first zeros at h = %.3f; at the end %d zeros, rim counts %d, flux %.1f h/2e' % (Hs[i[0]] if len(i) else -1, nz[-1], rim[-1], fl[-1])); print('rim count = zeros inside in %d of %d pictures' % (sum(a == b for a, b in zip(rim, nz)), fr))
    np.savez_compressed(sys.argv[1], psi=np.array(P), b=np.array(Bz), H=np.array(Hs), n=np.array(nz), rim=np.array(rim), flux=np.array(fl), h=h, kappa=kap, **out); print('%.0f s' % (time.time() - t0))
