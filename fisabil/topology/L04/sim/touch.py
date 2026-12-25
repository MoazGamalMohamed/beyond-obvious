"""touch.py OUT : an integer that guards the touching point, measured the way it was measured in 2014 (Lecture 4; Nature 515, 241).
Two levels with the energy H = -(hbar/2) h.sigma. The knobs are the three components of h; the levels touch at h = 0. The knobs run over a sphere of radius h_r whose middle is moved up by h_0:
   h = ( h_r sin(a) cos(b), h_r sin(a) sin(b), h_0 + h_r cos(a) )
  count   the arrow h/|h| on this sphere: signed area of its triangles / 4 pi = number of coverings Q of the ball
  ramp    the experiment: the circuit starts in its lower level at a = 0, then a grows to pi during the time T (600 ns, h_r/2 pi = 10 MHz). The Schroedinger equation is solved step by step.
          The arrow of the state lags to the side: m_y is recorded, and C = int (h_r sin(a) m_y / 2) (da/v), v = pi/T (Gritsev and Polkovnikov, PNAS 109, 6457 (2012)). For T without end C = Q.
  slow    the same at one h_0 inside and one outside for longer and longer ramps
  pair    two touching points of opposite sign in another family of knobs, d = (x, y, z^2 - s) with small random additions: searches from many places find them, their integers are counted
          on small spheres round them; s goes down until they meet; after that no place without a gap is left, while the integer on a sphere round both was 0 all the time
Nothing is fitted; the ramp knows no Q."""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/touch'; quick = 'quick' in sys.argv


def cover(h0, N=60):
    a, b = np.meshgrid(np.linspace(0, np.pi, N + 1), np.linspace(0, 2 * np.pi, 2 * N + 1), indexing='ij'); h = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), h0 + np.cos(a)], -1); m = h / np.linalg.norm(h, axis=-1, keepdims=True)
    f = lambda a, b, c: 2 * np.arctan2((a * np.cross(b, c)).sum(-1), 1 + (a * b).sum(-1) + (b * c).sum(-1) + (c * a).sum(-1)); A, B, C, D = m[:-1, :-1], m[1:, :-1], m[1:, 1:], m[:-1, 1:]; return float((f(A, B, C) + f(A, C, D)).sum() / 4 / np.pi)


def solid(m):                                                                            # number of times the arrows m on a closed grid cover the ball
    m = m / np.linalg.norm(m, axis=-1, keepdims=True); f = lambda a, b, c: 2 * np.arctan2((a * np.cross(b, c)).sum(-1), 1 + (a * b).sum(-1) + (b * c).sum(-1) + (c * a).sum(-1)); A, B, C, D = m[:-1, :-1], m[1:, :-1], m[1:, 1:], m[:-1, 1:]; return float((f(A, B, C) + f(A, C, D)).sum() / 4 / np.pi)
def pair(g, S, e=.12, N=40):
    R = g.normal(size=(3, 3)); R2 = g.normal(size=(3, 3)); d = lambda k, s: np.stack([k[..., 0], k[..., 1], k[..., 2] ** 2 - s], -1) + e * np.sin(k) @ R.T + e * (1 - np.cos(k)) @ R2.T; a, b = np.meshgrid(np.linspace(0, np.pi, N + 1), np.linspace(0, 2 * np.pi, 2 * N + 1), indexing='ij'); u = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1); out = []; X = np.stack(np.meshgrid(*[np.linspace(-1.6, 1.6, 41)] * 3, indexing='ij'), -1)
    for s in S:
        Z = []
        for _ in range(40):                                                             # Newton's method with the derivative taken by differences; it either lands on d = 0 or is thrown away
            k = g.uniform(-1.5, 1.5, 3)
            for _ in range(40):
                f = d(k, s); J = np.array([(d(k + 1e-6 * v, s) - d(k - 1e-6 * v, s)) / 2e-6 for v in np.eye(3)]).T
                if abs(np.linalg.det(J)) < 1e-9: break
                k = k - np.clip(np.linalg.solve(J, f), -.4, .4)
            if np.linalg.norm(d(k, s)) < 1e-11 and np.abs(k).max() < 1.6 and all(np.linalg.norm(k - z) > 1e-6 for z in Z): Z.append(k)
        Z.sort(key=lambda z: -z[2]); r = .3 * np.linalg.norm(Z[0] - Z[1]) if len(Z) == 2 else .1; out.append(dict(s=float(s), points=[z.tolist() for z in Z], Q=[solid(d(z + r * u, s)) for z in Z], all=solid(d(1.6 * u, s)), gap=float(2 * np.linalg.norm(d(X, s), axis=-1).min()) if not Z else 0.))
    return out


def ramp(h0, hr, T, n=6000, keep=0):                                                    # h0 in units of hr, hr as a rate (1/s), b = 0: the field stays in the plane x-z, only m_y shows the turning aside
    dt = T / n; h0 = np.atleast_1d(np.asarray(h0, float)); p = np.zeros((2, len(h0)), complex); up = (h0 + 1) > 0; p[0, up] = 1; p[1, ~up] = 1; C = np.zeros(len(h0)); F = []
    for i in range(n):
        a = np.pi * (i + .5) / n; x, z = hr * np.sin(a) * np.ones(len(h0)), hr * (h0 + np.cos(a)); w = np.hypot(x, z); w = np.maximum(w, 1e-9 * hr); q = w * dt / 4; c, s = np.cos(q), np.sin(q)         # half a step with the field in the middle of the step, then the record, then the other half
        st = lambda p: np.array([c * p[0] + 1j * s * (z * p[0] + x * p[1]) / w, c * p[1] + 1j * s * (x * p[0] - z * p[1]) / w]); p = st(p); o = np.conj(p[0]) * p[1]; my = 2 * o.imag; C += hr * np.sin(a) * my / 2 / (np.pi / T) * np.pi / n
        if keep and i % (n // keep) == 0: F.append([a, *(2 * o.real), *my, *(abs(p[0]) ** 2 - abs(p[1]) ** 2)])
        p = st(p)
    return (C, F) if keep else C


if __name__ == '__main__':
    t0 = time.time(); hr = 2 * np.pi * 10e6; T = 600e-9; out = {}; H = np.linspace(-2, 2, 41 if quick else 161); q = [cover(x) for x in np.linspace(-2, 2, 21) if abs(abs(x) - 1) > 1e-6]; print('coverings on the sphere for h_0/h_r from -2 to 2:', ' '.join('%.3f' % v for v in q))
    C = ramp(H, hr, T); out['ramp'] = dict(h0=H.tolist(), C=C.tolist(), Q=[cover(x) if abs(abs(x) - 1) > 1e-3 else None for x in H]); i = [int(np.argmin(abs(H - v))) for v in (0, .5, 1, 1.5, 2)]; print('ramp of 600 ns: C at h_0/h_r = 0, .5, 1, 1.5, 2:', ' '.join('%.3f' % C[k] for k in i))
    out['slow'] = [[float(t), *map(float, ramp([.5, 1.5], hr, t * 1e-9, n=int(20 * t) + 2000))] for t in ((300, 600, 1200, 2400) if quick else (150, 300, 600, 1200, 2400, 4800, 9600))]; [print('   ramp of %5.0f ns: inside (h_0 = .5 h_r) %.4f, outside (1.5) %.4f' % tuple(r)) for r in out['slow']]
    out['pair'] = pair(np.random.default_rng(4), np.linspace(1, -.6, 9 if quick else 33)); [print('   pair, s = %+.2f: %s; round both %+.3f; smallest gap %.3f' % (r['s'], ', '.join('%+.3f at z = %+.2f' % (q, z[2]) for q, z in zip(r['Q'], r['points'])) or 'no touching point', r['all'], r['gap'])) for r in out['pair'][::1 if quick else 4]]
    _, F = ramp([0., .5, 1.2], hr, T, keep=300); out['path'] = [[float(v) for v in f] for f in F]; json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
