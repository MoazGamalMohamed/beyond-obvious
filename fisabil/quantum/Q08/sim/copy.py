"""copy.py : what is the best that anybody can do with one photon in an unknown state? (Lecture 8, steps 1, 2 and 8)
python3 copy.py OUT.json
Two blind searches. The programs do not know the no-cloning theorem and do not know any limit; they only know states, unitary operations and squares of amplitudes.
  measure : any measurement on the qubit, with up to four outcomes, and one written answer for each outcome. The score is the fidelity of the answer.
  copy    : any unitary operation on the qubit, an empty second qubit and one helper qubit. The score is the fidelity of the two outputs with the input.
Both start from random numbers, change them at random and keep a change only when the score does not fall. The score is averaged over the six states of the satellite experiment; then the result is tested on random states."""
import json, sys
import numpy as np

rng = np.random.default_rng(8)
RUNS, STEPS, SHOW = 400, 6000, 60                                                 # number of searches, changes in each, distance of the kept points
h = 2 ** -.5; SIX = np.array([[1, 0], [0, 1], [h, h], [h, -h], [h, 1j * h], [h, -1j * h]])       # 0, 1, +, -, +i, -i
cx = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


def isometry(m):
    """columns of m (.., d, 2) made orthogonal and of length one, so that the operation keeps the sum of the probabilities"""
    a, b = m[..., 0], m[..., 1]; a = a / np.linalg.norm(a, axis=-1, keepdims=True); b = b - a * (a.conj() * b).sum(-1, keepdims=True); return np.stack([a, b / np.linalg.norm(b, axis=-1, keepdims=True)], -1)


def measure_score(p, states):
    """p = (r, 4, 2) the operation that spreads the state over four outcomes, (r, 4, 2) the written answers"""
    m, g = isometry(p[:, :4]), p[:, 4:]; g = g / np.linalg.norm(g, axis=-1, keepdims=True)
    prob = np.abs(np.einsum('rki,si->rsk', m, states)) ** 2; fid = np.abs(np.einsum('rki,si->rsk', g.conj(), states)) ** 2; return (prob * fid).sum(-1)


def copy_score(p, states, both=False):
    out = np.einsum('rki,si->rsk', isometry(p), states).reshape(len(p), len(states), 2, 2, 2)                     # copy A, copy B, helper
    A = (np.abs(np.einsum('si,rsijk->rsjk', states.conj(), out)) ** 2).sum((-1, -2)); B = (np.abs(np.einsum('sj,rsijk->rsik', states.conj(), out)) ** 2).sum((-1, -2)); return (A, B) if both else (A + B) / 2


def search(score, shape):
    p = cx(RUNS, *shape); best = score(p, SIX).mean(1); paths = [best]
    for k in range(STEPS):
        size = .5 * 10 ** (-2.6 * k / STEPS); q = p + size * cx(*p.shape) * (rng.random(p.shape) < .35); s = score(q, SIX).mean(1); ok = s >= best; p[ok] = q[ok]; best = np.maximum(best, s); p /= np.abs(p).max((1, 2), keepdims=True)
        if (k + 1) % SHOW == 0: paths.append(best)
    return p, best, np.array(paths).T


out = {'every': SHOW}; test = cx(20000, 2); test /= np.linalg.norm(test, axis=1, keepdims=True)
for name, score, shape in (('measure', measure_score, (8, 2)), ('copy', copy_score, (8, 2))):
    p, best, paths = search(score, shape); i = int(best.argmax()); f = score(p[i:i + 1], test)[0]
    out[name] = {'largest': float(best.max()), 'median': float(np.median(best)), 'paths': paths[:40].round(5).tolist(), 'test': [float(f.mean()), float(f.min()), float(f.max())]}
    print('%-8s largest fidelity %.4f, median of the searches %.4f; best one tested on 20000 random states: average %.4f, between %.4f and %.4f' % (name, best.max(), np.median(best), *out[name]['test']))
A, B = copy_score(p[i:i + 1], test, True); out['two'] = [float(A.mean()), float(B.mean())]; print('the two copies one by one: %.4f and %.4f' % tuple(out['two']))
# the controlled-NOT gate used as a copying machine: exact for 0 and 1, not for the others
cn = np.zeros((1, 8, 2), complex); cn[0, 0, 0] = cn[0, 6, 1] = 1; out['cnot'] = {'six': copy_score(cn, SIX)[0].tolist(), 'mean': float(copy_score(cn, test).mean())}; print('controlled-NOT as a copier: six states', np.round(out['cnot']['six'], 3), ' average %.4f' % out['cnot']['mean'])
json.dump(out, open(sys.argv[1], 'w'))
