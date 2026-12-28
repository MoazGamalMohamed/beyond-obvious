"""listener.py OUT.json : a blind search for the best listener.
The listener lets every photon meet a small quantum memory of her own (two qubits), keeps the memory, and sends the photon on. After the sender and the receiver have told each other their directions, she measures her memory in the best way.
The program changes the meeting (any map from one qubit to three qubits that keeps the lengths) at random at the start, then step by step, to make (share of bits that she guesses) - weight * (share of errors that she causes) as large as possible. It knows no formula for the trade-off.
Change WEIGHTS and STARTS."""
import json, sys, time
import numpy as np
from scipy.optimize import minimize
WEIGHTS, STARTS = [.05, .15, .3, .5, .75, 1.05, 1.5, 2.2, 3.5, 6.], 3
h = 2 ** -.5; STATES = {'z': (np.array([1, 0.]), np.array([0, 1.])), 'x': (np.array([h, h]), np.array([h, -h]))}


def meeting(v):
    """16 complex numbers -> a map from the photon to photon x memory that keeps the lengths"""
    A = (v[:16] + 1j * v[16:]).reshape(8, 2); w, U = np.linalg.eigh(A.conj().T @ A); return A @ (U / np.sqrt(w)) @ U.conj().T


def judge(V):
    """share of errors at the receiver, share of bits that the listener guesses, averaged over the two directions"""
    err, guess = 0., 0.
    for s in STATES.values():
        out = [(V @ q).reshape(2, 4) for q in s]; err += sum(np.linalg.norm(s[1 - b] @ out[b]) ** 2 for b in (0, 1)) / 4
        rho = [o.T @ o.conj() for o in out]; guess += (.5 + .25 * np.abs(np.linalg.eigvalsh(rho[0] - rho[1])).sum()) / 2      # the best measurement that tells two states of the memory apart (Helstrom)
    return err, guess


t0 = time.time(); rng = np.random.default_rng(4); out = []
for w in WEIGHTS:
    best = max((minimize(lambda v: (lambda e, g: w * e - g)(*judge(meeting(v))), rng.normal(size=32), method='L-BFGS-B', options={'maxiter': 400}) for _ in range(STARTS)), key=lambda r: -r.fun); e, g = judge(meeting(best.x)); out.append([w, float(e), float(g)]); print(w, round(e, 4), round(g, 4), 'formula', round(.5 + (e * (1 - e)) ** .5, 4), flush=True)
some = [judge(meeting(rng.normal(size=32))) for _ in range(3000)]; json.dump({'best': out, 'random': [[float(a), float(b)] for a, b in some]}, open(sys.argv[1], 'w')); print('%.1f s' % (time.time() - t0))
