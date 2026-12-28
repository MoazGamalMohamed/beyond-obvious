"""toric.py OUT.json : Kitaev's toric code, written out as a full quantum state of 18 qubits (3 x 3 squares closed into a torus, one qubit on every edge), up to 2^18 amplitudes.
A qubit is 0 (no string on this edge) or 1 (a string). Rules: a node costs 2 if an odd number of strings ends on it; a square costs less when flipping its four edges leaves the state as it is.
The program only knows the two rules. It finds: how many lowest states there are; what a small field does to them; the state after an end of a string is carried round a square; the entanglement of a patch with the rest."""
import json
import sys
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

L = int(sys.argv[2]) if len(sys.argv) > 2 else 3
n = 2 * L * L; D = 1 << n; h = lambda x, y: 2 * ((y % L) * L + x % L); v = lambda x, y: h(x, y) + 1         # h: edge from node (x, y) to the right; v: upwards
stars = [[h(x, y), h(x - 1, y), v(x, y), v(x, y - 1)] for y in range(L) for x in range(L)]
squares = [[h(x, y), h(x, y + 1), v(x, y), v(x + 1, y)] for y in range(L) for x in range(L)]
mask = lambda e: int(sum(1 << b for b in e)); index = np.arange(D)
parity = lambda m: 1 - 2 * (np.bitwise_count((index & m).astype(np.uint64)).astype(np.int8) & 1)
flip = lambda psi, m: psi[index ^ m]


def energy_levels(field, seed, k):
    """lowest k levels of  - sum of nodes - sum of squares + a random field on every qubit"""
    rng = np.random.default_rng(seed); diag = -sum(parity(mask(s)).astype(float) for s in stars); a, b = field * rng.normal(size=n), field * rng.normal(size=n)
    if field: diag = diag + sum(a[q] * parity(1 << q) for q in range(n))
    m = [mask(p) for p in squares]

    def act(x):
        x = x.ravel(); y = diag * x
        for p in m: y -= x[index ^ p]
        if field:
            for q in range(n): y += b[q] * x[index ^ (1 << q)]
        return y
    return np.sort(eigsh(LinearOperator((D, D), act, dtype=float), k, which='SA', return_eigenvectors=False, ncv=40, tol=1e-9))


def entropy(psi, region):
    """entanglement entropy of the qubits in region with all others, from the singular values"""
    rest = [q for q in range(n) if q not in region]; a = psi.reshape((2,) * n); order = [n - 1 - q for q in list(region) + rest]; s = np.linalg.svd(a.transpose(order).reshape(1 << len(region), -1), compute_uv=False) ** 2; s = s[s > 1e-14]; return float(-(s * np.log(s)).sum())


def rank(rows):
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv: r ^= piv[h]
            else: piv[h] = r; break
    return len(piv)


def big_patch(size, a, b):
    """the same lowest state on a size x size torus; entropy (in ln 2) of the patch of a x b nodes with all edges that touch them, by counting independent rules (no state is written out)"""
    H = lambda x, y: 2 * ((y % size) * size + x % size); V = lambda x, y: H(x, y) + 1; nq = 2 * size * size; z, x_ = [], []
    for y in range(size):
        for x in range(size): z.append([H(x, y), H(x - 1, y), V(x, y), V(x, y - 1)]); x_.append([H(x, y), H(x, y + 1), V(x, y), V(x + 1, y)])
    z += [[H(0, y) for y in range(size)], [V(x, 0) for x in range(size)]]                                    # no string crosses either way: one of the four states
    region = {q for y in range(a) for x in range(b) for q in (H(x, y), H(x - 1, y), V(x, y), V(x, y - 1))}; around = 2 * (a + b)
    cut = lambda rows, o: [sum(1 << (q + o) for q in r if q in region) for r in rows]
    return len(region), around, rank(cut(z, 0)) + rank(cut(x_, 0)) - len(region)


if __name__ == '__main__':
    R = {}
    e = energy_levels(0, 0, 6); R['clean'] = (e - e[0]).round(8).tolist(); print('levels without field', R['clean'])
    R['field'] = []
    for f in (.05, .1, .2):
        w = energy_levels(f, 3, 6); R['field'].append(dict(f=f, levels=(w - w[0]).tolist())); print('field', f, 'levels', np.round(w - w[0], 5))
    psi = np.zeros(D); psi[0] = 1.                                                                          # start: no strings; then make every square indifferent
    for p in squares: psi = psi + flip(psi, mask(p))
    psi /= np.linalg.norm(psi); R['patterns'] = int((psi > 1e-12).sum()); print('patterns of closed strings in one lowest state:', R['patterns'])
    # an open string makes two ends (e); a marked square (m) is made by a sign on a cut; then the end is carried round the square
    loop = mask(squares[0]); m_line = 1 << v(1, 0)                                                           # signs on one edge: two marked squares, squares[0] and its neighbour
    marked = psi * parity(m_line); back = {}
    for name, state in (('empty', psi), ('marked', marked)):
        s = flip(state, 1 << h(0, 0)); s0 = s.copy()                                                         # one end of the string sits at node (1, 0)
        for q in (v(1, 0), h(0, 1), v(0, 0), h(0, 0)): s = flip(s, 1 << q)                                   # four steps round square 0
        back[name] = float(s0 @ s)
    R['round'] = back; print('overlap after a full circle:', back)
    R['entropy'] = []
    regions = {'one node': stars[4], 'one square': squares[4], 'one node and its corner square': sorted(set(stars[4] + squares[4]))}
    for name, g in regions.items():
        k = sum(1 for s in stars if 0 < len(set(s) & set(g)) < 4) ; full = sum(1 for s in stars if set(s) <= set(g)); S = entropy(psi, g) / np.log(2); R['entropy'].append(dict(name=name, qubits=len(g), S=S, nodes_cut=k)); print(name, len(g), 'qubits: S / ln 2 =', round(S, 6), ' nodes cut', k, 'inside', full)
    R['patches'] = []
    for a, b in ((1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (6, 6)):
        q, k, S = big_patch(14, a, b); R['patches'].append(dict(a=a, b=b, qubits=q, around=k, S=S)); print(a, 'x', b, 'nodes,', q, 'qubits, neighbours around', k, ' S / ln 2 =', S)
    json.dump(R, open(sys.argv[1], 'w'))
