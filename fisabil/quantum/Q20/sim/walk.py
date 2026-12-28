"""walk.py: a particle that walks on a line, step after step, on the full state. The formulas for the width and the speed are NOT used here.
Quantum step: Hadamard on the coin, then the coin state 0 moves one place to the right and 1 one place to the left. Random step: right or left with probability 1/2.
With lost phases: after each step the coin is measured with probability q (its state leaks to the world), averaged over many runs.
Use: python walk.py OUT.json"""
import json, sys
import numpy as np

S2 = 1 / np.sqrt(2)


def step(a, b): a, b = (a + b) * S2, (a - b) * S2; return np.roll(a, 1), np.roll(b, -1)


def quantum(n, start, q=0., runs=1, rng=None):
    """probabilities of the places after n steps and the width after every step; places -n ... n"""
    D = 2 * n + 3; x = np.arange(D) - n - 1; W = np.zeros(n + 1); P = np.zeros(D)
    for _ in range(runs):
        a, b = np.zeros(D, complex), np.zeros(D, complex); a[n + 1], b[n + 1] = start
        for k in range(1, n + 1):
            a, b = step(a, b)
            if q and rng.random() < q:                                              # the world learns the coin: only one of the two parts goes on
                w = np.sum(abs(a) ** 2)
                if rng.random() < w: a, b = a / np.sqrt(w), 0 * b
                else: a, b = 0 * a, b / np.sqrt(1 - w)
            p = abs(a) ** 2 + abs(b) ** 2; W[k] += p @ x ** 2
        P += p
    return (P / runs)[1:-1], np.sqrt(W / runs)


def random(n):
    p = np.zeros(2 * n + 3); p[n + 1] = 1; x = np.arange(2 * n + 3) - n - 1; W = [0.]
    for _ in range(n): p = (np.roll(p, 1) + np.roll(p, -1)) / 2; W.append(float(np.sqrt(p @ x ** 2)))
    return p[1:-1], W


if __name__ == '__main__':
    rng = np.random.default_rng(9); R = {}; s = (S2, 1j * S2)
    R['small'] = [quantum(k, (1, 0))[0].tolist() for k in (1, 2, 3, 4)]; R['small_random'] = [random(k)[0].tolist() for k in (1, 2, 3, 4)]
    p, w = quantum(100, s); R['q100'], R['w'] = p.tolist(), w.tolist(); p, w = random(100); R['r100'], R['wr'] = p.tolist(), w
    R['one100'] = quantum(100, (1, 0))[0].tolist(); R['lost'] = {str(q): quantum(100, s, q, 400, rng)[1].tolist() for q in (.03, .1, 1.)}
    R['reach'] = {'quantum': int(np.argmax(np.array(R['w']) >= 10)), 'random': 100}
    json.dump(R, open(sys.argv[1], 'w')); print('after 3 steps', np.round(R['small'][2], 4), 'random', R['small_random'][2]); print('width after 10, 24, 100: quantum', [round(R['w'][k], 2) for k in (10, 24, 100)], 'random', [round(R['wr'][k], 2) for k in (10, 24, 100)])
    x = np.arange(-100, 101); print('most probable place', x[np.argmax(R['q100'])], 'beyond 75:', sum(np.array(R['q100'])[abs(x) > 75]), 'random beyond 30:', sum(np.array(R['r100'])[abs(x) > 30])); print('lost phases, width after 100', {k: round(v[100], 1) for k, v in R['lost'].items()}, 'reach width 10 after', R['reach'])
