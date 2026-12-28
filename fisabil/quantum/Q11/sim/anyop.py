"""anyop.py: any operation on n qubits from turns of one qubit and controlled NOT.
(1) A random operation is taken apart as on the board: every basis state is brought home by turns that mix two states only; each such turn is then built from turns of ONE qubit and CNOT. The gates are multiplied again and compared.
(2) Is it possible with fewer? A circuit with k CNOT and free turns between them is fitted to random operations of two qubits.
(3) Errors of the gates: how far is a product of N gates from the wanted one, if every gate is wrong by a small turn?"""
import json, sys, time
import numpy as np
t0 = time.time(); rng = np.random.default_rng(4); R = {}; I2 = np.eye(2, dtype=complex); X = np.array([[0, 1], [1, 0]], complex)


def haar(N): q, r = np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))); return q * (np.diag(r) / abs(np.diag(r)))


def one(n, k, u): return np.kron(np.kron(np.eye(2 ** k), u), np.eye(2 ** (n - 1 - k)))


def cnot(n, c, t):
    M = np.zeros((2 ** n, 2 ** n), complex)
    for i in range(2 ** n): M[i ^ (((i >> (n - 1 - c)) & 1) << (n - 1 - t)), i] = 1
    return M


def root(u): w, v = np.linalg.eig(u); return v @ np.diag(np.exp(.5j * np.angle(w))) @ np.linalg.inv(v)


def abc(u):
    """u = e^{ia} A X B X C with A B C = 1: turns about z, y, z"""
    a = np.angle(np.linalg.det(u)) / 2; s = u * np.exp(-1j * a); g = 2 * np.arctan2(abs(s[1, 0]), abs(s[0, 0])); p, m = 2 * np.angle(s[1, 1]) if abs(s[1, 1]) > 1e-9 else 0, 2 * np.angle(s[1, 0]) if abs(s[1, 0]) > 1e-9 else 0
    b, d = (p + m) / 2, (p - m) / 2; rz = lambda t: np.diag([np.exp(-.5j * t), np.exp(.5j * t)]); ry = lambda t: np.array([[np.cos(t / 2), -np.sin(t / 2)], [np.sin(t / 2), np.cos(t / 2)]], complex); return a, rz(b) @ ry(g / 2), ry(-g / 2) @ rz(-(d + b) / 2), rz((d - b) / 2)


def condition(n, cs, t, u):
    """the list of gates (first gate first) that applies u to qubit t if every qubit of cs is 1"""
    if len(cs) == 0: return [('u', t, u)]
    if len(cs) == 1: a, A, B, C = abc(u); c = cs[0]; return [('u', t, C), ('x', c, t), ('u', t, B), ('x', c, t), ('u', t, A), ('u', c, np.diag([1, np.exp(1j * a)]))]
    v = root(u); c, rest = cs[-1], cs[:-1]                                              # the trick of Lecture 10: half, half back, half
    flip = condition(n, rest, c, X); return condition(n, [c], t, v) + flip + condition(n, [c], t, v.conj().T) + flip + condition(n, rest, t, v)


def matrix(n, gates):
    M = np.eye(2 ** n, dtype=complex)
    for g in gates: M = (one(n, g[1], g[2]) if g[0] == 'u' else cnot(n, g[1], g[2])) @ M
    return M


def pair(n, i, j, u):
    """gates that mix only the basis states i and j by u"""
    bits = [n - 1 - b for b in range(n) if ((i ^ j) >> b) & 1]; t = bits[0]; pre = []
    if (i >> (n - 1 - t)) & 1: i, j = j, i; u = X @ u @ X                                  # now qubit t is 0 in i and 1 in j
    for b in bits[1:]: pre.append(('x', t, b))                                            # after these two states differ in qubit t only
    others = [c for c in range(n) if c != t]; zero = [c for c in others if not (i >> (n - 1 - c)) & 1]; nots = [('u', c, X) for c in zero]
    return pre + nots + condition(n, others, t, u) + nots + pre[::-1]


def apart(U):
    n = int(np.log2(len(U))); M = U.copy(); back = []; steps = 0
    for c in range(2 ** n - 1):                                                           # bring the state that came from c home to c
        for r in range(2 ** n - 1, c, -1):
            a, b = M[c, c], M[r, c]; s = np.hypot(abs(a), abs(b))
            if abs(b) < 1e-12: continue
            u = np.array([[a.conj(), b.conj()], [-b, a]]) / s; g = pair(n, c, r, u); M = matrix(n, g) @ M; back.append(g); steps += 1
    left = np.diag(np.diag(M)); return steps, back, left, float(abs(M - left).max())


def phases(n, D):
    """a diagonal operation: each phase belongs to one basis state"""
    out = []
    for j in range(2 ** n):
        f = np.angle(D[j, j]); t = n - 1
        if (j >> 0) & 1: u = np.diag([1, np.exp(1j * f)])
        else: u = np.diag([np.exp(1j * f), 1])
        others = [c for c in range(n) if c != t]; nots = [('u', c, X) for c in others if not (j >> (n - 1 - c)) & 1]; out += nots + condition(n, others, t, u) + nots
    return out


R['apart'] = []
for n, N in ((1, 20), (2, 20), (3, 5)):
    e, steps, cn, tot = [], [], [], []
    for _ in range(N):
        U = haar(2 ** n); s, back, D, off = apart(U); inverse = [(g[0], g[1], g[2] if g[0] == 'x' else g[2].conj().T) for b in back[::-1] for g in b[::-1]]; gates = phases(n, D) + inverse
        e.append(abs(matrix(n, gates) - U).max()); steps.append(s); cn.append(sum(g[0] == 'x' for g in gates)); tot.append(len(gates))
    R['apart'].append({'n': n, 'error': float(max(e)), 'steps': max(steps), 'cnot': max(cn), 'gates': max(tot)}); print(R['apart'][-1], round(time.time() - t0, 1), flush=True)

# (2) fewer CNOT: Levenberg-Marquardt on the angles; three angles for each turn
P = [X, np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]


def su(a): r = np.linalg.norm(a) + 1e-300; return np.cos(r / 2) * I2 - 1j * np.sin(r / 2) * sum(x / r * p for x, p in zip(a, P))


def circuit(x, k):
    M = np.kron(su(x[0]), su(x[1]))
    for i in range(k): M = np.kron(su(x[2 * i + 2]), su(x[2 * i + 3])) @ cnot(2, 0, 1) @ M
    return M


def fit(U, k):
    best = 9.
    for _ in range(6):
        x = rng.normal(size=(2 * k + 2) * 3 + 1); f = lambda x: (lambda d: np.concatenate([d.real.ravel(), d.imag.ravel()]))(np.exp(1j * x[-1]) * circuit(x[:-1].reshape(-1, 3), k) - U); r = f(x); lam = 1.
        for _ in range(120):
            J = np.stack([(f(x + 1e-6 * e) - r) / 1e-6 for e in np.eye(len(x))], 1); s = np.linalg.solve(J.T @ J + lam * np.eye(len(x)), -J.T @ r); q = f(x + s)
            if q @ q < r @ r: x, r, lam = x + s, q, lam / 4
            else: lam *= 4
            if lam > 1e12 or r @ r < 1e-20: break
        best = min(best, float(np.linalg.norm(r)))
        if best < 1e-8: break
    return best


R['fewer'] = []
for k in range(4): b = [fit(haar(4), k) for _ in range(4)]; R['fewer'].append([k, min(b), max(b)]); print(R['fewer'][-1], round(time.time() - t0, 1), flush=True)

# (3) errors of gates
from words import mul, inv, turn, angle, random_turns
R['add'] = []
for N in (1, 3, 10, 30, 100, 300, 1000):
    e = 1e-4; n = 2000; G = random_turns(1, rng); good = bad = same = np.tile([1., 0, 0, 0], (n, 1))
    for _ in range(N):
        g = random_turns(n, rng); ax = rng.normal(size=(n, 3)); ax /= np.linalg.norm(ax, axis=1)[:, None]; w = np.concatenate([np.full((n, 1), np.cos(e / 2)), np.sin(e / 2) * ax], 1); good, bad = mul(g, good), mul(w, mul(g, bad))
    d = angle(good, bad); R['add'].append([N, e, float(d.mean()), float(d.max())])
print(R['add'], round(time.time() - t0, 1)); json.dump(R, open(sys.argv[1], 'w'))
