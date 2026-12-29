"""pages.py RESULTS_DIR OUT.json: the numbers that the pages of the film draw: the results of questions.py and the measured numbers of the papers (measured.json, each with its arXiv number).
Two small pieces are made again here from the same rules as in questions.py: the qubits touched by one check of the bicycle code, and the ten conditions of the optimization example with one of its best solutions."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
if __name__ == '__main__':
    from questions import CODES, bicycle, square
    D = json.load(open(f'{sys.argv[1]}/questions.json')); W = D['waves']; p, n, m, r = W['p'], W['n'], W['m'], W['r']
    X, Z = bicycle(*CODES['144'][:4]); near = lambda j: [int(j // 72), int(j % 72 // 6), int(j % 6)]       # which half, place along the ring of 12, place along the ring of 6
    checks = [[near(j) for j in np.nonzero(X[i])[0]] for i in (3 * 6 + 2, 8 * 6 + 1)]
    g = np.random.default_rng(7); F = np.array([sorted(g.permutation(p)[:r].tolist()) for _ in range(m)]); ok = np.zeros((m, p), int); ok[np.arange(m)[:, None], F] = 1
    N = p ** n; C = np.indices((p,) * n).reshape(n, -1); V = np.array([sum(C[j] * pow(t, j, p) for j in range(n)) % p for t in range(1, p)]); s = ok[np.arange(m)[:, None], V].sum(0)
    pick = lambda k: V[:, int(np.nonzero(s == k)[0][len(np.nonzero(s == k)[0]) // 2])].tolist()
    R = {'bursts': D['bursts']['rows'], 'codes': D['codes'], 'losses': D['losses'], 'checks': checks, 'smallest': [near(j) for j in D['codes']['144']['where']], 'waves': {k: W[k] for k in ('rows', 'random', 'ordinary', 'best')}, 'allowed': ok.tolist(), 'good': pick(8), 'poor': pick(4), 'top': pick(10), 'cats': D['cats']['table'], 'paper': json.load(open(os.path.join(HERE, 'measured.json')))}
    R.update(scan=[[0, 0], [1, 0]], stray={'angle': 0, 'E0': 0}, qaoa={'edges': [[0, 1]]})     # small examples that the drawings of earlier lectures need
    R.update(f='0110', ex=[5, 2, 7, 0, 7, 0, 5, 2], levels={'f01': 4.735, 'f12': 4.448}, show={'ways': [[], []]}, perfect={}, circuit={}, ising={}, steps={}, echo={}, hubbard={}, memory=[], ions={}, turn={}, whole={}, merge=[], rounds31={}, distil={}, grow={}, bill={}, cost={})
    json.dump(json.loads(json.dumps(R), parse_float=lambda v: float('%.5g' % float(v))), open(sys.argv[2], 'w'))
