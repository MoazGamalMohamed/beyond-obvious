"""code.py OUT.json : the three-qubit code with all its amplitudes: 3 qubits that hold the state and 2 helper qubits (32 complex numbers).
Every gate, every error and every measurement of a helper is carried out on the amplitudes. No formula of the lecture is used.
   flips     each of the three qubits is flipped with probability p; loss = 1 - |<state|result>|^2, mean over random states and errors; also without the code
   angle     a rotation about x by the angle a on one qubit, and on all three; after the measurement the state is repaired
   phase     sign errors (Z) with probability p, for the code and for its twin made with Hadamard gates
   steps     one hundred rotations by 2 degrees, one after another: do the small angles add up?
   look      what one of the three qubits tells about the state, and what the two helpers tell"""
import json, sys, time
import numpy as np
g = np.random.default_rng(24); t0 = time.time(); H = np.array([[1, 1], [1, -1]]) / 2 ** .5; X = np.array([[0, 1], [1, 0]], complex); Z = np.diag([1, -1]).astype(complex)
def one(S, U, q):                                                              # S: (shots, 2,2,2,2,2); U: one matrix or one for every shot
    S = np.moveaxis(S, q + 1, -1); S = np.einsum('n...j,nij->n...i', S, U) if U.ndim == 3 else S @ U.T; return np.moveaxis(S, -1, q + 1)
def cnot(S, c, t): S = np.moveaxis(S, (c + 1, t + 1), (1, 2)).copy(); S[:, 1] = S[:, 1, ::-1]; return np.moveaxis(S, (1, 2), (c + 1, t + 1))
def measure(S, q):
    S = np.moveaxis(S, q + 1, 1); P1 = (abs(S[:, 1]) ** 2).sum((1, 2, 3, 4)); m = g.random(len(S)) < P1; T = np.zeros_like(S); n = np.arange(len(S)); T[n, m.astype(int)] = S[n, m.astype(int)]; T /= np.sqrt(np.where(m, P1, 1 - P1))[:, None, None, None, None, None]; return np.moveaxis(T, 1, q + 1), m
def when(m, U): return np.where(m[:, None, None], U, np.eye(2))                # the matrix U in the shots where m is true
def start(n): v = g.normal(size=(n, 2)) + 1j * g.normal(size=(n, 2)); v /= np.linalg.norm(v, axis=1)[:, None]; S = np.zeros((n, 2, 2, 2, 2, 2), complex); S[:, 0, 0, 0, 0, 0], S[:, 1, 0, 0, 0, 0] = v.T; return S, v
def encode(S, twin): S = cnot(cnot(S, 0, 1), 0, 2); return one(one(one(S, H, 0), H, 1), H, 2) if twin else S
def rounds(S, twin):
    """the two helpers (3 and 4) measure the parities of 0,1 and 1,2; then the qubit that they name is repaired"""
    for h, pair in ((3, (0, 1)), (4, (1, 2))):
        if twin: S = one(S, H, h); S = cnot(cnot(S, h, pair[0]), h, pair[1]); S = one(S, H, h)
        else: S = cnot(cnot(S, pair[0], h), pair[1], h)
    S, a = measure(S, 3); S, b = measure(S, 4); F = Z if twin else X
    for q, w in ((0, a & ~b), (1, a & b), (2, ~a & b)): S = one(S, when(w, F), q)
    return S, a, b
def loss(S, v, a, b, twin):
    G, _ = np.zeros_like(S), 0; G[:, 0, 0, 0, 0, 0], G[:, 1, 0, 0, 0, 0] = v.T; G = encode(G, twin); n = np.arange(len(S)); d = S[n, :, :, :, a.astype(int), b.astype(int)]; w = G[:, :, :, :, 0, 0]; return 1 - abs((w.conj() * d).sum((1, 2, 3))) ** 2
def run(n, err, twin=False):
    S, v = start(n); S = encode(S, twin); S = err(S); S, a, b = rounds(S, twin); return loss(S, v, a, b, twin), a, b
flip = lambda p, F: lambda S: one(one(one(S, when(g.random(len(S)) < p, F), 0), when(g.random(len(S)) < p, F), 1), when(g.random(len(S)) < p, F), 2)
def bare(n, p, F): S, v = start(n); w = v @ F.T; return (np.where(g.random(n) < p, 1 - abs((v.conj() * w).sum(1)) ** 2, 0)).mean()
def lost(L): return float((L > 1e-9).mean())                                    # how often the state is not the one we stored
R = {'flips': [], 'phase': [], 'angle': [], 'single': []}
for p in (.02, .05, .1, .15, .2, .3, .4, .5, .6): a = np.concatenate([run(20000, flip(p, X))[0] for _ in range(4)]); R['flips'].append([p, lost(a), float(a.mean()), float(bare(80000, p, X))])
for p in (.02, .05, .1, .15, .2, .3): a, b = run(40000, flip(p, Z))[0], run(40000, flip(p, Z), True)[0]; R['phase'].append([p, lost(a), lost(b)])
for p in (.05, .1, .2): R.setdefault('twinx', []).append([p, lost(run(40000, flip(p, X), True)[0])])
rx = lambda d: np.array([[np.cos(np.radians(d) / 2), -1j * np.sin(np.radians(d) / 2)], [-1j * np.sin(np.radians(d) / 2), np.cos(np.radians(d) / 2)]])
for d in (5, 10, 20, 30, 45, 60, 90, 120, 150, 180): L, a, b = run(20000, lambda S: one(S, rx(d), 0)); R['single'].append([d, float((a & ~b).mean()), float(L.max())])
for d in (10, 20, 30, 45, 60): L, a, b = run(40000, lambda S: one(one(one(S, rx(d), 0), rx(d), 1), rx(d), 2)); S, v = start(40000); w = v @ rx(d).T; R['angle'].append([d, float(L.mean()), float((1 - abs((v.conj() * w).sum(1)) ** 2).mean())])
S, v = start(20000); S = encode(S, False); T, m = measure(S, 0); keep = abs((S.conj() * T).reshape(len(S), -1).sum(1)) ** 2; _, a, b = run(20000, lambda S: S); R['look'] = {'after_measuring_one': float(keep.mean()), 'helpers_say_error': float((a | b).mean()), 'table': []}
for q in range(3): L, a, b = run(200, lambda S: one(S, X, q)); R['look']['table'].append([q + 1, sorted({(int(x), int(y)) for x, y in zip(a, b)}), float(L.max())])
# one hundred small rotations by 2 degrees about x, all in the same direction: without the code, and with a measurement of the helpers after every one
n = 4000; S, v = start(n); w = v @ np.linalg.matrix_power(rx(2), 100).T; S = encode(S, False); G = S.copy(); F = np.zeros(n)
for _ in range(100):
    S, a, b = rounds(one(S, rx(2), 0), False); F += a | b
    for h, m in ((3, a), (4, b)): S = one(S, when(m, X), h)                     # the helpers go back to 0
R['steps'] = {'flips': float(F.mean()), 'loss_code': float((1 - abs((G.conj() * S).reshape(n, -1).sum(1)) ** 2).max()), 'loss_bare': float((1 - abs((v.conj() * w).sum(1)) ** 2).mean())}
json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0)); [print(k, v) for k, v in R.items()]
