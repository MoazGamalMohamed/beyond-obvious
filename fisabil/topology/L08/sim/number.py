"""number.py OUT : a number that the energies cannot see (Lecture 8).
A chain is a table of bridges: inside the cell t1[j] joins atom a and atom b of cell j, outside t2[j] joins b of cell j to a of cell j + 1. The ring is closed with a turn k on the last bridge.
  twins    exchange t1 and t2: all energies of the ring again, for the simple chain and against +- |t1 + t2 exp(ik)|
  winding  the number from the states alone: P = lower half of all states, the block of 1 - 2P between a atoms and b atoms is a turn matrix; the angle of its determinant is followed while k goes once round. Chains with 1 to 12 cells and bridges by dice, some of them negative, against the rule of the products
  shift    the same ring, but the cells begin one atom later
  guard    ways from the first chain to the second: 300 crooked ways on the paper (three bridges by dice on the way). The place where the number changes is found by halving; how large is the gap there? And ways with different atoms, d_z not zero
  phase    phase of the ring of momentum (overlaps, Lecture 6) for the two chains, for equal and for different atoms; for chains with a mirror"""
import sys, json, time, os
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import numpy as np
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/number'; quick = 'quick' in sys.argv; PI = np.pi


def ring(t1, t2, k, m=0.):
    """table of the closed chain, order a1 b1 a2 b2 ...; m = half the difference between the energies of an a atom and a b atom; k may be a list"""
    n = len(t1); k = np.atleast_1d(k); H = np.zeros((len(k), 2 * n, 2 * n), complex); j = np.arange(n); H[:, 2 * j, 2 * j + 1] = t1; e = np.ones((len(k), n), complex); e[:, -1] = np.exp(1j * k); H[:, 2 * j + 1, (2 * j + 2) % (2 * n)] += t2 * e; H = H + np.conj(np.swapaxes(H, 1, 2)); d = np.arange(2 * n); H[:, d, d] += m * (1 - 2 * (d % 2)); return H


def winding(t1, t2, M=96):
    """whole number from the states: no triangle, no product"""
    k = 2 * PI * np.arange(M) / M; E, V = np.linalg.eigh(ring(t1, t2, k)); n = len(t1); L = V[:, :, :n]; Q = -2 * L @ np.conj(np.swapaxes(L, 1, 2)); q = Q[:, 1::2, 0::2]; s = np.linalg.det(q); s /= abs(s); return float(np.angle(np.roll(s, -1) / s).sum() / 2 / PI), float((E[:, n] - E[:, n - 1]).min())


def loop_phase(H):
    """phase of the lower half of the states round the ring of k from overlaps, between - pi and pi"""
    V = np.linalg.eigh(H)[1]; n = H.shape[1] // 2; L = V[:, :, :n]; R = np.roll(L, -1, 0); return float(-np.angle(np.prod([np.linalg.det(a.conj().T @ b) for a, b in zip(L, R)])))


if __name__ == '__main__':
    t0 = time.time(); R = {}; rng = np.random.default_rng(1979); k = 2 * PI * np.arange(200) / 200
    A, B = (np.linalg.eigvalsh(ring([a], [b], k)) for a, b in ((1., .5), (.5, 1.))); n = 60; ringA, ringB = (np.linalg.eigvalsh(ring([a] * n, [b] * n, 0.))[0] for a, b in ((1., .5), (.5, 1.))); F = abs(1 + .5 * np.exp(1j * k))
    R['twins'] = dict(k=k[::4].tolist(), first=A[::4].tolist(), second=B[::4].tolist()); print('twins: energies of the two chains differ by at most %.0e, rings of %d atoms by %.0e, from the triangle by %.0e; numbers from the states %.6f and %.6f' % (abs(A - B).max(), 2 * n, abs(ringA - ringB).max(), abs(A[:, 1] - F).max(), winding([1.], [.5])[0], winding([.5], [1.])[0]))
    N = 100 if quick else 1200; D = []
    while len(D) < N:
        n = 1 + len(D) % 12; a, b = rng.uniform(.2, 2, (2, n)) * np.where(rng.random((2, n)) < .25, -1, 1); p, q = abs(np.prod(a)), abs(np.prod(b)); w, g = winding(a, b, 96 if n < 4 else 192)
        if g < .02: continue
        s = winding(b, np.roll(a, -1), 96 if n < 4 else 192)[0]; D.append([n, float(np.log(q / p) / n), w, s, g])                                            # cells one atom later: b[j], a[j+1]
    D = np.array(D); rule = (D[:, 1] > 0) * 1.; sg = np.sign(D[:, 2] + 1e-9); R['winding'] = np.round(D, 6).tolist()
    print('%d chains by dice, 1 to 12 cells: number from the states is 0 or 1 within %.0e; equal to the rule of the products in %d; cells begun one atom later: 1 - w in %d; smallest gap %.3f' % (N, abs(D[:, 2] - np.round(D[:, 2])).max(), int((np.round(D[:, 2]) == rule).sum()), int((np.round(D[:, 3]) == 1 - rule).sum()), D[:, 4].min()))
    way = 60 if quick else 300; S = np.linspace(0, 1, 201); kk = 2 * PI * np.arange(180) / 180; kf = 2 * PI * np.arange(4000) / 4000; least = []; least_m = []; show = []
    for r in range(way):                                                                                                   # three bridges on the way: h = t1 + t2 e^{ik} + t3 e^{2ik}; both ends fixed
        c = rng.normal(size=(3, 3)) * .6; bump = lambda s: sum(c[j][:, None] * np.sin((j + 1) * PI * s) for j in range(3)); f = lambda s: np.array([1.5 - s, .5 + s, 0 * s]) + bump(s); h = lambda s, q: (lambda t: t[0][:, None] + t[1][:, None] * np.exp(1j * q) + t[2][:, None] * np.exp(2j * q))(f(s))
        g = abs(h(S, kk)); turns = lambda s: np.round(np.angle(np.roll(h(s, kf), -1, 1) / h(s, kf)).sum(1) / 2 / PI); v = turns(S); i = np.flatnonzero(np.diff(v))[0]; lo, hi, a0 = S[i], S[i + 1], v[i]    # the number along the way: where does it change first?
        for _ in range(26): mid = (lo + hi) / 2; lo, hi = (mid, hi) if turns(np.array([mid]))[0] == a0 else (lo, mid)
        q0, dq = kf[abs(h(np.array([lo]), kf)).argmin()], kf[1]
        for _ in range(16): q = q0 + dq * np.linspace(-1, 1, 21); e = abs(h(np.array([lo]), q)); q0, dq = q[e.argmin()], dq * .25
        least.append(2 * float(e.min())); m = lambda s: np.sin(PI * s)[:, None]; least_m.append(2 * float(np.sqrt(g ** 2 + m(S) ** 2).min()))
        if r < 12: show.append(dict(paper=(2 * g.min(1))[::4].tolist(), lifted=(2 * np.sqrt(g ** 2 + m(S) ** 2).min(1))[::4].tolist(), at=float(lo)))                 # the gap along the first twelve ways, for the picture
    R['guard'] = dict(paper=least, lifted=least_m, show=show); print('ways from the first chain to the second: on the paper the gap closes where the number changes, on %d of %d (largest gap there %.0e); with different atoms on the way the gap stays open on %d of %d, smallest %.2f' % (sum(x < 1e-5 for x in least), way, max(least), sum(x > .02 for x in least_m), way, min(least_m)))
    q = 2 * PI * np.arange(400) / 400; two = lambda a, b, m=0.: loop_phase(ring([a], [b], q, m)); x = np.linspace(0, 1, 21); P = [[float(v), two(1 - v / 2, .5 + v / 2)] for v in x if abs(v - .5) > .01]; M = [[float(v), two(1, .5, v), two(.5, 1, v)] for v in np.linspace(0, 1, 11)]
    R['phase'] = dict(way=P, atoms=M); print('phase of the ring of k in units of pi: first chain %.6f, second %.6f; with different atoms (m = 0.5) %.3f and %.3f' % (two(1, .5) / PI, abs(two(.5, 1)) / PI, two(1, .5, .5) / PI, two(.5, 1, .5) / PI))
    json.dump(R, open(OUT + '.json', 'w'), default=float); print('%.0f s' % (time.time() - t0))
