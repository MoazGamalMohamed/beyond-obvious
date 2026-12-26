"""sea.py OUT.json: a magnet whose band is only partly full (sheet 1). What does the whole sea of electrons give to the Hall conductivity?

1. curve    the Hall conductivity against the number of electrons per house, three ways that share no step:
            sum     the curvature of all occupied states, from the velocities (sheet.bands)
            push    every occupied state is pushed along + x with Schroedinger's equation in time; the mean of their velocities along y is the current. No curvature is used.
            shore   the phase of the state that is carried once round the border of the sea (products of overlaps, Lecture 6), over 2 pi. No state inside the sea is used. (Up to 0.23 electrons per house: one round pool in the lowest band.)
            Theory near the bottom of the band: (1/2) (J / sqrt(J^2 + s^2 k_F^2) - 1), k_F the radius of the sea.
2. two      the Hall conductivity at a fixed number of electrons against the strength s of the bridge that turns the spin, and against the strength J of the magnet. Theory: zero when either is zero.
   both     the same for all pairs (J, s) between 0 and 2.
3. turn     the magnet's arrow is turned from up to down.
4. hole     a band whose curvature adds up to the integer 1, from which a few electrons are taken. The sum over the sea and the phase round the border of the hole: the border does not know the integer.
5. profile  the curvature of the lowest band along k_x. Theory near the centre: -s^2 J / (2 (s^2 k^2 + J^2)^(3/2)).
Units of sheet.py; t = J = s = 1. Conductivities in e^2 / h."""
import json, sys, time
import numpy as np
from sheet import one, grid, bands, hall, arrow, SX, S0

UP = arrow(0, 0)


def level(E, n): """highest occupied energy for n electrons per house"""; z = np.sort(E.ravel()); return float(z[max(0, round(n * E[..., 0].size) - 1)] + 1e-12)


def pushed(ns, N=120, F=.0004, T=140., DT=.06, **q):
    """current along y of all states below the level, for each number of electrons in ns, when all states are pushed along + x; the push comes smoothly in the first 60 units of time, then the mean over the rest"""
    X, Y = grid(N); E, U = np.linalg.eigh(one(X, Y, **q)); full = [E < level(E, n) for n in ns]; k, out, step = 0., [], 1e-5; P = np.swapaxes(U, -1, -2).astype(complex)       # P[..., state, amplitude]
    for i in range(round(T / DT)):
        tau = (i + .5) * DT; f = F * (np.sin(np.pi / 2 * min(1, tau / 60))**2); H = one(X + k + f * DT / 2, Y, **q); a = (H[..., 0, 0] + H[..., 1, 1]).real / 2; h = H - a[..., None, None] * S0; d = np.sqrt(-np.linalg.det(h).real)
        step_ = np.exp(-1j * a * DT)[..., None, None] * (np.cos(d * DT)[..., None, None] * S0 - 1j * (np.sin(d * DT) / d)[..., None, None] * h); P = P @ np.swapaxes(step_, -1, -2); k += f * DT                                                            # exact step for two states
        if tau > 80 and i % 40 == 0: V = (one(X + k, Y + step, **q) - one(X + k, Y - step, **q)) / (2 * step); v = np.einsum('...sa,...ab,...sb->...s', P.conj(), V, P, optimize=True).real; out.append([(v * z).sum() / N**2 / f for z in full])
    return (np.mean(out, 0) * 2 * np.pi).tolist()                                                                                                                  # current per push, times h/e^2 for unit charge


def shore(n, M=UP, N=400, turns=720, **q):
    """phases round the border of the sea for a sea that is one round pool in the lowest band"""
    X, Y = grid(N); E = np.linalg.eigvalsh(one(X, Y, M, **q)); mu = level(E, n); a = np.arange(turns) * 2 * np.pi / turns; lo, hi = np.zeros(turns), np.full(turns, np.pi - 1e-3); en = lambda r: np.linalg.eigvalsh(one(r * np.cos(a), r * np.sin(a), M, **q))[..., 0]
    for _ in range(40): mid = (lo + hi) / 2; b = en(mid) < mu; lo, hi = np.where(b, mid, lo), np.where(b, hi, mid)
    u = np.linalg.eigh(one(lo * np.cos(a), lo * np.sin(a), M, **q))[1][..., 0]; return float(-np.angle(np.prod((u.conj() * np.roll(u, -1, 0)).sum(-1))) / (2 * np.pi)), float(lo.mean())


def hole(out, N=400, turns=720, J=-1., B=-1.):
    """a magnet whose strength changes over the momentum cake, J(k) = J - B (2 - cos k_x - cos k_y): the lower band has the integer number of Lecture 13. The hole is a round pool about the centre."""
    H = lambda a, b: one(a, b, t=-.3, J=0.) - (J - B * (2 - np.cos(a) - np.cos(b)))[..., None, None] * np.diag([1., -1]); X, Y = grid(N); E, _, F, _ = bands(H, X, Y); mu = level(E[..., :1], 1 - out)
    a = np.arange(turns) * 2 * np.pi / turns; lo, hi = np.zeros(turns), np.full(turns, 2.); at = lambda r: H(r * np.cos(a), r * np.sin(a))
    for _ in range(40): mid = (lo + hi) / 2; b = np.linalg.eigvalsh(at(mid))[..., 0] > mu; lo, hi = np.where(b, mid, lo), np.where(b, hi, mid)
    u = np.linalg.eigh(at(lo))[1][..., 0]; phase = float(-np.angle(np.prod((u.conj() * np.roll(u, -1, 0)).sum(-1))) / (2 * np.pi)); w = (2 * np.pi / N)**2 / (2 * np.pi); return [out, float(F[..., 0].sum() * w), float((F[..., 0] * (E[..., 0] < mu)).sum() * w), -phase]


if __name__ == '__main__':
    t0 = time.time(); R = {}; X, Y = grid(400); E, _, C, _ = bands(lambda a, b: one(a, b), X, Y); n = np.linspace(.01, 1.99, 100); R['curve'] = [[float(x), hall(E, C, level(E, x))] for x in n]
    m = np.sort(E[..., 0].ravel()), np.sort(E[..., 1].ravel()); R['bands'] = [float(z) for z in (m[0][0], m[0][-1], m[1][0], m[1][-1])]; print('bands', np.round(R['bands'], 3)); print('largest value %.3f at %.2f electrons per house' % max((abs(b), a) for a, b in R['curve']))
    ns = (.1, .2, .5, .7, 1., 1.3, 1.6, 1.8); R['push'] = [[x, p, hall(E, C, level(E, x))] for x, p in zip(ns, pushed(ns))]; print('electrons, pushed, summed:', np.round(R['push'], 4).tolist())
    R['shore'] = [[x, *shore(x), hall(E, C, level(E, x))] for x in (.02, .05, .1, .15, .2, .23)]; print('electrons, shore, radius, summed:', np.round(R['shore'], 4).tolist())
    R['low'] = [[x, .5 * (1 / np.sqrt(1 + 4 * np.pi * x) - 1)] for x in np.linspace(0, .3, 31)]
    two = []
    for v in np.linspace(0, 2, 21):
        e1, _, c1, _ = bands(lambda a, b: one(a, b, s=v), X[::2, ::2], Y[::2, ::2]); e2, _, c2, _ = bands(lambda a, b: one(a, b, J=v), X[::2, ::2], Y[::2, ::2]); two.append([float(v), hall(e1, c1, level(e1, .2)), hall(e2, c2, level(e2, .2))])
    R['two'] = two; print('strength, only s changes, only J changes:', np.round(two[::5], 4).tolist())
    v = np.linspace(0, 2, 21); x, y = X[::4, ::4], Y[::4, ::4]; R['both'] = dict(v=v.tolist(), s=[])                                                                       # rows J, columns s
    for J in v: R['both']['s'].append([hall(e, c, level(e, .2)) for e, _, c, _ in (bands(lambda a, b: one(a, b, J=J, s=s), x, y) for s in v)])
    b = np.array(R['both']['s']); print('both strengths: largest amount %.3f at J = %.1f, s = %.1f; without the magnet %.1e, without the turning bridge %.1e' % (abs(b).max(), *v[list(np.unravel_index(abs(b).argmax(), b.shape))], abs(b[0]).max(), abs(b[:, 0]).max()))
    R['turn'] = []
    for th in range(0, 181, 10): e1, _, c1, _ = bands(lambda a, b: one(a, b, arrow(th, 20)), X[::2, ::2], Y[::2, ::2]); R['turn'].append([th, hall(e1, c1, level(e1, .2))])
    print('angle of the arrow:', np.round(R['turn'][::3], 4).tolist()); R['hole'] = [hole(x) for x in (.01, .02, .03, .05, .075, .1, .125, .15)]; print('electrons taken out, full band, sum over the sea, border of the hole alone:', np.round(R['hole'], 4).tolist())
    q = np.linspace(.02, 3.1, 78); R['profile'] = [[float(a), float(b), float(-.5 / (a * a + 1)**1.5)] for a, b in zip(q, bands(lambda a, b: one(a, b), q, 0 * q)[2][:, 0])]; print('curvature at the centre %.3f (theory %.3f), at k = 1: %.3f (theory %.3f)' % (*R['profile'][0][1:], *(np.interp(1., q, [r[i] for r in R['profile']]) for i in (1, 2)))); json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
