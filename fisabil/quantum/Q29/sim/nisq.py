"""nisq.py OUT.json [part ...] : what machines with faulty gates can do (Lecture 29).
The programs know matrices, gates and the probabilities of measurement; the laws of the lecture are not in them.
   budget    probability that G gates pass without one error, for an error e per gate (coins thrown, not the formula)
   hydrogen  the molecule H2 on two qubits, numbers of Table I of O'Malley et al., PRX 6, 031007 (2016): exact lowest energy, and energy against the one angle of the circuit
   stray     the same molecule on a machine whose two-qubit gate also turns each of its qubits by f about z (rows), or whose every turn about z is too large by d (offset): error of the energy (i) at the angle calculated on paper, (ii) at the best angle found by search, (iii) from phase estimation with the same gate
   shots     the energy from M real measurements of each term: spread of the result against M
   qaoa      cutting a graph with p layers: ring of ten and Petersen graph (ten places, three neighbours each); best result against p, without and with errors in the gates
   plateau   random circuits of n qubits: how the slope with respect to one angle spreads; three landscapes over two angles
   mitigate  the row of spins of Lecture 28 with faulty gates, with the noise multiplied by 1, 1.2, 1.6, and drawn back to zero noise
Symbols: e error probability of a two-qubit gate, G number of gates, theta angle of the molecule circuit, R distance of the nuclei, f stray angle of a gate, d constant error of a turn, M measurements of each term, p layers, gamma and beta the angles of a layer, n qubits, L noise factor.
Fixed seeds. Needs numpy and scipy. About one minute."""
import json, os, sys, time
import numpy as np
from scipy.optimize import minimize, minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); RNG = np.random.default_rng
I2, X, Y, Z = np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.]); PA = {'I': I2, 'X': X, 'Y': Y, 'Z': Z}
Had = (X + Z) / np.sqrt(2); rz = lambda a: np.diag([np.exp(-1j * a / 2), np.exp(1j * a / 2)]); rx = lambda a: np.cos(a / 2) * I2 - 1j * np.sin(a / 2) * X; ry = lambda a: np.cos(a / 2) * I2 - 1j * np.sin(a / 2) * Y
def op(N, d):
    m = np.eye(1)
    for j in range(N): m = np.kron(m, d.get(j, I2))
    return m
def cz(N, a, b, f=0.):                                                         # controlled Z; f: the gate also turns each of its two qubits by f about z
    k = np.arange(2 ** N); A, B = (k >> (N - 1 - a)) & 1, (k >> (N - 1 - b)) & 1; return np.diag(np.exp(1j * (np.pi * A * B + f * (A + B))))
def cx(N, a, b, f=0.): h = op(N, {b: Had}); return h @ cz(N, a, b, f) @ h


def budget():
    g = RNG(1); out = {}
    for e in (.01, .001, .0001): out[str(e)] = [[int(G), float(np.mean(g.binomial(int(G), e, 20000) == 0))] for G in np.unique(np.round(np.logspace(0, 5, 26)))]
    return out


ROWS = json.load(open(os.path.join(HERE, 'hydrogen.json')))['rows']; TERMS = ['Z0', 'Z1', 'Z0Z1', 'X0X1', 'Y0Y1']; MAT = [op(2, {0: Z}), op(2, {1: Z}), op(2, {0: Z, 1: Z}), op(2, {0: X, 1: X}), op(2, {0: Y, 1: Y})]
def Hmol(r): return r[1] * np.eye(4) + sum(c * m for c, m in zip(r[2:7], MAT))
def ansatz(a, f=0., d=0.):                                                           # exp(-i a X0 Y1) on the state of lowest mean energy (paper's qubit 0 in 1, its qubit 1 in 0; the board writes the paper's qubit 1 first: |01>), from gates: change of axes, CNOT, turn about z, CNOT, axes back
    B = np.kron(Had, rx(np.pi / 2)); C = cx(2, 0, 1, f); v = np.zeros(4, complex); v[2] = 1; return B.conj().T @ C @ np.kron(I2, rz(2 * a + d)) @ C @ B @ v
def energy(H, v): return float(np.vdot(v, H @ v).real)
def best(H, f=0., d=0.):
    a = np.linspace(-np.pi / 2, np.pi / 2, 181); e = [energy(H, ansatz(x, f, d)) for x in a]; k = int(np.argmin(e)); s = minimize_scalar(lambda x: energy(H, ansatz(x, f, d)), bounds=(a[k] - .02, a[k] + .02), method='bounded', options={'xatol': 1e-10}); return float(s.x), float(s.fun)
def hydrogen():
    v = ansatz(.3); P = np.kron(X, Y); w = (np.cos(.3) * np.eye(4) - 1j * np.sin(.3) * P)[:, 2]; out = {'gate': float(np.abs(v - w).max()), 'curve': []}
    for r in ROWS: H = Hmol(r); e = np.linalg.eigvalsh(H); a, b = best(H); out['curve'].append([r[0], float(e[0]), a, b, energy(H, ansatz(0.)), *e[1:].tolist()])
    H = Hmol(next(r for r in ROWS if r[0] == .75)); out['scan'] = [[float(a), energy(H, ansatz(a))] for a in np.linspace(-np.pi / 2, np.pi / 2, 181)]
    out['terms'] = [[float(a), *[energy(m, ansatz(a)) for m in MAT]] for a in np.linspace(-np.pi / 2, np.pi / 2, 91)]; A = np.linspace(-np.pi / 2, np.pi / 2, 61)
    out['surface'] = {'theta': A.tolist(), 'R': [r[0] for r in ROWS], 'E': [[energy(Hmol(r), ansatz(a)) for a in A] for r in ROWS]}; return out


def controlled(term, a, f, d=0.):                                                    # qubit 0 = helper; exp(-i a P) on qubits 1, 2 if the helper is 1; every CNOT is the faulty one
    P = {int(term[k + 1]) + 1: term[k] for k in range(0, len(term), 2)}; B = op(3, {q: {'X': Had, 'Y': rx(np.pi / 2), 'Z': I2}[c] for q, c in P.items()}); t = max(P); C = cx(3, 1, 2, f) if len(P) == 2 else np.eye(8); h = cx(3, 0, t, f)
    half = lambda s: op(3, {t: rz(s * a + d)}); return B.conj().T @ C @ (h @ half(-1) @ h @ half(1)) @ C @ B
def phase(r, f, steps=1, t=None, d=0.):                                              # the energy that the turning of the helper shows
    t = t or r[7]; U = np.eye(8)
    names = r[8].split('·') + ['Z0Z1']
    for _ in range(steps):
        for n in names: U = controlled(n, r[2 + TERMS.index(n)] * t / steps, f, d) @ U
    U = np.kron(np.diag([1, np.exp(-1j * r[1] * t)]), np.eye(4)) @ U; W = U[:4, :4].conj().T @ U[4:, 4:]; w, V = np.linalg.eig(W); e0, V0 = np.linalg.eigh(Hmol(r)); k = int(np.argmax(np.abs(V0[:, 0].conj() @ V))); return float(e0[0] + np.angle(w[k] * np.exp(1j * e0[0] * t)) / -t)
def stray():
    r = next(r for r in ROWS if r[0] == .75); H = Hmol(r); E = float(np.linalg.eigvalsh(H)[0]); a0 = best(H)[0]; out = {'E0': E, 'angle': a0, 'rows': []}
    for f in np.linspace(0, .3, 31): a, b = best(H, f); out['rows'].append([float(f), energy(H, ansatz(a0, f)) - E, b - E, abs(phase(r, f) - E), a])
    out['offset'] = [[float(d), energy(H, ansatz(a0, 0, d)) - E, best(H, 0, d)[1] - E, abs(phase(r, 0, 1, None, d) - E)] for d in np.linspace(0, .3, 31)]
    out['trotter'] = [phase(r, 0) - E, phase(r, 0, 8) - E]; return out


def shots():
    g = RNG(5); r = next(r for r in ROWS if r[0] == .75); H = Hmol(r); a, E = best(H); v = ansatz(a); c = r[2:7]; ex = [energy(m, v) for m in MAT]; out = []
    for M in (10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 300000, 1000000):
        e = r[1] + sum(ck * (2 * g.binomial(M, (1 + min(1, max(-1, x))) / 2, 4000) / M - 1) for ck, x in zip(c, ex)); out.append([M, float(np.sqrt(np.mean((e - E) ** 2)))])
    return {'spread': out, 'one': [float(r[1] + sum(ck * (2 * g.binomial(100, (1 + x) / 2) / 100 - 1) for ck, x in zip(c, ex))) for _ in range(40)], 'E': E, 'sum': float(sum(abs(x) for x in c)), 'exact': ex}


def edges(kind): return [(k, (k + 1) % 10) for k in range(10)] if kind == 'ring' else [(k, (k + 1) % 5) for k in range(5)] + [(k, k + 5) for k in range(5)] + [(5 + k, 5 + (k + 2) % 5) for k in range(5)]
def bits(n): return (np.arange(2 ** n)[:, None] >> np.arange(n)[::-1]) & 1
def cut(E, n=10): b = bits(n); return sum(b[:, i] ^ b[:, j] for i, j in E).astype(float)
def layers(c, x, n=10):
    p = len(x) // 2; v = np.full(2 ** n, 2 ** (-n / 2), complex)
    for k in range(p):
        v = v * np.exp(-1j * x[k] * c); u = rx(2 * x[p + k])
        for j in range(n): v = np.moveaxis(np.tensordot(u, v.reshape((2,) * n), (1, j)), 0, j).reshape(-1)
    return v
def tune(c, P):
    sol = []; x = None
    for p in range(1, P + 1):
        cost = lambda y: -float(np.abs(layers(c, y)) ** 2 @ c); st = [np.r_[np.full(p, .6), np.linspace(.5, .2, p)]] if x is None else [np.r_[np.interp(np.linspace(0, 1, p), np.linspace(0, 1, p - 1), x[:p - 1]) if p > 2 else np.full(p, x[0]), np.interp(np.linspace(0, 1, p), np.linspace(0, 1, p - 1), x[p - 1:]) if p > 2 else np.full(p, x[1])]]
        s = min((minimize(cost, y, method='BFGS', options={'gtol': 1e-6}) for y in st), key=lambda s: s.fun); x = s.x; sol.append((x, -s.fun))
    return sol
def noisy(E, c, x, e, tries, n=10, seed=0):                                    # after every CNOT a random Pauli pair with probability e; each ZZ needs two CNOTs
    g = RNG(seed); p = len(x) // 2; b = bits(n); s = 1 - 2 * b; tot = 0; k = np.arange(2 ** n)
    def pauli(v, q, w):
        m = 1 << (n - 1 - q)
        if w in (1, 2): v = v[k ^ m]
        return v * s[:, q] if w in (2, 3) else v
    for _ in range(tries):
        v = np.full(2 ** n, 2 ** (-n / 2), complex)
        for l in range(p):
            for (i, j), h in zip(E, g.random((len(E), 2)) < e):
                v = v * np.exp(-1j * x[l] * (b[:, i] ^ b[:, j]))
                for hit in h:
                    if hit: w = int(g.integers(1, 16)); v = pauli(pauli(v, i, w & 3), j, w >> 2)
            u = rx(2 * x[p + l])
            for j in range(n): v = np.moveaxis(np.tensordot(u, v.reshape((2,) * n), (1, j)), 0, j).reshape(-1)
        tot += np.abs(v) ** 2 @ c
    return float(tot / tries)
def qaoa():
    out = {}
    for kind, P in (('ring', 5), ('petersen', 6)):
        E = edges(kind); c = cut(E); m = c.max(); sol = tune(c, P); o = {'edges': E, 'max': float(m), 'ideal': [[p + 1, y / m] for p, (_, y) in enumerate(sol)], 'angles': [x.tolist() for x, _ in sol], 'random': float(c.mean() / m)}
        for e in (.003, .01, .03): o[str(e)] = [[p + 1, noisy(E, c, x, e, 300, seed=p) / m] for p, (x, _) in enumerate(sol)]
        G, B = np.linspace(0, np.pi, 41), np.linspace(0, np.pi / 2, 41); o['surface'] = {'gamma': G.tolist(), 'beta': B.tolist(), 'C': [[float(np.abs(layers(c, [a, b])) ** 2 @ c / len(E)) for b in B] for a in G]}
        pr = np.abs(layers(c, sol[-1][0])) ** 2; o['histogram'] = {str(int(q)): float(pr[c == q].sum()) for q in np.unique(c)}; o['uniform'] = {str(int(q)): float((c == q).mean()) for q in np.unique(c)}; out[kind] = o
    return out


def circuits(n, D, kinds, ang):                                                # ang: batch x D x n ; <Z1 Z2> of every circuit
    B = ang.shape[0]; v = np.zeros((B, 2 ** n), complex); v[:, 0] = 1; b = bits(n); s = np.prod([1 - 2 * (b[:, j] & b[:, j + 1]) for j in range(n - 1)], 0)
    for j in range(n): v = turn(v, n, j, 1, np.full(B, np.pi / 4))
    for d in range(D):
        for j in range(n): v = turn(v, n, j, kinds[d, j] if kinds.ndim == 2 else kinds[:, d, j], ang[:, d, j])
        v = v * s
    return (np.abs(v) ** 2) @ ((1 - 2 * b[:, 0]) * (1 - 2 * b[:, 1]))
def turn(v, n, j, kind, a):
    B = len(a); c, s = np.cos(a / 2), np.sin(a / 2); k = np.broadcast_to(kind, (B,)); o = np.zeros_like(c)
    U = np.empty((B, 2, 2), complex); U[:, 0, 0] = np.where(k == 2, c - 1j * s, c); U[:, 1, 1] = np.where(k == 2, c + 1j * s, c); U[:, 0, 1] = np.where(k == 0, -1j * s, np.where(k == 1, -s, o)); U[:, 1, 0] = np.where(k == 0, -1j * s, np.where(k == 1, s, o))
    w = v.reshape(B, 2 ** j, 2, -1); return np.einsum('bxy,byzw->bxzw', U, w.transpose(0, 2, 1, 3)).transpose(0, 2, 1, 3).reshape(B, -1)
def plateau():
    g = RNG(11); out = {'n': [], 'depth': {}}
    def slope(n, D, S):                                                        # slope for the first angle of the first qubit, by two turns of +- pi/2
        k = g.integers(0, 3, (S, D, n)); a = g.uniform(0, 2 * np.pi, (S, D, n)); hi, lo = a.copy(), a.copy(); hi[:, 0, 0] += np.pi / 2; lo[:, 0, 0] -= np.pi / 2; e = circuits(n, D, k, hi); return (e - circuits(n, D, k, lo)) / 2, e
    for n in range(2, 11): d, e = slope(n, 8 * n, 400 if n < 9 else 200); out['n'].append([n, float(np.mean(d ** 2)), float(np.mean(e ** 2)), 2 ** -n])
    for n in (4, 6, 8, 10): out['depth'][str(n)] = [[D, float(np.mean(slope(n, D, 300)[0] ** 2))] for D in (1, 2, 4, 8, 16, 32, 64)]
    T = np.linspace(-np.pi, np.pi, 33); out['land'] = {'t': T.tolist()}
    for n in (2, 6, 10):
        D = 8 * n; q = RNG(40 + n); k = q.integers(0, 2, (D, n)); a = np.repeat(q.uniform(0, 2 * np.pi, (1, D, n)), 33 * 33, 0); A, C = np.meshgrid(T, T, indexing='ij'); a[:, 0, 0] = A.ravel(); a[:, 1, 1] = C.ravel()
        out['land'][str(n)] = circuits(n, D, k, a).reshape(33, 33).tolist()
    return out


def mitigate():
    N, J, B, d = 6, 1., .5, .2; H = -J * sum(op(N, {j: Z, j + 1: Z}) for j in range(N - 1)) - B * sum(op(N, {j: X}) for j in range(N)); e, V = np.linalg.eigh(H); b = 1 - 2 * bits(N); m = b.mean(1); D = 2 ** N; k = np.arange(D)
    U = np.eye(1)
    for j in range(N): U = np.kron(U, rx(-2 * B * d))
    def depol(R, i, j, q):                                                     # a random Pauli pair with probability q, exactly
        S = 0
        for w in range(1, 16):
            f = 0; sg = np.ones(D, complex)
            for t, u in ((i, w & 3), (j, w >> 2)):
                if u in (1, 2): f ^= 1 << (N - 1 - t)
                if u in (2, 3): sg = sg * b[:, t]
            A = (R * sg[:, None] * sg.conj())[np.ix_(k ^ f, k ^ f)]; S = S + A
        return (1 - q) * R + q / 15 * S
    G = (0, 1, 1.2, 1.6); e0 = .02; cur = {}
    for g in G:
        R = np.zeros((D, D), complex); R[0, 0] = 1; row = [[0, 1.]]
        for s in range(1, 13):
            for j in range(N - 1): z = np.exp(1j * J * d * b[:, j] * b[:, j + 1]); R = depol(depol(R * z[:, None] * z.conj(), j, j + 1, g * e0), j, j + 1, g * e0)
            R = U @ R @ U.conj().T; row.append([s * d, float(np.real(np.diag(R)) @ m)])
        cur[str(g)] = row
    L = np.array(G[1:]); Y = np.array([[r[1] for r in cur[str(g)]] for g in G[1:]]); lin = [float(np.polyval(np.polyfit(L, y, 1), 0)) for y in Y.T]; ex = [float(np.sign(y[0]) * np.exp(np.polyval(np.polyfit(L, np.log(np.abs(y)), 1), 0))) for y in Y.T]
    w = np.linalg.pinv(np.vander(L, 2))[1]; exact = [float((np.abs((V * np.exp(-1j * e * s * d)) @ V.conj().T[:, 0]) ** 2) @ m) for s in range(13)]
    return {'curves': cur, 'linear': [[r[0], y] for r, y in zip(cur['1'], lin)], 'exponential': [[r[0], y] for r, y in zip(cur['1'], ex)], 'schroedinger': [[s * d, y] for s, y in enumerate(exact)], 'gates': 2 * (N - 1), 'e': e0, 'weights': w.tolist(), 'spread': float(np.sqrt(np.sum(w ** 2))), 'spread_exp': [float(ex[s] * np.sqrt(np.sum((w / Y[:, s]) ** 2))) for s in range(13)]}


if __name__ == '__main__':
    path = sys.argv[1]; parts = sys.argv[2:] or ['budget', 'hydrogen', 'stray', 'shots', 'qaoa', 'plateau', 'mitigate']
    try: R = json.load(open(path))
    except OSError: R = {}
    for p in parts: t = time.time(); R[p] = globals()[p](); print('%-9s %.1f s' % (p, time.time() - t), flush=True)
    json.dump(R, open(path, 'w'), default=float)
