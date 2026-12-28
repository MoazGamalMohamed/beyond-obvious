"""clean.py OUT.json : what do the bits left over by a computation do to interference?
A register of qubits, all amplitudes kept. The circuit finds the last carry of a + b (three bits each) with gates of Toffoli and CNOT, and copies it to a new qubit. It leaves three carries behind (garbage). Then it may run backwards and remove them.
   table     every input: is the last carry right? what is left on the work qubits?
   visible   one bit of a is put in a superposition of 0 and 1 (a Hadamard gate), the circuit runs, a second Hadamard gate, then the qubit is measured: P(0) - P(1). Only inputs whose last carry does not depend on this bit, so that the answer itself does not give the bit away.
   weak      the clean-up turns the work qubits back only partly (angle).
   five      the gate of Toffoli made of five gates on two qubits, with half a NOT; multiplied out."""
import json, sys, time
import numpy as np
N = 3; A, B, C, OUT = [0, 1, 2], [3, 4, 5], [6, 7, 8], 9; Q = 10; IDX = np.arange(2 ** Q); on = lambda q: IDX >> q & 1
hX = lambda a: np.array([[np.cos(a / 2), -1j * np.sin(a / 2)], [-1j * np.sin(a / 2), np.cos(a / 2)]])


def flip(psi, controls, t, a=np.pi):
    """turn qubit t by the angle a about x (a = pi and a phase: NOT) where all controls are 1"""
    m = np.ones(2 ** Q, bool)
    for c in controls: m &= on(c) == 1
    lo = IDX[m & (on(t) == 0)]; hi = lo | 1 << t; u = hX(a) * np.exp(.5j * a); x, y = psi[lo].copy(), psi[hi].copy(); psi[lo], psi[hi] = u[0, 0] * x + u[0, 1] * y, u[1, 0] * x + u[1, 1] * y; return psi


STEPS = [g for i in range(N) for g in ([((A[i], B[i]), C[i]), ((A[i],), B[i])] + ([((C[i - 1], B[i]), C[i])] if i else []))]      # carries: a b, then a + b, then carry (a + b)
def compute(psi):
    for c, t in STEPS: psi = flip(psi, c, t)
    return psi
def back(psi, a=np.pi):
    for c, t in STEPS[::-1]: psi = flip(psi, c, t, -a)
    return psi
def had(psi, q): lo = IDX[on(q) == 0]; hi = lo | 1 << q; x, y = psi[lo], psi[hi]; p = psi.copy(); p[lo], p[hi] = (x + y) / 2 ** .5, (x - y) / 2 ** .5; return p
def start(a, b): p = np.zeros(2 ** Q, complex); p[a | b << 3] = 1; return p


def fringe(a, b, k, clean):
    p = compute(had(start(a, b), k)); p = flip(p, (C[-1],), OUT); p = back(p, clean) if clean is not None else p; p = had(p, k); w = np.abs(p) ** 2; return float((w[on(k) == 0].sum() - w[on(k) == 1].sum()) * (1 - 2 * (a >> k & 1)))


t0 = time.time(); good, left = 0, 0
for a in range(8):
    for b in range(8):
        p = flip(compute(start(a, b)), (C[-1],), OUT); v = int(np.argmax(np.abs(p))); good += (v >> OUT & 1) == (a + b >> 3); left += (v >> 6 & 7) != 0; assert int(np.argmax(np.abs(back(p)))) == a | b << 3 | (a + b >> 3) << OUT
same = [(a, b, k) for a in range(8) for b in range(8) for k in range(3) if (a + b >> 3) == ((a ^ 1 << k) + b >> 3)]; R = {'right': good, 'inputs_with_garbage': left, 'cases': len(same)}
for name, c in (('dirty', None), ('clean', np.pi)): f = np.array([fringe(a, b, k, c) for a, b, k in same]); R[name] = {'mean': float(f.mean()), 'zero': int((abs(f) < 1e-9).sum()), 'one': int((abs(f - 1) < 1e-9).sum())}
R['gates'] = {'compute_toffoli': sum(len(c) == 2 for c, _ in STEPS), 'all_toffoli': 2 * sum(len(c) == 2 for c, _ in STEPS)}
# one leftover bit, turned back by an angle: a = 1 or 0 in superposition with b = 1, garbage = a b
R['weak'] = []
for d in range(0, 181, 15):
    p = np.zeros(8, complex); p[0b010] = 1; H = np.array([[1, 1], [1, -1]]) / 2 ** .5; h = np.kron(np.eye(4), H); T = np.eye(8, dtype=complex); i, j = 0b011, 0b111; T[np.ix_([i, j], [i, j])] = [[0, 1], [1, 0]]; back1 = np.eye(8, dtype=complex); c, s = np.cos(np.radians(d) / 2), np.sin(np.radians(d) / 2); u = np.array([[c, s], [-s, c]]); back1[np.ix_([i, j], [i, j])] = u
    w = np.abs(h @ back1 @ T @ h @ p) ** 2; g0 = np.array([1, 0]); g1 = u @ np.array([0, 1]); R['weak'].append([d, float(np.abs(sum((h @ back1 @ T @ h @ p).reshape(4, 2)[:, 0].conj() * (h @ back1 @ T @ h @ p).reshape(4, 2)[:, 0]) - .5) * 2), float(abs(np.vdot(g0, g1)))])
# five gates: half a NOT
X = np.array([[0, 1], [1, 0]]); V = (np.eye(2) * (1 + 1j) + X * (1 - 1j)) / 2; P0, P1, I = np.diag([1, 0]), np.diag([0, 1]), np.eye(2); k3 = lambda *m: np.kron(np.kron(m[0], m[1]), m[2])
cu = lambda c, U: k3(P0, I, I) + k3(P1, I, U) if c == 0 else k3(I, P0, I) + k3(I, P1, U); cn = k3(P0, I, I) + k3(P1, X, I); T5 = cu(0, V) @ cn @ cu(1, V.conj().T) @ cn @ cu(1, V); ideal = np.eye(8)[[0, 1, 2, 3, 4, 5, 7, 6]]; R['five'] = float(abs(T5 - ideal).max()); R['half'] = float(abs(V @ V - X).max())
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps(R)); print('%.0f s' % (time.time() - t0))
