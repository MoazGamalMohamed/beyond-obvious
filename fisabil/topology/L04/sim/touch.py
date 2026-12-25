"""touch.py OUT : an integer that guards the touching point, measured the way it was measured in 2014 (Lecture 4; Nature 515, 241).
Two levels with the energy H = -(hbar/2) h.sigma. The knobs are the three components of h; the levels touch at h = 0. The knobs run over a sphere of radius h_r whose middle is moved up by h_0:
   h = ( h_r sin(a) cos(b), h_r sin(a) sin(b), h_0 + h_r cos(a) )
  count   the arrow h/|h| on this sphere: signed area of its triangles / 4 pi = number of coverings Q of the ball
  ramp    the experiment: the circuit starts in its lower level at a = 0, then a grows to pi during the time T (600 ns, h_r/2 pi = 10 MHz). The Schroedinger equation is solved step by step.
          The arrow of the state lags to the side: m_y is recorded, and C = int (h_r sin(a) m_y / 2) (da/v), v = pi/T (Gritsev and Polkovnikov, PNAS 109, 6457 (2012)). For T without end C = Q.
  slow    the same at one h_0 inside and one outside for longer and longer ramps
Nothing is fitted; the ramp knows no Q."""
import sys, json, time, numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/touch'; quick = 'quick' in sys.argv


def cover(h0, N=60):
    a, b = np.meshgrid(np.linspace(0, np.pi, N + 1), np.linspace(0, 2 * np.pi, 2 * N + 1), indexing='ij'); h = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), h0 + np.cos(a)], -1); m = h / np.linalg.norm(h, axis=-1, keepdims=True)
    f = lambda a, b, c: 2 * np.arctan2((a * np.cross(b, c)).sum(-1), 1 + (a * b).sum(-1) + (b * c).sum(-1) + (c * a).sum(-1)); A, B, C, D = m[:-1, :-1], m[1:, :-1], m[1:, 1:], m[:-1, 1:]; return float((f(A, B, C) + f(A, C, D)).sum() / 4 / np.pi)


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
    _, F = ramp([0., .5, 1.2], hr, T, keep=300); out['path'] = [[float(v) for v in f] for f in F]; json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
