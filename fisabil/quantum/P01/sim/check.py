"""check.py OUT.json : the ten answers of the first problem session, checked by programs that do not use the formulas of the solutions.
   1  cooling        a qubit in the middle of 300 gas atoms: energy goes from one to the other in collisions drawn by lot; we count how often the qubit is up (no Boltzmann factor).
                     For the cold chip the up state is too rare to be counted, so the ways to share the energy are counted instead
   2  pulse          Schrödinger's equation of the qubit in the oscillating field itself, 6 GHz and all, in steps of one picosecond (no rotating frame, no Rabi formula)
   3  preparation    the same equation with a pulse of 5.12 ns
   4  repeats        900 measurements, repeated 20 000 times: how much do the 20 000 results differ?
   5  fault          the wave equation of the photonic chip (Lecture 2) with a marker on one way: the three components and the length
   6  readout        every reading with its noise, every fall of the qubit, drawn by lot
   7  splitter       the wave equation again, with a first splitter 90 : 10 and the phase changed step by step
   8  two gates      S, then H, on 2000 states drawn by lot; the rotation is found from where the points went
   9  electron       Schrödinger's equation of one electron in front of two equal wells, on a grid
  10  measurement    a state is measured again and again in directions that turn, every outcome drawn by lot
Everything is drawn with fixed seeds, so that a second run gives the same numbers."""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'Q02', 'sim'))
from sphere import yes, Q                                                     # the wave equation of the photonic chip: settings of the three measurements

h, kB = 6.62607015e-34, 1.380649e-23
R = {}; t0 = time.time()


def cooling():
    """collisions: two partners put their energy together and share it again by lot; the qubit can only take all of hf or give it back"""
    rng = np.random.default_rng(1); n = 300; out = []
    for x in (.2, .5, 1., 1.5, 2., 2.5, 3., 4., 5.):                          # hf divided by the average energy that one degree of freedom pair of the gas has
        E = np.ones(n); up = 0; c = 0; M = 1500000                             # energies of the atoms in units of that average: they start equal and mix by themselves
        a = rng.integers(0, n, M); b = (a + rng.integers(1, n, M)) % n; u = rng.random(M); g = rng.integers(0, n, M); E = E.tolist(); a, b, u, g = a.tolist(), b.tolist(), u.tolist(), g.tolist()
        for i in range(M):
            s = E[a[i]] + E[b[i]]; E[a[i]] = u[i] * s; E[b[i]] = s - E[a[i]]
            j = g[i]
            if up: E[j] += x; up = 0
            elif E[j] >= x: E[j] -= x; up = 1
            if i > 20000: c += up
        T = (sum(E) + up * x) / n                                              # the temperature is read from the gas itself, not put in
        out.append([x / T, c / (M - 20001)])
    # sharing the energy: number of ways for N atoms (volume in the space of energies) with and without hf in the qubit
    def share(T, N=10 ** 7): Etot = N * kB * T; r = math.exp((N - 1) * math.log1p(-h * 6e9 / Etot)); return r / (1 + r)
    return {'mc': out, 'room': share(300.), 'chip': share(.015)}


def lab(fR, f, t, phase=0., f0=6e9, dt=1e-12, start=(1, 0), every=0):
    """iħ dψ/dt = Hψ with H/h = f0 |1><1| + fR cos(2πft + phase) X, as it stands in the laboratory; exact step for the field in the middle of the interval"""
    n = int(round(t / dt)); dt = t / n; psi = np.array(start, complex); path = []
    for k in range(n):
        c = fR * math.cos(2 * math.pi * f * (k + .5) * dt + phase); w = math.hypot(c, f0 / 2); a = 2 * math.pi * w * dt; s = -1j * math.sin(a) / w; g = np.exp(-1j * math.pi * f0 * dt)
        p0, p1 = psi; q = math.cos(a); psi = g * np.array([(q - s * f0 / 2) * p0 + s * c * p1, s * c * p0 + (q + s * f0 / 2) * p1])
        if every and (k + 1) % every == 0: path.append([(k + 1) * dt, *bloch(psi, f0, (k + 1) * dt)])
    return psi, path


def bloch(psi, f=0., t=0.):
    a, b = psi; b = b * np.exp(2j * math.pi * f * t); z = 2 * np.conj(a) * b; return [float(z.real), float(z.imag), float(abs(a) ** 2 - abs(b) ** 2)]


def pulse():
    ph = [2 * math.pi * k / 8 for k in range(8)]; P = lambda t, f: float(np.mean([abs(lab(20e6, f, t, p)[0][1]) ** 2 for p in ph]))      # average over the phase that the wave has when it arrives
    o = {'half': P(25e-9, 6e9), 'long': 1 - P(25.25e-9, 6e9), 'ten': P(252.5e-9, 6e9)}      # ten pulses bring the point back to 0: the error is the probability of 1
    o['curve'] = [[t * 1e9, b] for t, *_, b in lab(20e6, 6e9, 60e-9, 0, every=500)[1]]; o['off'] = [[t * 1e9, b] for t, *_, b in lab(20e6, 6.02e9, 60e-9, 0, every=500)[1]]
    o['offmax'] = max((1 - b) / 2 for _, b in o['off']); return o


def prepare():
    """the wave comes a quarter of a period later, so the axis is y"""
    psi, path = lab(20e6, 6e9, 25e-9 * math.degrees(math.acos(.8)) / 180, -math.pi / 2, every=64); r = bloch(psi, 6e9, 25e-9 * math.degrees(math.acos(.8)) / 180); return {'r': r, 'p0': (1 + r[2]) / 2, 'px': (1 + r[0]) / 2, 'path': path}


def repeats():
    rng = np.random.default_rng(4); o = {}
    for n in (100, 225, 400, 900, 2500, 10000): o[n] = float(np.std(rng.binomial(1, .9, (2000, n)).mean(1) if n < 1000 else np.concatenate([(rng.random((200, n)) < .9).mean(1) for _ in range(10)])))
    s = np.concatenate([(rng.random((2000, 900)) < .9).mean(1) for _ in range(10)]); return {'std': o, 'std900': float(s.std()), 'hist': np.histogram(s * 900, bins=np.arange(782.5, 838, 2))[0].tolist(), 'runs': (rng.random((6, 900)) < .9).cumsum(1)[:, 9::10].tolist()}


def fault():
    A = math.acos(math.sqrt(.9)); F = -math.pi / 2; mark = math.acos(.8)
    r = lambda m: [2 * yes((A, F, m, *Q[q]))[0] - 1 for q in 'xyz']; a, b = r(0.), r(mark); return {'clean': a, 'marked': b, 'length': float(np.linalg.norm(b))}


def readout():
    rng = np.random.default_rng(6); S, M = 1000000, 200; e = np.zeros(M); q = np.zeros(M); B = 20000
    for _ in range(S // B):
        fall = rng.exponential(7600., B); k = np.arange(M) + .5; good = rng.normal(0, 3, (B, M)).astype(np.float32).cumsum(1); sig = np.where(k[None] < fall[:, None], -1, 1).cumsum(1)
        e += (good + sig > 0).sum(0); q += (good - np.arange(1, M + 1) > 0).sum(0)
    one = rng.normal(0, 3, (3, 100)) - 1; return {'error': (e / S).tolist(), 'noise': (q / S).tolist(), 'shots': S, 'three': np.round(one, 2).tolist()}


def splitter():
    A = math.acos(math.sqrt(.9)); f = np.linspace(0, 2 * math.pi, 17); p = [yes((A, x - math.pi, 0., 0., math.pi / 4))[0] for x in f]; return {'phi': f.tolist(), 'p': p, 'V': (max(p) - min(p)) / (max(p) + min(p)), 'K': 2 * yes((A, 0., 0., 0., 0.))[0] - 1}


def gates():
    rng = np.random.default_rng(8); v = rng.normal(size=(2000, 2, 2)); v = v[..., 0] + 1j * v[..., 1]; v /= np.linalg.norm(v, axis=1)[:, None]
    S, H = np.diag([1, 1j]), np.array([[1, 1], [1, -1]]) / math.sqrt(2); b = lambda w: np.array([bloch(p) for p in w])
    def rot(U): Rm = np.linalg.lstsq(b(v), b(v @ U.T), rcond=None)[0].T; w, e = np.linalg.eig(Rm); n = e[:, np.argmin(abs(w - 1))].real; return Rm, float(np.degrees(np.arccos(np.clip((np.trace(Rm) - 1) / 2, -1, 1)))), n / n[0] / math.sqrt(3)
    a, b2 = rot(H @ S), rot(S @ H); seen = {tuple(np.round(np.eye(3)).astype(int).ravel())}; new = list(seen); gen = [rot(S)[0], rot(H)[0]]
    while new: new = [k for k in {tuple(np.round(g @ np.array(m).reshape(3, 3)).astype(int).ravel()) for m in new for g in gen} if k not in seen]; seen |= set(new)
    return {'angle': a[1], 'axis': a[2].tolist(), 'back': b2[1], 'axis_back': b2[2].tolist(), 'group': len(seen)}


def electron():
    """two equal wells on a line (ħ = m = 1), lowest two states; then the electron that sits in the left well when the right one is not there"""
    n = 3000; x = np.linspace(-9, 9, n); d = x[1] - x[0]; well = lambda c: -4. / np.cosh((x - c) / .7) ** 2
    from scipy.linalg import eigh_tridiagonal
    def low(V, k): e, v = eigh_tridiagonal(1 / d ** 2 + V, np.full(n - 1, -.5 / d ** 2), select='i', select_range=(0, k - 1)); return e, v
    e, v = low(well(-1.9) + well(1.9), 2); g = low(well(-1.9), 1)[1][:, 0]; p = (v.T @ g) ** 2; s = p.sum(); H = lambda f: np.array([(f @ v[:, k]) * e[k] for k in (0, 1)])
    t = (e[1] - e[0]) / 2; mean = float(p @ e / s); left = [float((v[x < 0, k] ** 2).sum()) for k in (0, 1)]
    return {'p': (p / s).tolist(), 'inside': float(s), 'energies': [2 + (e[0] - e.mean()) / t, 2 + (e[1] - e.mean()) / t], 'mean': 2 + (mean - e.mean()) / t, 'left': left, 'x': x[::25].tolist(), 'v': [(v[::25, k] * np.sign(v[np.argmax(abs(v[:n // 2, k])), k]) / math.sqrt(d)).tolist() for k in (0, 1)], 'V': (well(-1.9) + well(1.9))[::25].tolist(), 'g': (abs(g[::25]) / math.sqrt(d)).tolist(), 'e': e.tolist()}


def steer():
    rng = np.random.default_rng(10); T = 200000; o = {}
    for N in (1, 2, 3, 5, 10, 20, 50, 100):
        psi = np.tile(np.array([1., 0.]), (T, 1)); ok = np.ones(T, bool)
        for k in range(1, N + 1):
            a = math.pi * k / N / 2; n = np.array([math.cos(a), math.sin(a)]); y = rng.random(T) < (psi @ n) ** 2; psi = np.where(y[:, None], n, [-n[1], n[0]]); ok &= y
        o[N] = float(ok.mean())
    return o


if __name__ == '__main__':
    for f in (cooling, pulse, prepare, repeats, fault, readout, splitter, gates, electron, steer):
        t = time.time(); R[f.__name__] = f(); print(f.__name__, round(time.time() - t, 1), 's', {k: v for k, v in R[f.__name__].items() if not isinstance(v, (list, dict)) or len(str(v)) < 200}, flush=True)
    c = R['cooling']['mc']; r = R['readout']['error']; S = R['steer']
    table = {1: [5e-9, R['cooling']['chip']], 2: [2.5e-4, R['pulse']['long']], 3: [[.6, 0, .8], R['prepare']['r']], 4: [.01, R['repeats']['std900']], 5: [.93, R['fault']['length']], 6: [.0067, r[80]], 7: [.6, R['splitter']['V']],
             8: [120, R['gates']['angle']], 9: [[.5, .5], R['electron']['p']], 10: [[.25, .78, .98], [S[2], S[10], S[100]]]}
    R['table'] = table; print(json.dumps(table)); print('collisions: slope of ln(P1/P0) against hf/kT', np.polyfit([a for a, _ in c], [math.log(p / (1 - p)) for _, p in c], 1).round(3))
    best = int(np.argmin(np.convolve(r, np.ones(9) / 9, 'valid')) + 5); print('shortest error near', best, 'ns', min(r)); R['readout']['best'] = best; print('total', round(time.time() - t0), 's')
    assert abs(table[1][1] / 4.6e-9 - 1) < .01 and abs(R['pulse']['long'] - 2.47e-4) < 4e-5 and np.allclose(table[3][1], [.6, 0, .8], atol=.004) and abs(table[4][1] - .01) < 2e-4 and abs(table[5][1] - .933) < .003
    assert abs(r[80] - .0067) < 3e-4 and abs(table[7][1] - .6) < .005 and abs(table[8][1] - 120) < 1e-6 and R['gates']['group'] == 24 and abs(table[9][1][0] - .5) < .02 and abs(S[10] - .7805) < .004 and abs(S[100] - .9756) < .002
    json.dump(R, open(sys.argv[1], 'w'))
