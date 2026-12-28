"""pairs.py : a map of all pairs, and what happens when a third qubit is there (Lecture 6, steps 4, 5 and 7).
python3 pairs.py OUT.json

Every pair is measured twice, as in a laboratory: in the direction 0/1, and in the horizontal direction x (a Hadamard on each qubit, then 0/1). From the probabilities alone:
    E = P(same) - P(different),   one number for each direction, one point (E_z, E_x) for each pair.
The program knows no rule about independent pairs, about Bell states or about three qubits: it draws random states, applies gates to their amplitudes, and squares."""
import json, sys
import numpy as np

rng = np.random.default_rng(6); H = np.array([[1, 1], [1, -1]]) / 2 ** .5
gauss = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
unit = lambda v: v / np.sqrt((np.abs(v) ** 2).sum(-1, keepdims=True))


def point(t):
    """t: tables of amplitudes (..., 2, 2); the pair of numbers (E_z, E_x) from the squares of the amplitudes before and after the two Hadamard gates"""
    out = []
    for a in (t, np.einsum('ij,...jk,lk->...il', H, t, H)): p = np.abs(a) ** 2; out.append(p[..., 0, 0] + p[..., 1, 1] - p[..., 0, 1] - p[..., 1, 0])
    return np.stack(out, -1)


def alone(n):
    """independent pairs: a state for each qubit, any direction; for one half of them the two vectors lie in the plane of the two measurements"""
    a, b = unit(gauss(n, 2)), unit(gauss(n, 2)); k = n // 2; w = rng.uniform(0, 2 * np.pi, (2, k)); a[:k] = np.stack([np.cos(w[0]), np.sin(w[0])], -1); b[:k] = np.stack([np.cos(w[1]), np.sin(w[1])], -1); return np.einsum('ni,nj->nij', a, b)


def coins(n, m=3):
    """a coin (or a die) decides which independent pair is prepared: the numbers of the laboratory are averages"""
    p = point(alone(n * m)).reshape(n, m, 2)[:, rng.permutation(m)]; w = rng.dirichlet(np.ones(m), n); return (p * w[..., None]).sum(1)


def amount(rho):
    """amount of entanglement (concurrence) of a pair of qubits in any state: formula of W. K. Wootters, Phys. Rev. Lett. 80, 2245 (1998)"""
    y = np.array([[0, -1j], [1j, 0]]); yy = np.kron(y, y); e = np.linalg.eigvals(rho @ yy @ rho.conj() @ yy); l = np.sort(np.sqrt(np.clip(e.real, 0, None)), -1); return np.clip(l[..., 3] - l[..., 2] - l[..., 1] - l[..., 0], 0, None)


def three(psi):
    """psi (..., 2, 2, 2): amounts of entanglement of the first qubit with the second and with the third"""
    r12 = np.einsum('...abc,...dec->...abde', psi, psi.conj()); r13 = np.einsum('...abc,...dbe->...acde', psi, psi.conj()); s = psi.shape[:-3] + (4, 4); return amount(r12.reshape(s)), amount(r13.reshape(s))


if __name__ == '__main__':
    n = 20000; out = {'n': n}; bell = np.array([[[1, 0], [0, 1]], [[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, 1], [-1, 0]]]) / 2 ** .5; tag = ['Phi+', 'Phi-', 'Psi+', 'Psi-']
    sets = {'alone': point(alone(n)), 'coins': coins(n), 'any': point(unit(gauss(n, 4)).reshape(n, 2, 2))}
    for k, p in sets.items(): s = np.abs(p).sum(-1); out[k] = {'largest': float(s.max()), 'over': int((s > 1 + 1e-12).sum()), 'points': [[round(float(x), 3), round(float(y), 3)] for x, y in p[:: n // 1500]]}; print('%-6s largest |E_z| + |E_x| = %.5f, %d of %d pairs above 1' % (k, s.max(), out[k]['over'], n))
    out['bell'] = {t: [float(x) for x in point(b)] for t, b in zip(tag, bell)}; print({t: [round(x, 3) for x in v] for t, v in out['bell'].items()})
    half = point(np.array([[[1, 0], [0, 0]], [[0, 0], [0, 1]]], float)).mean(0); out['coin'] = [float(x) for x in half]; print('coin (00 or 11):', out['coin'])
    # a third qubit takes note of the first one: its two states move apart, from the same state to opposite states
    path = []
    for g in np.linspace(0, np.pi / 2, 19):
        psi = np.zeros((2, 2, 2)); psi[0, 0] = [1, 0]; psi[1, 1] = [np.cos(g), np.sin(g)]; psi /= 2 ** .5; p = sum(point(psi[:, :, c]) for c in (0, 1)); c12, c13 = three(psi); path.append([float(np.degrees(g)), float(p[0]), float(p[1]), float(c12), float(c13)])
    out['path'] = path; print('third qubit takes note: from', np.round(path[0][1:], 3), 'to', np.round(path[-1][1:], 3))
    # three qubits in random states
    m = 20000; psi = unit(gauss(m, 8)).reshape(m, 2, 2, 2); k = m // 2; w = np.zeros((k, 2, 2, 2), complex); g = unit(gauss(k, 4)); w[:, 0, 0, 0], w[:, 1, 0, 0], w[:, 0, 1, 0], w[:, 0, 0, 1] = g.T; psi[:k] = w      # one half: only the four results with at most one 1
    a, b = three(psi); s = a ** 2 + b ** 2; out['share'] = {'n': m, 'largest': float(s.max()), 'over': int((s > 1 + 1e-9).sum()), 'points': [[round(float(x), 3), round(float(y), 3)] for x, y in np.stack([a ** 2, b ** 2], -1)[:: m // 2000]]}
    print('three qubits: largest C12^2 + C13^2 = %.6f, %d of %d above 1' % (s.max(), out['share']['over'], m))
    ghz = np.zeros((2, 2, 2)); ghz[0, 0, 0] = ghz[1, 1, 1] = 2 ** -.5; ww = np.zeros((2, 2, 2)); ww[1, 0, 0] = ww[0, 1, 0] = ww[0, 0, 1] = 3 ** -.5; prod = np.zeros((2, 2, 2)); prod[0, 0, 0] = prod[1, 1, 0] = 2 ** -.5
    out['named'] = {k: [float(x) ** 2 for x in three(v)] for k, v in (('GHZ', ghz), ('W', ww), ('pair', prod))}; print(out['named'])
    json.dump(out, open(sys.argv[1], 'w'))
