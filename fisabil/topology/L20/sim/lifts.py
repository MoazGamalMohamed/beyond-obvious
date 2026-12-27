"""lifts.py OUT.json [quick]: the two lifts and the needle of Lecture 20, from the eight amplitudes of well.py. No two-level model goes in; it only stands beside the results as a formula.

ladder    the levels E1 (s-like) and H1 (heavy, p-like) at k = 0 against the thickness, the thickness at which they meet, and how much of each wave lives in the layer
          Limits (theorem 1 of the notes): a layer that vanishes leaves the order of the wall, a very thick one shows the order of the filling.
needle    how much of the sphere the needles of all filled states have covered inside a circle of radius K on the map of momentum.
          The crystal does not change under a turn about the normal of its layers (rounded model), so the covered share is the change of the mean turn J of all filled states between the middle and the circle.
          The same number comes from the phases collected on the way round the circle (Lecture 6); both are printed.
          Formula of the two-level model: Q(K) = [ (m + b K^2) / sqrt((m + b K^2)^2 + (v K)^2) - sgn m ] / 2,  with b = 68.6 eV A^2 (Koenig et al., J. Phys. Soc. Jpn. 77, 031007 (2008)) and m, v from the states at k = 0.
two       m and v = hbar v of the two-level model against the thickness."""
import json, sys, numpy as np, well
Q = 'quick' in sys.argv; out = {}; say = lambda *a: print(*a, flush=True); NB = 36; B = 68.6; JZ = np.array([.5, -.5, 1.5, .5, -.5, -1.5, .5, -.5])
even = np.where(np.arange(NB) % 2 == 0, 1, -1); SIG = np.array([1, -1, 1, -1, 1, -1, -1, 1])                                                                      # the mirror in the middle of the layer parts the eight amplitudes into two halves that never mix: arrow up and arrow down
KEEP = np.concatenate([np.where(even == s)[0] + i * NB for i, s in enumerate(SIG)]); J = np.concatenate([np.full((even == s).sum(), JZ[i]) for i, s in enumerate(SIG)])


def half(d, kx, ky=0.): return np.linalg.eigh(well.matrix(d, kx, ky, nb=NB, axial=True)[np.ix_(KEEP, KEEP)])


def covered(d, Ks):
    """share of the sphere covered by the needles of all filled states inside every circle"""
    L = well.ladder(d, nb=NB); f = (L['E1'] + L['H1']) / 2; e, v = half(d, 0.); n = int((e < f).sum()); T = lambda v: float((abs(v[:, :n]) ** 2).sum(1) @ J); t0 = T(v); return np.array([T(half(d, K)[1]) - t0 for K in Ks]), n, t0


def round_trip(d, K, n, N=48):
    """the same share from the phases on the way round one circle; it is known up to whole numbers"""
    V = [half(d, K * np.cos(a), K * np.sin(a))[1][:, :n] for a in np.arange(N) * 2 * np.pi / N]; s = sum(np.angle(np.linalg.det(V[a].conj().T @ V[(a + 1) % N])) for a in range(N)); return float((-s / 2 / np.pi) % 1)


def formula(K, m, v, b=B): z = m + b * K * K; return (z / np.sqrt(z * z + (v * K) ** 2) - np.sign(m)) / 2


if __name__ == '__main__':
    ds = np.arange(40., 90.1, 5. if Q else 1.); L = [well.ladder(d) for d in ds]; dc = well.crossing(); out['ladder'] = dict(d=ds.tolist(), **{k: [l[k] for l in L] for k in ('E1', 'H1', 'H2')}, s=[l['s'] for l in L]); out['dc'] = float(dc); say('E1 and H1 meet at %.2f nm' % (dc / 10))
    IN = lambda d: [float(sum((x.conj() @ well.waves(d)[0][0] @ x).real for x in S.reshape(8, -1))) for S in well.ladder(d)['states'].T]; out['inside'] = {'%g' % d: IN(d) for d in (5., 20., 55., 73.)}; say('share of the two waves inside the layer', {k: np.round(v, 2).tolist() for k, v in out['inside'].items()})
    out['limits'] = {'%g' % d: [well.ladder(d)[k] for k in ('E1', 'H1')] for d in (3.2, 5., 150.)}; say('levels of a layer of one atom row, of 0.5 nm, of 15 nm (eV):', {k: np.round(v, 3).tolist() for k, v in out['limits'].items()})
    for nb in (30, 45, 60): say('   with %d waves: E1, H1 at 7.3 nm = %s meV' % (nb, np.round([1e3 * well.ladder(73., nb=nb)[k] for k in ('E1', 'H1')], 2)))
    P = [well.pair(d) for d in (55., 61., 63., 70., 73., 80.)]; out['two'] = [dict(d=p['d'], m=p['M'], v=p['A']) for p in P]; say('two-level numbers: thickness (nm), m (meV), v (eV A)', [(p['d'] / 10, round(1e3 * p['M'], 1), round(p['A'], 2)) for p in P])
    Ks = np.linspace(0, .12, 13 if Q else 61); out['needle'] = dict(K=Ks.tolist())
    for d in (55., 73.):
        c, n, t0 = covered(d, Ks); p = well.pair(d); F = formula(Ks, p['M'], p['A']); out['needle']['%g' % d] = dict(share=c.tolist(), formula=F.tolist()); K = .02; a = round_trip(d, K, n); i = int(np.argmin(abs(Ks - K))); say('%.1f nm: turn of all filled states in the middle %+.0f; covered share at K = %.2f: %.3f, from the phases round the circle %.3f (up to whole numbers), at the end %.3f; largest distance from the formula %.3f' % (d / 10, t0, K, c[i], a if c[i] > 0 else a - 1, c[-1], abs(c - F).max()))
    out['needle']['step'] = [[float(d), float(covered(d, [.12])[0][0])] for d in ((55., 73.) if Q else np.arange(52., 76.1, 2.))]; s = out['needle']['step']; say('covered share inside K = .12 against thickness', [(a / 10, round(b, 2)) for a, b in s])
    json.dump(out, open(sys.argv[1], 'w')); say('done')
