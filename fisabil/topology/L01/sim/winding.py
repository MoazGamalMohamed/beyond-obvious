"""winding.py: the winding number W of closed curves z(t) in the plane, three independent experiments.

W is always counted without any formula: put many points on the curve, add the small turns of the arrow, divide by 2 pi.
  noise   circle + random smooth noise of strength sigma: the area A drifts, W does not, until curves begin to reach the origin
  shift   z = m + exp(i t): counted W, and the integral of dphi/dt, against the formula W = 1/2 + sgn(1 - m^2)/2
  poly    p(R exp(i t)) for p(z) = z^3 + z + 1: W against R, jumps exactly at the distance of every root
   python winding.py OUT.json
"""
import sys, json, numpy as np


def W_count(z):
    """sum of the small turns; exact integer for every closed list of points, equal to W when no single turn reaches pi"""
    return np.angle(np.roll(z, -1, -1) / z).sum(-1) / (2 * np.pi)


def area(z):
    """signed area of the polygon"""
    n = np.roll(z, -1, -1); return .5 * (z.real * n.imag - z.imag * n.real).sum(-1)


def noise(sig, M, curves, N=360, seed=0):
    """z = e^{it} + sigma sum_{n=-M}^{M} c_n e^{int}/sqrt(2M+1), c_n independent complex normal numbers of mean square 1, so <|dz|^2> = sigma^2; N points on every curve"""
    r = np.random.default_rng(seed); t = np.arange(N) * 2 * np.pi / N; n = np.arange(-M, M + 1); F = np.exp(1j * np.outer(n, t)).astype(np.complex64); out = []
    for k in range(0, curves, 5000):
        c = (r.standard_normal((min(5000, curves - k), len(n))) + 1j * r.standard_normal((min(5000, curves - k), len(n)))) / np.sqrt(2)
        z = np.exp(1j * t).astype(np.complex64) + sig / np.sqrt(len(n)) * (c.astype(np.complex64) @ F); w = W_count(z); out.append((w, area(z) / np.pi, abs(z).min(-1)))
    return [np.concatenate(o) for o in zip(*out)]


if __name__ == '__main__':
    R = {}; C = 20000; sg = np.round(np.arange(0, 1.0001, .05), 3)
    rows = {k: [] for k in ('sigma', 'P1', 'P1shift', 'P1shift_theory', 'Astd', 'Astd_theory', 'Amean', 'notint')}
    for s in sg:
        M = 6; w, A, g = noise(s, M, C, seed=int(s * 1000)); s1 = s / np.sqrt(2 * M + 1); n = np.arange(-M, M + 1)
        w0, _, _ = noise(s, 0, C, N=1440, seed=int(s * 1000) + 7)
        rows['sigma'].append(float(s)); rows['P1'].append(float((np.rint(w) == 1).mean())); rows['notint'].append(float(abs(w - np.rint(w)).max()))
        rows['P1shift'].append(float((np.rint(w0) == 1).mean())); rows['P1shift_theory'].append(float(1 - np.exp(-1 / s**2)) if s else 1.)
        rows['Astd'].append(float(A.std())); rows['Astd_theory'].append(float(np.sqrt(2 * s1**2 + s1**4 * (n**2).sum()))); rows['Amean'].append(float(A.mean()))
    R['noise'] = rows
    print('sigma  P(W=1)  one-mode P: counted, exact   area spread: counted, exact')
    for k in range(0, 21, 2): print(*(f"{rows[q][k]:.4f}" for q in ('sigma', 'P1', 'P1shift', 'P1shift_theory', 'Astd', 'Astd_theory')))
    print('largest distance of any counted W from a whole number', max(rows['notint']))
    # shifted circle
    N = 4000; t = (np.arange(N) + .5) * 2 * np.pi / N; ms = np.round(np.arange(-2, 2.0001, .1), 3); wc, wi = [], []
    for m in ms:
        z = m + np.exp(1j * t); f = (1 + m * np.cos(t)) / (1 + m * m + 2 * m * np.cos(t)); wi.append(float(f.mean()))
        wc.append(float(W_count(z)) if abs(abs(m) - 1) > 1e-9 else None)
    th = .5 + .5 * np.sign(1 - ms**2); R['shift'] = dict(m=ms.tolist(), counted=wc, integral=wi, theory=th.tolist())
    e = [abs(c - h) for c, h in zip(wc, th) if c is not None]; print('shift: counted minus formula', max(e), ' integral minus formula', max(abs(i - h) for i, h, m in zip(wi, th, ms) if abs(abs(m) - 1) > .05), ' at m=1 the integral gives', wi[list(ms).index(1.)])
    # polynomial
    p = lambda z: z**3 + z + 1; Rr = np.arange(.05, 2.0001, .01); wp = [float(W_count(p(r * np.exp(1j * t)))) for r in Rr]; roots = np.roots([1, 0, 1, 1]); jumps = [float(Rr[i] - .005) for i in range(1, len(Rr)) if round(wp[i]) != round(wp[i - 1])]
    lo = sorted(set(np.round(abs(roots), 6))); ref = []
    for J in jumps:                                     # bisection of every jump
        a, b = J - .02, J + .02; wa = round(float(W_count(p(a * np.exp(1j * t)))))
        for _ in range(40):
            c = (a + b) / 2; a, b = (c, b) if round(float(W_count(p(c * np.exp(1j * t))))) == wa else (a, c)
        ref.append(a)
    R['poly'] = dict(R=Rr.tolist(), W=[round(x) for x in wp], roots=[[float(z.real), float(z.imag)] for z in roots], jumps=ref); print('poly: roots at distance', lo, ' W jumps at', np.round(ref, 6), ' values', sorted(set(round(x) for x in wp)))
    json.dump(R, open(sys.argv[1], 'w'))
