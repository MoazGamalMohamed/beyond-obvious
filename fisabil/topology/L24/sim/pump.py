"""pump.py OUT.json : an electric field pushes the electrons of the whole crystal (step 2 of Lecture 24)

The building of ladder.py with flux phi = 1/q through every cell, B along +z. A field E along +z pushes every electron (charge -e): hbar dk_z/dt = -e E, so k_z(t) = k_0 - F t, F = e E c / hbar (radians per unit of time).
All states below the energy of the points are filled at the start. Every filled state is then moved by the equation of Schroedinger alone, i d psi/dt = H(k(t)) psi; no word about anomalies, taps or drains is put in.
    near the tap    electrons that are found above the energy of the points in the half ring k_z < 0, per cell
    near the drain  empty places below that energy in the half ring k_z > 0, per cell
    half ring       all electrons, deep ones too, whose k_z lies in the half ring of the tap, minus their number at the start
Formula (step 2): dn/dt = chi (e^2 / h^2) E.B, that is phi F / (2 pi) per cell and unit of time for the tap and the opposite for the drain.
across : the same push along x, so E.B = 0: nothing may cross.
film   : the mean energy <psi| H(k(t)) |psi> of the electrons of the highest filled levels while they are pushed (flux 1/24)."""
import json, sys, time
import numpy as np
from multiprocessing import Pool
from model import *

pi = np.pi; J = 1.


def ring(Nk): return np.where(np.arange(Nk) < Nk / 2, np.arange(Nk), np.arange(Nk) - Nk) * 2 * pi / Nk


def push(q, F, shift, Nk=192, m=4, across=False):
    """rates of the three counts, divided by the formula phi F / (2 pi)"""
    h = building(J); dk = 2 * pi / Nk / m; dt = dk / F; steps = int(round(shift / dk)); kz = ring(Nk); g = np.zeros((Nk, 3)); g[:, 2] = kz; E0, S = np.linalg.eigh(in_field(h, q, g)); full = E0 < 0; psi = S.copy(); out = []; tap, drain = kz < 0, kz > 0

    def step(k): w, u = np.linalg.eigh(in_field(h, q, k)); return np.einsum('jab,jb,jcb->jac', u, np.exp(-1j * w * dt), u.conj())
    if not across: k = np.zeros((Nk * m, 3)); k[:, 2] = (np.arange(Nk * m) - .5) * dk; U = step(k)                          # U[j] leads from the place j dk to (j - 1) dk, H is taken in the middle
    for j in range(steps + 1):
        if j % m == 0:                                                                                                       # all electrons stand on places of the ring again
            at = np.arange(Nk) if across else (np.arange(Nk) - j // m) % Nk; E, V = (E0, S) if not across else np.linalg.eigh(in_field(h, q, g - [j * dk, 0, 0])); occ = np.zeros_like(E0)
            occ[at] = ((abs(np.einsum('kab,kac->kbc', V[at].conj(), psi)) ** 2) * full[:, None, :]).sum(2); d = (occ - full).sum(1)
            out.append([j * dt, (occ * (E > 0))[tap].sum(), ((1 - occ) * (E < 0))[drain].sum(), d[tap].sum() + .5 * (d[0] + d[Nk // 2])])
        if j < steps: psi = np.einsum('kab,kbc->kac', step(g - [(j + .5) * dk, 0, 0]) if across else U[(np.arange(Nk) * m - j) % (Nk * m)], psi)
    o = np.array(out); i = len(o) // 4; return [q, F, 'across' if across else 'along'] + [float(np.polyfit(o[i:, 0], o[i:, c] / Nk / q, 1)[0] / (F / 2 / pi / q)) for c in (1, 2, 3)]


def film(q=24, F=.02, frames=48, Nk=96, every=2, keep=5):
    """mean energies of the electrons that start in the `keep` highest filled levels, at every second small step"""
    h = building(J); m = 8; dk = 2 * pi / Nk / m; dt = dk / F; k = np.zeros((Nk * m, 3)); k[:, 2] = (np.arange(Nk * m) - .5) * dk; w, u = np.linalg.eigh(in_field(h, q, k)); U = np.einsum('jab,jb,jcb->jac', u, np.exp(-1j * w * dt), u.conj())
    k[:, 2] += .5 * dk; H = in_field(h, q, k); E, S = np.linalg.eigh(H[::m]); n = (E < 0).sum(1); psi = np.stack([S[a][:, n[a] - keep:n[a]] for a in range(Nk)]); out = []
    for j in range(frames * every + 1):
        at = (np.arange(Nk) * m - j) % (Nk * m)
        if j % every == 0: out.append(np.einsum('kan,kab,kbn->kn', psi.conj(), H[at], psi).real.round(4).tolist())
        psi = np.einsum('kab,kbc->kac', U[at], psi)
    return dict(q=q, F=F, dk=dk * every, dt=dt * every, k0=ring(Nk).tolist(), E=out)


def one(a): return film() if a is None else push(*a[:3], **a[3])


if __name__ == '__main__':
    t0 = time.time(); jobs = [(12, .02, .5, {}), (16, .01, .5, dict(m=8)), (16, .02, .5, {}), (16, .04, .5, {}), (24, .02, .5, dict(Nk=96, m=8)), (12, .02, .3, dict(Nk=48, m=16, across=True)), None]
    with Pool(3) as p: R = p.map(one, jobs, chunksize=1)
    for r in R[:-1]: print('flux 1/%d, push %.2f %s B: measured rate / formula: electrons above the points near the tap %.4f, empty places near the drain %.4f, half ring of the tap %.4f' % (r[0], r[1], r[2], r[3], r[4], r[5]))
    json.dump(dict(table=R[:-1], film=R[-1]), open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
