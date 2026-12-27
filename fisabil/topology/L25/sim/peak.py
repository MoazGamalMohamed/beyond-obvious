"""peak.py OUT.json : the conductance of the two rooms, measured at both ends (the experiment of Dvir et al., Nature 614, 445 (2023), with their numbers)

Room 1 is touched by the left wire, room 2 by the right one; both wires have one channel and let an electron escape from its room at the rate Gam / hbar. The superconductor between the rooms is grounded.
    G(E) = (E - H + i Gam / 2)^(-1) with the matrix H of Bogoliubov and de Gennes (electron in room 1, 2, hole in room 1, 2),   S = 1 - i Gam G
    conductance of one wire = (e^2/h) (1 - |S_ee|^2 + |S_he|^2) at E = eV, averaged over the heat of the wires (- df/dE)
lines  three settings: both rooms at zero, only room 2 moved, both moved
maps   the two conductances for every voltage while room 2 alone is moved, and while both are moved together
Formulas to be tested: at zero voltage and zero temperature the peak of one half goes to 2 e^2/h for a weak contact, Gam << t; when both rooms are moved by mu the peaks stand at +- (sqrt(mu^2 + t^2) - t) = mu^2 / 2t.
Energies in micro electronvolts."""
import json, sys
import numpy as np
from model import bogo

T, GAM, KT = 12., 4., 86.17 * .045                                               # t = Delta, width of the contact, 45 millikelvin
R = dict(t=T, Gam=GAM, kT=KT)


def cold(mu1, mu2, V, t=T, D=T, g=GAM):
    """conductance of both wires at zero temperature, in e^2/h"""
    H = bogo([mu1, mu2], t, D); E = np.asarray(V, float); G = np.linalg.inv(E[:, None, None] * np.eye(4) - H + .5j * g * np.eye(4)); return [1 - abs(1 - 1j * g * G[:, j, j]) ** 2 + abs(g * G[:, j + 2, j]) ** 2 for j in (0, 1)]


def warm(mu1, mu2, V, kT=KT, **k):
    x = np.linspace(-9, 9, 181); w = 1 / (4 * np.cosh(x / 2) ** 2); w /= w.sum(); return [np.array([float(w @ c) for c in np.array(q).reshape(len(V), -1)]) for q in cold(mu1, mu2, (np.asarray(V)[:, None] + kT * x).ravel(), **k)]


if __name__ == '__main__':
    print('height at zero voltage, zero temperature, for contacts of width 10, 4, 1, .1:', [round(float(cold(0, 0, [0.], g=g)[0][0]), 5) for g in (10., 4., 1., .1)], ' -> 2')
    V = np.linspace(-100, 100, 161); R['V'] = V.tolist(); R['lines'] = {}
    for name, a, b in (('none', 0, 0), ('one', 0, 40.), ('both', 40., 40.)): L, Q = warm(a, b, V); R['lines'][name] = dict(mu=[a, b], left=L.round(4).tolist(), right=Q.round(4).tolist()); print('%-5s at zero voltage: left %.2f, right %.2f (2 e^2/h = 2)' % (name, L[80], Q[80]))
    M = np.linspace(-60, 60, 81); R['mu'] = M.tolist(); R['maps'] = {}
    for name, f in (('one', lambda m: (0., m)), ('both', lambda m: (m, m))):
        z = [warm(*f(m), V) for m in M]; R['maps'][name] = dict(left=np.array([q[0] for q in z]).round(3).tolist(), right=np.array([q[1] for q in z]).round(3).tolist())
    fine = np.linspace(0, 40, 8001); rows = []
    for m in (6., 12., 18., 24., 30.): L, Q = cold(m, m, fine, g=.2); rows.append([m, float(fine[np.argmax(L)]), float(np.sqrt(m * m + T * T) - T)])
    R['split'] = rows; print('both moved: place of the peak and formula', rows); L, Q = cold(0, 20., fine, g=.2); print('only room 2 moved by 20: the peaks stand at', float(fine[np.argmax(L)]), float(fine[np.argmax(Q[:2000])])); R['stay'] = [float(fine[np.argmax(L)]), float(fine[np.argmax(Q[:2000])])]
    json.dump(R, open(sys.argv[1], 'w'))
