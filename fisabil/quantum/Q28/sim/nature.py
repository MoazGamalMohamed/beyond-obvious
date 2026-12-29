"""nature.py OUT.json [part ...] : simulating nature with quantum gates (Lecture 28).
Every program below knows only a Hamiltonian H and the Schroedinger equation; the laws of the lecture are not in it.
   memory   how many numbers and how many bytes the state of N spins needs
   ising    a chain of spins, H = -J sum Z_j Z_(j+1) - h sum X_j : exact motion (diagonalisation) against the gates CNOT, turn about z, CNOT, turn about x, for m small steps
   steps    the error of the final state against m, for the simple and for the symmetric step, and the number of steps that keeps the error below 0.01 against N
   ions     the experiment of Innsbruck, Science 334, 57 (2011), Fig. 1A: two spins, H = J X X + B (Z1 + Z2), J = 2B, theta = pi/(2 sqrt 2): process fidelity for m = 1 ... 4 steps
   hubbard  two places and two electrons as four qubits (Jordan-Wigner): do the operators anticommute? the energies; the energy read from the turning of the state made with gates
   echo     a chain of 11 spins with an extra field along z runs forward, spin r is flipped, the chain runs backward: how much of spin 1 comes back?
Symbols: N spins, J energy of a pair of neighbours, h strength of the transverse field (B on the board), t time (hbar = 1, time in units of 1/J), m number of steps; in hubbard: J hopping energy (many books call it t), U energy of two electrons on one place.
Fixed seeds: a second run gives the same numbers. Needs numpy. About fifteen seconds."""
import json, sys, time
import numpy as np
RNG = np.random.default_rng
I2, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])


def op(N, d):
    """product of one-qubit matrices d = {place: matrix}, qubit 0 is the leftmost"""
    m = np.eye(1)
    for j in range(N): m = np.kron(m, d.get(j, I2))
    return m
def evo(H):
    e, v = np.linalg.eigh(H); return lambda t: (v * np.exp(-1j * e * t)) @ v.conj().T
def one(v, g, j, N): return np.moveaxis(np.tensordot(g, v.reshape((2,) * N), (1, j)), 0, j).reshape(-1)
def cnot(v, a, b, N):
    w = np.moveaxis(v.reshape((2,) * N).copy(), (a, b), (0, 1)); w[1] = w[1, ::-1].copy(); return np.moveaxis(w, (0, 1), (a, b)).reshape(-1)
rz = lambda a: np.diag([np.exp(-1j * a / 2), np.exp(1j * a / 2)])
rx = lambda a: np.array([[np.cos(a / 2), -1j * np.sin(a / 2)], [-1j * np.sin(a / 2), np.cos(a / 2)]])


def zz(v, N, a):                                                               # exp(-i a Z Z) on every pair of neighbours, from gates
    for j in range(N - 1): v = cnot(one(cnot(v, j, j + 1, N), rz(2 * a), j + 1, N), j, j + 1, N)
    return v
def xs(v, N, a):                                                               # exp(-i a X) on every spin
    for j in range(N): v = one(v, rx(2 * a), j, N)
    return v
def run(v, N, t, n, J=1., h=1., sym=False):
    d = t / n
    for _ in range(n): v = xs(zz(xs(v, N, -h * d / 2), N, -J * d), N, -h * d / 2) if sym else xs(zz(v, N, -J * d), N, -h * d)
    return v
def Hising(N, J=1., h=1.): return -J * sum(op(N, {j: Z, j + 1: Z}) for j in range(N - 1)) - h * sum(op(N, {j: X}) for j in range(N))
def up(N): v = np.zeros(2 ** N, complex); v[0] = 1; return v
def mag(v, N): p = np.abs(v.reshape((2,) * N)) ** 2; return float(np.mean([np.take(p, 0, j).sum() - np.take(p, 1, j).sum() for j in range(N)]))


def memory(): return [[N, 2 ** N, 16 * 2 ** N] for N in (1, 2, 3, 9, 10, 20, 30, 40, 50, 60, 100)]


def ising():
    N = 8; U = evo(Hising(N)); T = 2.; out = {'exact': [[t, mag(U(t) @ up(N), N)] for t in np.linspace(0, T, 81)]}
    for n in (2, 4, 8, 16): out[str(n)] = [[T * k / n, mag(run(up(N), N, T * k / n, k) if k else up(N), N)] for k in range(n + 1)]
    a = .37; v = RNG(1).normal(size=4) + 1j * RNG(2).normal(size=4); out['gate'] = float(np.linalg.norm(zz(v, 2, a) - np.exp(-1j * a * np.diag(np.kron(Z, Z))) * v)); return out


def steps():
    N = 8; t = 1.; w8 = evo(Hising(N))(t) @ up(N); err = lambda n, s: float(np.linalg.norm(run(up(N), N, t, n, sym=s) - w8)); ns = (1, 2, 4, 8, 16, 32, 64, 128)
    A, C = Hising(N, 1, 0), Hising(N, 0, 1); bound = float(np.linalg.norm(A @ C - C @ A, 2) / 2)          # t^2/2n times the size of the commutator, at n = 1, t = 1
    need = []
    for M in range(3, 11):
        w = evo(Hising(M))(1.) @ up(M); r = [M]
        for s in (False, True):
            f = lambda n: np.linalg.norm(run(up(M), M, 1., n, sym=s) - w); lo, hi = 1, 2
            while f(hi) > .01: lo, hi = hi, 2 * hi
            while hi - lo > 1: m = (lo + hi) // 2; lo, hi = (lo, m) if f(m) <= .01 else (m, hi)
            r.append(hi)
        need.append(r)
    return {'simple': [[n, err(n, False)] for n in ns], 'symmetric': [[n, err(n, True)] for n in ns], 'commutator': bound, 'need': need}


def ions():
    th = np.pi / (2 * np.sqrt(2)); XX, ZZ = np.kron(X, X), np.kron(Z, I2) + np.kron(I2, Z); E = evo(XX + ZZ / 2)(th); out = []                 # J = 2B: phases theta and theta/2
    for n in (1, 2, 3, 4): S = evo(XX)(th / n) @ evo(ZZ / 2)(th / n); out.append([n, float(abs(np.trace(E.conj().T @ np.linalg.matrix_power(S, n))) ** 2 / 16)])
    v0 = np.array([0, 0, 0, 1.]); U = evo(XX + ZZ / 2); T = np.linspace(0, 2 * th, 61)
    return {'fidelity': out, 'exact': [[t / th, *(np.abs(U(t) @ v0) ** 2)[[3, 0]].tolist()] for t in T], 'digital': {str(n): [[k / n, *(np.abs(np.linalg.matrix_power(evo(XX)(th / n) @ evo(ZZ / 2)(th / n), k) @ v0) ** 2)[[3, 0]].tolist()] for k in range(2 * n + 1)] for n in (1, 2, 3, 4)}}


def hubbard():
    c = [op(4, {**{k: Z for k in range(j)}, j: np.array([[0, 1], [0, 0]])}) for j in range(4)]; d = [m.T for m in c]                        # left up, left down, right up, right down
    ok = max(np.abs(a @ b.T + b.T @ a - (i == j) * np.eye(16)).max() + np.abs(a @ b + b @ a).max() for i, a in enumerate(c) for j, b in enumerate(c))
    n = [d[j] @ c[j] for j in range(4)]; hop = -sum(d[a] @ c[b] + d[b] @ c[a] for a, b in ((0, 2), (1, 3))); dbl = n[0] @ n[1] + n[2] @ n[3]; tot = np.diag(sum(n)); two = np.where(tot == 2)[0]; out = {'anticommute': float(ok), 'levels': [], 'double': []}
    string = np.abs(hop + .5 * (op(4, {0: X, 1: Z, 2: X}) + op(4, {0: Y, 1: Z, 2: Y}) + op(4, {1: X, 2: Z, 3: X}) + op(4, {1: Y, 2: Z, 3: Y}))).max(); out['string'] = float(string)
    for U in np.linspace(0, 12, 25): e, v = np.linalg.eigh((hop + U * dbl)[np.ix_(two, two)]); out['levels'].append([float(U), *e.tolist()]); out['double'].append([float(U), float((np.abs(v[:, 0]) ** 2 * np.diag(dbl)[two]).sum())])
    # the energy from the turning of the state: gates only, U = 4
    U = 4.; dt = .1; K = 1024; s = np.zeros(16, complex); s[0b1001] = 1; s[0b0110] = -1; s /= np.sqrt(2)                                       # one electron on each place, opposite spins
    parts = [.5 * op(4, {0: X, 1: Z, 2: X}), .5 * op(4, {0: Y, 1: Z, 2: Y}), .5 * op(4, {1: X, 2: Z, 3: X}), .5 * op(4, {1: Y, 2: Z, 3: Y})]; g = [evo(-p) for p in parts]; D = np.exp(-1j * U * dt / 2 * np.diag(dbl)); step = np.eye(16)
    for G in [a(dt / 2) for a in g] : step = G @ step
    F = np.eye(16)
    for G in [a(dt / 2) for a in g[::-1]]: F = G @ F
    S = np.diag(D) @ F @ step @ np.diag(D); v = s.copy(); sig = []
    for k in range(K): sig.append(np.vdot(s, v)); v = S @ v
    W = np.hanning(2 * K)[K:]; f = np.abs(np.fft.fftshift(np.fft.fft(np.array(sig) * W, 8 * K))); E = -np.fft.fftshift(np.fft.fftfreq(8 * K, dt)) * 2 * np.pi; m = (E > -3) & (E < 7); i = np.argsort(E[m]); E, f = E[m][i], f[m][i] / f.max()
    pk = [float(E[j]) for j in range(1, len(E) - 1) if f[j] > f[j - 1] and f[j] >= f[j + 1] and f[j] > .1]; exact = np.linalg.eigvalsh((hop + U * dbl)[np.ix_(two, two)]).tolist()
    return {**out, 'spectrum': [[float(a), float(b)] for a, b in zip(E[::6], f[::6])], 'peaks': pk, 'exact': exact}


def echo():
    N = 11; dim = 2 ** N; b = 1 - 2 * ((np.arange(dim)[:, None] >> np.arange(N)[::-1]) & 1); dg = (b[:, :-1] * b[:, 1:]).sum(1) + .8 * b.sum(1); a = .1; q = np.exp(-1j * dg * a / 2); gx = [rx(2 * .9 * a), rx(-2 * .9 * a)]
    def go(v, k, back):                                                        # k small symmetric steps, forward or backward; many columns at once are not needed
        for _ in range(k):
            v = v * (q.conj() if back else q)
            for j in range(N): v = one(v, gx[back], j, N)
            v = v * (q.conj() if back else q)
        return v
    g = RNG(3); T = list(range(0, 61, 2)); M = np.zeros((N, len(T))); R = 3
    for _ in range(R):
        v = g.normal(size=dim) + 1j * g.normal(size=dim); v[dim // 2:] = 0; v /= np.linalg.norm(v); last = 0      # spin 1 in state 0, the others at random
        for i, k in enumerate(T):
            v = go(v, k - last, 0); last = k
            for r in range(N):
                w = go(one(v, X, r, N), k, 1) if r else go(v, k, 1); p = np.abs(w) ** 2; M[r, i] += (p[:dim // 2].sum() - p[dim // 2:].sum()) / R      # r = 0: nothing is disturbed
    t = [k * a for k in T]; arr = []
    for r in range(1, N):
        i = next((i for i in range(len(T)) if M[r, i] < .8), None)
        if i: arr.append([r, t[i - 1] + (M[r, i - 1] - .8) / (M[r, i - 1] - M[r, i]) * (t[i] - t[i - 1])])
    return {'t': t, 'M': M.tolist(), 'arrive': arr}


if __name__ == '__main__':
    path = sys.argv[1]; parts = sys.argv[2:] or ['memory', 'ising', 'steps', 'ions', 'hubbard', 'echo']
    try: R = json.load(open(path))
    except OSError: R = {}
    for p in parts: t = time.time(); R[p] = globals()[p](); print('%-8s %.1f s' % (p, time.time() - t), flush=True)
    json.dump(R, open(path, 'w'), default=float)
