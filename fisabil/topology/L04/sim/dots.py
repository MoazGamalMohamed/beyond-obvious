"""dots.py OUT : two electrons in a wire, three knobs, two touching points (Lecture 4; Scheruebl et al., Commun. Phys. 2, 108 (2019)).
Each electron sits in its own part of the wire; the knobs are the three components of the magnetic field B. Four states:
   H(B) = mu_B B.g1.s1 + mu_B B.g2.s2 + s1.J.s2          s1, s2 = arrows of the electrons (sigma/2); g1, g2, J = tables of 3 x 3 numbers that the wire decides
The coupling of the electrons to the wire turns the arrow of one electron against the other about an axis u by an angle g; besides that both g tables and J may be changed at random.
  map     distance of the two lowest levels on the sphere |B| = B_0 and along two directions, one general and the good one
  find    search for all places with no gap from many starting points; none is told where to look
  guard   the wire is changed little by little: where the two points go, the gap that is left there, and the gap in the original places
  count   the integer of every point on a small sphere and of both on a large sphere, from the phases of the lowest state between neighbouring points (method of Fukui, Hatsugai, Suzuki), sign: +1 for one electron
  many    the claim of the paper: two points in more than 99 percent of random wires with weak coupling to the wire
Numbers: J = 0.055 meV and B_0 = 70 mT, good direction 130 degrees from z in the plane y z (all from the paper)."""
import sys, json, time, numpy as np
from scipy.optimize import minimize
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/dots'; quick = 'quick' in sys.argv
P = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); I = np.eye(2); S1 = np.array([np.kron(p, I) for p in P]) / 2; S2 = np.array([np.kron(I, p) for p in P]) / 2; SS = np.einsum('iab,jbc->ijac', S1, S2); MU = .05788; J0 = .055; B0 = .070; G0 = J0 / MU / B0


def turn(u, a): u = np.array(u) / np.linalg.norm(u); K = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
def wire(u, a, s=0, g=None):                                                            # tables of a wire; s = size of the random change
    r = (lambda: np.eye(3) + s * g.normal(size=(3, 3))) if s else (lambda: np.eye(3)); return G0 * r(), G0 * r(), J0 * turn(u, a) @ r()
def H(W, B):
    B = np.asarray(B, float)
    if W is None: return MU * G0 * np.tensordot(B, P, 1) / 2                             # one electron alone
    return MU * (np.tensordot(B @ W[0], S1, 1) + np.tensordot(B @ W[1], S2, 1)) + np.tensordot(W[2], SS, ((0, 1), (0, 1)))
def gap(W, B): e = np.linalg.eigvalsh(H(W, B)); return e[..., 1] - e[..., 0]


def seek(W, B, again=0):                                                                 # walk downhill to the smallest gap; if it stops above zero, start again beside the place, up to `again` times
    x = np.asarray(B) / B0; h = .05
    for t in range(again + 1):
        r = minimize(lambda b: 1e4 * gap(W, b * B0) ** 2, x, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-26, maxiter=1500, initial_simplex=np.vstack([x, x + h * np.eye(3)]))); d = float(gap(W, r.x * B0))
        if d < 1e-9: break
        x = r.x; h *= -1.7
    return r.x * B0, d
def find(W, g, n):                                                                       # all touching points that n searches from random places reach
    Z = []
    for _ in range(n):
        v = g.normal(size=3); b, d = seek(W, v / np.linalg.norm(v) * B0 * g.uniform(.4, 2)); 
        if d < 1e-9 and all(np.linalg.norm(b - z) > 1e-6 for z in Z): Z.append(b)
    return Z
def count(W, c, r, N=16):                                                                # flux of the phases of the lowest state through a sphere / 2 pi
    b, f = np.meshgrid(np.linspace(0, np.pi, N + 1), np.linspace(0, 2 * np.pi, 2 * N + 1), indexing='ij'); u = np.stack([np.sin(b) * np.cos(f), np.sin(b) * np.sin(f), np.cos(b)], -1); X = np.array([[H(W, c + r * x) for x in row] for row in u]); v = np.linalg.eigh(X)[1][..., 0]
    v[0] = v[0, 0]; v[-1] = v[-1, 0]; v[:, -1] = v[:, 0]; o = lambda a, b: (a.conj() * b).sum(-1); return float(-np.angle(o(v[:-1, :-1], v[1:, :-1]) * o(v[1:, :-1], v[1:, 1:]) * o(v[1:, 1:], v[:-1, 1:]) * o(v[:-1, 1:], v[:-1, :-1])).sum() / 2 / np.pi)


if __name__ == '__main__':
    t0 = time.time(); g = np.random.default_rng(5); th = np.radians(130); u = np.array([0, np.sin(th), np.cos(th)]); W = wire(u, 1.1); out = dict(B0=B0, J=J0)
    Z = sorted(find(W, g, 12 if quick else 40), key=lambda z: z[2]); print('touching points (mT): ' + '; '.join('(%.1f, %.1f, %.1f), |B| = %.1f, gap %.0e meV' % (*(1e3 * z), 1e3 * np.linalg.norm(z), gap(W, z)) for z in Z)); out['points'] = [z.tolist() for z in Z]
    b, f = np.meshgrid(np.linspace(0, np.pi, 46 if quick else 91), np.linspace(-np.pi, np.pi, 91 if quick else 181), indexing='ij'); D = np.array([[gap(W, B0 * np.array([np.sin(x) * np.cos(y), np.sin(x) * np.sin(y), np.cos(x)])) for x, y in zip(p, q)] for p, q in zip(b, f)]); np.savez_compressed(OUT + '.npz', gap=D.astype(np.float32), theta=b[:, 0], phi=f[0])
    print('on the sphere |B| = B_0: part of the directions with a gap below 5 percent of J: %.4f' % float((np.sin(b) * (D < .05 * J0)).sum() / np.sin(b).sum())); x = np.linspace(0, .14, 141); v = np.array([0, np.sin(np.radians(60)), np.cos(np.radians(60))]); out['B'] = x.tolist(); out['good'] = [np.linalg.eigvalsh(H(W, a * u)).tolist() for a in x]; out['other'] = [np.linalg.eigvalsh(H(W, a * v)).tolist() for a in x]; print('direction 60 degrees: smallest gap %.4f meV; direction 130 degrees: %.1e meV' % (min(gap(W, a * v) for a in x), gap(W, Z[0])))
    out['one'] = count(None, np.zeros(3), B0); q = [count(W, z, .1 * B0) for z in Z]; out['Q'] = q; out['Qall'] = count(W, np.zeros(3), 3 * B0); out['Q0'] = count(W, np.zeros(3), .3 * B0); print('one electron alone, touching at B = 0: %+.3f' % out['one']); print('integers of the two points: ' + ', '.join('%+.3f' % a for a in q) + '; both inside: %+.3f; none inside: %+.3f' % (out['Qall'], out['Q0']))
    r = np.random.default_rng(9); R = [r.normal(size=(3, 3)) for _ in range(3)]; out['s'] = []; out['move'] = []; out['left'] = []; out['old'] = []; z = Z[-1]                     # guard: the same change, growing
    for s in np.linspace(0, .15, 16 if quick else 31): w = (G0 * (np.eye(3) + s * R[0]), G0 * (np.eye(3) + s * R[1]), W[2] + J0 * s * R[2]); z, d = seek(w, z, 6); out['s'].append(float(s)); out['move'].append(z.tolist()); out['left'].append(d); out['old'].append(float(gap(w, Z[-1])))
    print('the wire changed by up to %.0f percent: the point moves by %.1f mT, the gap left in it is at most %.0e meV; in its old place the gap opens to %.4f meV; its integer at the end: %+.3f' % (100 * s, 1e3 * np.linalg.norm(z - Z[-1]), max(out['left']), out['old'][-1], count(w, z, .05 * B0)))
    n = 0; M = 10 if quick else 60
    for _ in range(M): v = g.normal(size=3); w = wire(v, g.uniform(.1, 1.4), .05, g); n += len(find(w, g, 14)) == 2
    out['many'] = [n, M]; print('random wires with exactly two touching points: %d of %d' % (n, M)); json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
