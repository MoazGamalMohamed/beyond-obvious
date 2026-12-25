"""ring.py: a superconducting ring, time-dependent Ginzburg-Landau equation (lengths in units of the coherence length xi, |psi| = 1 at rest)

   d psi/d tau = (d/dx - i kA)^2 psi + [1 - h(x, tau)] psi - |psi|^2 psi + tiny noise,     kA = (2 pi/L) Phi/Phi_0,  Phi_0 = h/2e

ramp   the flux Phi grows slowly; n (the winding number of psi around the ring) is counted at every step.
       Linear stability of the state with Q = 2 pi n/L - kA gives the largest |Q| that can live: Q_c^2 = 1/3 + (2 pi/L)^2/6
heat   no flux, one turn of psi is trapped (n = 1) and carries a current for ever; then a small spot is heated (h grows)
       until |psi| touches zero there: n drops to 0 at that instant, and the current dies
   python ring.py OUT.json
"""
import sys, json, numpy as np
dt = .02


def ring(L_, N_):
    """circumference L, N points"""
    global L, N, x, k
    L, N = L_, N_; x = np.arange(N) * L / N; k = 2 * np.pi * np.fft.fftfreq(N, L / N)


count = lambda p: np.angle(np.roll(p, -1) / p).sum() / (2 * np.pi)
current = lambda p, kA: float((p.conj() * (np.fft.ifft(1j * (k - kA) * np.fft.fft(p)))).imag.mean())


def step(p, kA, h, r, eps=1e-5):
    """half step of the local part (exact for constant phase), full step of the kinetic part (exact), half step of the local part"""
    g = 1 - h; loc = lambda p: p * np.sqrt(np.where(abs(g) > 1e-9, g, 1e-9) / (abs(p)**2 + (np.where(abs(g) > 1e-9, g, 1e-9) - abs(p)**2) * np.exp(-g * dt)))
    p = loc(p); p = np.fft.ifft(np.exp(-(k - kA)**2 * dt) * np.fft.fft(p)); p = loc(p)
    return p + eps * np.sqrt(dt) * (r.standard_normal(N) + 1j * r.standard_normal(N))


if __name__ == '__main__':
    out = {}; r = np.random.default_rng(1); Qcrit = lambda: np.sqrt(1 / 3 + (2 * np.pi / L)**2 / 6)
    # stability: a small wave on top of the state n = 0 at flux f grows or dies; its rate against the formula
    ring(12., 120); k1 = 2 * np.pi / L; fs = np.round(np.arange(.9, 1.4001, .05), 3); got, exact = [], []
    for f in fs:
        kA = k1 * f; A = np.sqrt(1 - kA * kA); p = A * (1 + 1e-6 * np.exp(1j * k1 * x)); d = []
        for i in range(1501):
            if i in (500, 1500): c = np.fft.fft(p) / N; d.append(np.hypot(abs(c[1]), abs(c[-1])))
            p = step(p, kA, 0., r, 0.)
        got.append(float(np.log(d[1] / d[0]) / (1000 * dt))); exact.append(float(-(k1**2 + A * A) + np.sqrt(4 * kA * kA * k1 * k1 + A**4)))
    fc = Qcrit() * L / (2 * np.pi); f0 = float(np.interp(0, got, fs)); print('growth rate: counted - formula, largest', max(abs(np.array(got) - exact)), ' limit of stability: formula %.4f, simulation %.4f' % (fc, f0))
    out['growth'] = dict(L=L, flux=fs.tolist(), rate=got, exact=exact, fc=fc)
    # slow ramp of the flux
    p = np.ones(N, complex); T = 4000.; steps = int(T / dt); rec = dict(flux=[], n=[], J=[], amin=[]); slips = []; n0 = 0; top = 5.
    for i in range(steps):
        f = top * i / steps; kA = 2 * np.pi / L * f; p = step(p, kA, 0., r, 1e-3)
        if i % 25 == 0:
            n = round(count(p))
            if n != n0: slips.append(f); n0 = n
            if i % 500 == 0: rec['flux'].append(round(f, 4)); rec['n'].append(n); rec['J'].append(round(current(p, kA), 5)); rec['amin'].append(round(float(abs(p).min()), 5))
    out['ramp'] = dict(rec, L=L, slips=slips, fc=fc); print('slow ramp: flux beyond n at every slip', [round(s - j, 3) for j, s in enumerate(slips)], ' formula %.3f' % fc)
    # heated spot
    ring(20., 200)
    n = 1; Q = 2 * np.pi / L; p = np.sqrt(1 - Q * Q) * np.exp(1j * Q * x); b = 1.2; d = np.minimum(abs(x - L / 2), L - abs(x - L / 2)); T1, T2, T3 = 20., 100., 60.; fr = []; slip = None
    for i in range(int((T1 + T2 + T3) / dt)):
        tau = i * dt; h0 = 0 if tau < T1 else 3.2 * (tau - T1) / T2 if tau < T1 + T2 else 3.2 * max(0, 1 - (tau - T1 - T2) / 15); h = h0 * np.exp(-d**2 / (2 * b * b))
        p = step(p, 0., h, r); c = round(count(p))
        if c != n: slip = tau; hs = h0; am = float(abs(p).min()); print('slip at tau %.2f, heat %.2f, n %d -> %d, |psi| at the weakest point %.4f, at x = %.2f' % (tau, h0, n, c, am, x[abs(p).argmin()])); n = c
        if i % 25 == 0: fr.append(dict(tau=round(tau, 2), h=round(float(h0), 3), n=n, J=round(current(p, 0.), 5), re=np.round(p.real, 3).tolist(), im=np.round(p.imag, 3).tolist(), amin=round(float(abs(p).min()), 4)))
    print('current before %.4f (formula Q(1-Q^2) = %.4f), after %.1e' % (fr[30]['J'], Q * (1 - Q * Q), fr[-1]['J'])); out['heat'] = dict(L=L, frames=fr, slip=slip)
    json.dump(out, open(sys.argv[1], 'w')); print(len(fr), 'frames')
