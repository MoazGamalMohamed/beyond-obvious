"""seats.py OUT.json : how many states are on one step of the ladder? Counted, not calculated.

A square sheet of L x L places, closed at both pairs of edges (a torus), electrons that hop with the strength t between neighbours; the field enters as the turn of the
clock on every bridge. The whole flux is NF flux quanta h / e (on a closed sheet it can only be a whole number). Units: lattice step 1, hbar = 1, mass m = 1 / 2t,
so the frequency of the field is w = 2 pi NF / L^2 / m. All energies of the matrix are computed, then the program looks for the groups and counts them.
  count   the three dials: field (NF), area (L^2), mass (t); how many states are in the first and the second group, and how far apart the groups are
  dirt    the same sheet with bumps by dice: the group becomes wider, its number stays
  fan     the energies against the field, next to hbar w (n + 1/2)
  rings   a round sheet: the pictures of the first seats and the sea that they make together
"""
import json, sys
import numpy as np
from scipy.sparse import lil_matrix, csr_matrix
from scipy.sparse.linalg import eigsh


def torus(L, NF, t=1., V=None):
    """The matrix of the closed sheet: every small square holds the flux 2 pi NF / L^2 (charge -e, field out of the sheet)."""
    a = 2 * np.pi * NF / L ** 2; H = np.zeros((L * L, L * L), complex); s = lambda x, y: (x % L) * L + y % L
    for x in range(L):
        for y in range(L):
            i = s(x, y); H[s(x, y + 1), i] -= t * np.exp(-1j * a * x); H[s(x + 1, y), i] -= t * (np.exp(1j * a * L * y) if x == L - 1 else 1)
    H = H + H.conj().T; H[np.diag_indices(L * L)] += 4 * t + (0 if V is None else V.ravel()); return H


def groups(E, w, g=.45):
    """Numbers of states between the gaps that are wider than g hbar w, from below."""
    c = np.where(np.diff(E) > g * w)[0] + 1; return np.diff(np.r_[0, c, len(E)])


def bumps(L, size, reach, rng):
    k = np.fft.fftfreq(L) * 2 * np.pi; v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(L, L))) * np.exp(-(k[:, None] ** 2 + k[None] ** 2) * reach ** 2 / 2)).real; return size * v / v.std()


if __name__ == '__main__':
    out = {}; print('1  the three dials: how many states are on the first two steps?'); out['count'] = []
    for name, L, NF, t in (('start', 24, 6, 1.), ('twice the field', 24, 12, 1.), ('twice the area', 34, 12, 1.), ('half the mass', 24, 6, 2.)):
        E = np.linalg.eigvalsh(torus(L, NF, t)); w = 2 * np.pi * NF / L ** 2 * 2 * t; n = groups(E, w)[:2]; gap = E[n[0]:n[0] + n[1]].mean() - E[:n[0]].mean()
        out['count'].append(dict(name=name, L=L, NF=NF, t=t, first=int(n[0]), second=int(n[1]), step=float(gap), w=float(w), low=float(E[0]), E=np.round(E[:3 * NF], 5).tolist())); print(f'   {name:16s} sheet {L}x{L}, flux {NF:2d} h/e, mass {.5 / t:.2f}: {n[0]:2d} and {n[1]:2d} states, step {gap:.4f} (hbar w = {w:.4f}), lowest energy {E[0] / w:.3f} hbar w')
    ok = [(NF, L) for L in (16, 20, 24) for NF in range(1, 9) if (groups(np.linalg.eigvalsh(torus(L, NF)), 4 * np.pi * NF / L ** 2)[:2] == NF).all()]; out['all'] = len(ok); print(f'   24 more sheets (three areas, 1 to 8 flux quanta): the number is the number of flux quanta in {len(ok)} of 24')
    print('2  dirt: bumps by dice'); rng = np.random.default_rng(11); L, NF = 24, 8; w = 4 * np.pi * NF / L ** 2; out['dirt'] = []; E0 = np.linalg.eigvalsh(torus(L, NF))
    for s in (0., .05, .1, .15):
        n = []; W = []; e = None
        for r in range(8 if s else 1): E = np.linalg.eigvalsh(torus(L, NF, V=bumps(L, s * w, 1.5, rng) if s else None)); n.append(int((E < E0[NF - 1] + .5 * w).sum())); W.append((E[NF - 1] - E[0]) / w); e = E if r == 0 else e
        out['dirt'].append(dict(s=s, n=n, width=float(np.mean(W)), E=np.round(e[:4 * NF] / w, 4).tolist())); print(f'   bumps of {s:.2f} hbar w: states on the first step {sorted(set(n))} in {len(n)} sheets, width of the step {np.mean(W):.3f} hbar w')
    print('3  the fan'); L = 30; out['fan'] = []
    for NF in range(2, 19, 2):
        E = np.linalg.eigvalsh(torus(L, NF)); b = 2 * np.pi * NF / L ** 2; e = [float(E[j * NF:(j + 1) * NF].mean()) for j in range(5)]; out['fan'].append(dict(b=b, e=e)); q = [v / (2 * b * (j + .5)) for j, v in enumerate(e)]
        if NF in (2, 10, 18): print(f'   flux {NF:2d}: steps over hbar w (n + 1/2): ' + ' '.join('%.3f' % v for v in q))
    print('4  the first seats of a round sheet'); R = 34; b = 2 * np.pi / 64; l = b ** -.5; P = [(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1) if x * x + y * y <= R * R]; I = {p: i for i, p in enumerate(P)}; H = lil_matrix((len(P), len(P)), dtype=complex)
    for (x, y), i in I.items():
        H[i, i] = 4 + 2e-5 * (x * x + y * y)                                                                       # a very shallow bowl puts the seats in order, from the middle outwards
        for dx, dy, f in ((1, 0, b * y / 2), (0, 1, -b * x / 2)):
            j = I.get((x + dx, y + dy))
            if j is not None: H[j, i] = -np.exp(1j * f); H[i, j] = -np.exp(-1j * f)
    E, U = eigsh(csr_matrix(H), k=50, sigma=0, which='LM'); o = np.argsort(E); E, U = E[o], U[:, o]; X = np.array(P, float); r = np.hypot(*X.T); r2 = [(abs(U[:, j]) ** 2 * r ** 2).sum() / l ** 2 for j in range(20)]; print('   mean square distance from the middle over l^2, seats 0 to 5:', ' '.join('%.3f' % v for v in r2[:6]), ' (formula 2m + 2)')
    turns = []
    for m in range(6):
        c = [I[(int(round(12 * np.cos(a))), int(round(12 * np.sin(a))))] for a in np.linspace(0, 2 * np.pi, 73)]; p = np.angle(U[c, m]); turns.append(int(round(np.angle(np.exp(1j * np.diff(p))).sum() / 2 / np.pi)))
    print('   turns of the clock round the middle, seats 0 to 5:', turns); n = (abs(U[:, :20]) ** 2).sum(1); mid = n[r < 3 * l].mean() * 2 * np.pi * l ** 2; print(f'   20 seats full: electrons on the area 2 pi l^2 in the middle: {mid:.4f}')
    pic = []
    for m in range(4): a = np.zeros((2 * R + 1, 2 * R + 1)); a[tuple((X + R).astype(int).T)] = abs(U[:, m]) ** 2; pic.append(np.round(a[R - 32:R + 33, R - 32:R + 33].T[::-1] / a.max() * 255).astype(int).tolist())
    q = np.argsort(r); br = np.arange(0, R - 1, 1.); prof = [float(n[(r >= u - .5) & (r < u + .5)].mean() * 2 * np.pi * l ** 2) for u in br]; one = [[float((abs(U[:, m]) ** 2)[(r >= u - .5) & (r < u + .5)].mean() * 2 * np.pi * l ** 2) for u in br] for m in range(20)]
    out['rings'] = dict(l=l, r2=r2, turns=turns, mid=float(mid), pic=pic, r=(br / l).tolist(), sea=prof, one=one); json.dump(out, open(sys.argv[1], 'w'))
