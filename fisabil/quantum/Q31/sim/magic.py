"""magic.py: preparing the state T = (|0> + exp(i pi/4) |1>)/sqrt(2) well enough, on all amplitudes.
   gate()      the gate T from one such state: a joint measurement and a small correction
   distil()    fifteen imperfect states, one good one: all 32768 patterns of errors on the code of fifteen, one after the other
   grow()      growing a state on the code of seven (Steane): every single error and every pair of errors in the circuit, before and after the check"""
import itertools, sys
import numpy as np
RNG = np.random.default_rng; W = np.exp(.25j * np.pi)


def gate():
    g = RNG(1); worst = 0; ZZ = np.array([1, -1, -1, 1.])
    for _ in range(400):
        a = g.normal(size=2) + 1j * g.normal(size=2); a /= np.linalg.norm(a); v = np.kron(a, [1, W]) / np.sqrt(2)      # data, helper
        P = lambda s: v * (1 + s * ZZ) / 2; m = 1 if g.random() < np.linalg.norm(P(1)) ** 2 else -1; v = P(m); v /= np.linalg.norm(v)
        v = v.reshape(2, 2) @ np.array([[1, 1], [1, -1]]) / np.sqrt(2); k = 0 if g.random() < np.linalg.norm(v[:, 0]) ** 2 else 1; d = v[:, k] / np.linalg.norm(v[:, k])
        if k: d = d * [1, -1]
        if m < 0: d = d * [1, 1j]
        worst = max(worst, 1 - abs(np.vdot(a * [1, W], d)))
    return float(worst)


def distil(ps=(1e-1, 3e-2, 1e-2, 3e-3, 1e-3)):
    lab = np.arange(1, 16); bits = [(lab >> b) & 1 for b in range(4)]                                               # qubit number n = 1..15; check b looks at the qubits whose number has bit b
    words = np.array([sum(c[b] * bits[b] for b in range(4)) % 2 for c in itertools.product((0, 1), repeat=4)]); words = np.vstack([words, 1 - words])   # the 32 strings of the protected plus state
    idx = {tuple(w): i for i, w in enumerate(words)}; amp = np.conj(W) ** words.sum(1) / np.sqrt(32)                  # T-dagger on every qubit
    goal = np.r_[np.ones(16), np.full(16, W)] / np.sqrt(32)                                                         # the protected T state
    clean = abs(np.vdot(goal, amp)); E = ((np.arange(2 ** 15)[:, None] >> np.arange(15)) & 1).astype(np.int8); wt = E.sum(1); V = amp * (1 - 2. * ((E @ words.T.astype(np.int8)) & 1))
    ok = np.ones(2 ** 15)
    for b in range(4): perm = [idx[tuple((w + bits[b]) % 2)] for w in words]; ok *= (np.real((V.conj() * V[:, perm]).sum(1)) > .5)
    bad = 1 - np.abs(V @ goal.conj()) ** 2; out = {'clean': float(clean), 'pass': [int(((wt == k) & (ok > 0)).sum()) for k in range(6)], 'bad': [int(((wt == k) & (ok > 0) & (bad > .5)).sum()) for k in range(6)], 'curve': []}
    for p in ps: q = p ** wt * (1 - p) ** (15 - wt); keep = (q * ok).sum(); out['curve'].append([p, float((q * ok * bad).sum() / keep), float(keep)])
    return out


N = 9; A, F = 7, 8                                                              # seven qubits of the code, the helper, the flag
def circuit(check):
    c = [('R', 2), ('CX', 2, 4), ('CX', 2, 5)] + [('H', q) for q in (3, 1, 0)] + [('CX', p, q) for p, Q in ((3, (4, 5, 6)), (1, (2, 5, 6)), (0, (2, 4, 6))) for q in Q]
    if check: c += [('H', A), ('CH', A, 0), ('CX', A, F)] + [('CH', A, q) for q in range(1, 6)] + [('CX', A, F), ('CH', A, 6), ('H', A), ('M', A), ('M', F)]
    return c
PAULI = [np.eye(2, dtype=np.complex64), np.array([[0, 1], [1, 0]], np.complex64), np.array([[0, -1j], [1j, 0]], np.complex64), np.diag([1, -1]).astype(np.complex64)]
HD = np.array([[1, 1], [1, -1]], np.complex64) / np.float32(np.sqrt(2)); GEN = [(3, 4, 5, 6), (1, 2, 5, 6), (0, 2, 4, 6)]


def one(v, U, q): return np.moveaxis(np.tensordot(U, v, (1, q + 1)), 0, q + 1).astype(np.complex64)
def ctl(v, U, a, b): v = v.copy(); i = [slice(None)] * (N + 1); i[a + 1] = 1; w = v[tuple(i)]; ax = b + 1 - (b > a); v[tuple(i)] = np.moveaxis(np.tensordot(U, w, (1, ax)), 0, ax); return v
def faults(c):                                                                  # after every gate one of the possible Pauli errors on its qubits; before a readout a flip
    out = []
    for k, g in enumerate(c):
        if g[0] in ('CX', 'CH'): out += [(k, ((g[1], a), (g[2], b)), 1 / 15) for a in range(4) for b in range(4) if a + b]
        elif g[0] == 'M': out += [(k, ((g[1], 1),), 1.)]
        else: out += [(k, ((g[1], a),), 1 / 3) for a in (1, 2, 3)]
    return out


def run(c, sets):                                                               # sets of errors, all at once; back: weight that passes every check, and weight of the wrong state in it
    B = len(sets); v = np.zeros((B,) + (2,) * N, np.complex64); v[(slice(None),) + (0,) * N] = 1; t = np.pi / 8; R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]], np.complex64); at = {}
    for j, s in enumerate(sets):
        for k, L, _ in s:
            for q, a in L:
                if a: at.setdefault((k, q, a), []).append(j)
    for k, g in enumerate(c):
        if g[0] == 'R': v = one(v, R, g[1])
        elif g[0] == 'H': v = one(v, HD, g[1])
        elif g[0] == 'CX': v = ctl(v, PAULI[1], g[1], g[2])
        elif g[0] == 'CH': v = ctl(v, HD, g[1], g[2])
        for (kk, q, a), J in at.items():
            if kk == k: v[J] = one(v[J], PAULI[a], q)
    v = v[..., 0, 0]                                                            # helper and flag must read 0
    for S in GEN: w = np.flip(v, [q + 1 for q in S]); v = (v + w) / 2; i = np.indices((2,) * 7)[list(S)].sum(0) & 1; v = v * (1 - i)
    p = (np.abs(v) ** 2).reshape(B, -1).sum(1); z = np.zeros((2,) * 7, np.complex64)
    for s in itertools.product((0, 1), repeat=3): z[tuple(np.array([s[0] * (q in GEN[0]) + s[1] * (q in GEN[1]) + s[2] * (q in GEN[2]) for q in range(7)]) % 2)] = 1 / np.sqrt(8)
    good = np.cos(t) * z + np.sin(t) * np.flip(z); return p, p - np.abs((v * good).reshape(B, -1).sum(1)) ** 2


def grow(pairs=True):
    out = {}
    for name, ch in (('before', False), ('after', True)):
        c = circuit(ch); f = faults(c); p0, b0 = run(c, [()]); p, b = run(c, [(x,) for x in f]); w = np.array([x[2] for x in f]); L = len(set(x[0] for x in f))
        out[name] = {'places': L, 'errors': len(f), 'clean': [float(p0[0]), float(b0[0])], 'one': float((w * b).sum()), 'lost': float((w * (1 - p)).sum()), 'silent': int((b > 1e-3).sum())}
        if ch and pairs:
            P = [(x, y) for i, x in enumerate(f) for y in f[i + 1:] if y[0] != x[0]]; tot = 0
            for i in range(0, len(P), 4000): q = P[i:i + 4000]; tot += float((np.array([x[2] * y[2] for x, y in q]) * run(c, q)[1]).sum())
            out[name].update(pairs=len(P), two=tot)
    return out


if __name__ == '__main__':                                                     # magic.py [OUT.json]
    import json, time; t = time.time(); R = {'gate': gate(), 'distil': distil(), 'grow': grow()}
    print(json.dumps(R, indent=1), '%.1f s' % (time.time() - t))
    if len(sys.argv) > 1: json.dump(R, open(sys.argv[1], 'w'))
