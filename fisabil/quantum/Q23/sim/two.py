"""two.py OUT.json: two qubits, interleaved benchmarking of the controlled Z. All 11520 gates of the two-qubit Clifford group are built from quarter turns and controlled Z gates (breadth-first search);
the noise is put on the physical gates; the state is followed as a density matrix (16 real numbers). The error of the controlled Z found from the two curves is compared with its error computed from the definition."""
import json, sys
import numpy as np
from scipy.optimize import curve_fit
R = np.random.default_rng(5); I = np.eye(2); Xp = np.array([[0, 1], [1, 0]], complex); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1, -1]).astype(complex); PP = [np.kron(a, b) for a in (I, Xp, Y, Z) for b in (I, Xp, Y, Z)]
PV = np.array(PP); ptm = lambda f: np.array([[np.trace(a @ f(b)).real / 4 for b in PP] for a in PP]); uni = lambda U: ptm(lambda r: U @ r @ U.conj().T)
q = lambda P: (I - 1j * P) / 2 ** .5; H = [np.kron(q(Xp), I), np.kron(q(Y), I), np.kron(I, q(Xp)), np.kron(I, q(Y)), np.diag([1, 1, 1, -1]).astype(complex)]; GEN = [np.round(uni(U)).astype(np.int8) for U in H]
# the group: a gate is known by where it sends the Pauli matrices
seen = {np.eye(16, dtype=np.int8).tobytes(): 0}; el = [np.eye(16, dtype=np.int8)]; word = [()]; i = 0
while i < len(el):
    for k, g in enumerate(GEN):
        n = (g.astype(np.int16) @ el[i]).astype(np.int8); b = n.tobytes()
        if b not in seen: seen[b] = len(el); el.append(n); word.append(word[i] + (k,))
    i += 1
N = len(el); assert N == 11520; el = np.array(el)
def kraus(t, T1, T2):
    e = np.exp(-t / T1); k = np.exp(-t / T2); K = [np.diag([1, e ** .5]), np.array([[0, (1 - e) ** .5], [0, 0]])]; d = k / e ** .5; A = [((1 + d) / 2) ** .5 * I, ((1 - d) / 2) ** .5 * Z]; return [b @ a for a in K for b in A]
def noise(t, T1, T2): K = kraus(t, T1, T2); return ptm(lambda r: sum(np.kron(a, b) @ r @ np.kron(a, b).conj().T for a in K for b in K))
# times in ns: single 20, controlled Z 43 (Barends et al. 2014), with a phase error in the controlled Z
T1, T2 = 25e3, 12e3; n1 = noise(20, T1, T2); n2 = noise(43, T1, T2); idx = {w: j for j, w in enumerate(word)}
def machine(angle):
    global noisy, CZ
    cz = n2 @ uni(np.diag([1, 1, 1, np.exp(1j * angle)])); STEP = np.array([(n1 if k < 4 else cz) @ GEN[k] for k in range(5)]); CZ = STEP[4]; noisy = np.zeros((N, 16, 16)); noisy[0] = np.eye(16)
    for j in range(1, N): noisy[j] = STEP[word[j][-1]] @ noisy[idx[word[j][:-1]]]
def direct(M, U):
    v = R.normal(size=(20000, 4)) + 1j * R.normal(size=(20000, 4)); v /= np.linalg.norm(v, axis=1)[:, None]; r = np.einsum('ni,pij,nj->np', v.conj(), PV, v).real; return float(1 - np.mean(np.einsum('np,np->n', r @ U.T, r @ M.T)) / 4)
S = .03, .07; K = 1000
def curve(L, k, inter):
    out = []
    for m in L:
        g = R.integers(0, N, size=(k, m)); v = np.tile(np.array([1. if a in (0, 3, 12, 15) else 0 for a in range(16)]), (k, 1)); T = np.tile(np.eye(16, dtype=np.int16), (k, 1, 1))
        for j in range(m):
            v = np.einsum('kab,kb->ka', noisy[g[:, j]], v); T = el[g[:, j]].astype(np.int16) @ T
            if inter: v = v @ CZ.T; T = GEN[4].astype(np.int16) @ T
        v = np.array([noisy[seen[t.T.astype(np.int8).copy().tobytes()]] @ x for t, x in zip(T, v)])
        # reading: each qubit is read wrongly in 3 (from 0) or 7 (from 1) of a hundred; asked: both 0
        e0 = ((1 - S[0]) + S[1]) / 2; e3 = ((1 - S[0]) - S[1]) / 2; P = e0 * e0 * v[:, 0] + e0 * e3 * (v[:, 3] + v[:, 12]) + e3 * e3 * v[:, 15]; out.append(R.binomial(300, np.clip(P, 0, 1)) / 300)
    return np.array(out)
L = [1, 3, 6, 10, 15, 20, 28, 36, 46, 58, 70, 85, 110, 140, 180]; f = lambda m, A, p, B: A * p ** m + B; D = {'m': L}
D['mean'] = np.array([[sum(k < 4 for k in w), sum(k == 4 for k in w)] for w in word]).mean(0).tolist(); D['gates'] = N
for case, angle in (('random', 0), ('systematic', .07)):      # radians of phase too much in every controlled Z
    machine(angle); E = D[case] = {'angle': angle}
    for n, w in (('reference', 0), ('interleaved', 1)):
        y = curve(L, K, w); s = y.std(1) / K ** .5 + 1e-4; c, cv = curve_fit(f, L, y.mean(1), [.6, .96, .25], sigma=s); E[n] = dict(y=y.mean(1).tolist(), dev=s.tolist(), A=c[0], p=c[1], B=c[2], dp=float(cv[1, 1] ** .5))
    a, b = E['reference'], E['interleaved']; E['r'] = .75 * (1 - b['p'] / a['p']); E['dr'] = .75 * ((a['dp'] / a['p']) ** 2 + (b['dp'] / b['p']) ** 2) ** .5; E['direct'] = direct(CZ, GEN[4].astype(float)); E['ref'] = .75 * (1 - a['p'])
    print(case, 'error per random gate %.4f; controlled Z: benchmark %.5f +- %.5f, definition %.5f' % (E['ref'], E['r'], E['dr'], E['direct']))
json.dump(D, open(sys.argv[1], 'w')); print(N, 'gates, on average', D['mean'])
